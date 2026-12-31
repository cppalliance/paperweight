"""Offline validator and inter-reviewer agreement report for 2026-12-30-human-calibration.

Zero external dependencies and zero model outputs. Reads frozen reviewer CSVs,
checks schema and normalized verbatim substring matches against papers/<doc>.md,
and prints raw pairwise agreement, multi-rater unanimity, and disagreement lists
without collapsing splits into consensus verdicts.

Usage:
  python -X utf8 score_calibration.py --triage triage-r1.csv triage-r2.csv --checks checks-r1.csv checks-r2.csv
"""
import argparse
import csv
import itertools
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
PAPERS = ROOT / "papers"
HASHES = ROOT / "manifest-hashes.json"

VALID_STATUS = {"not_proposal", "early_design", "library", "toolchain"}
VALID_TRACK = {"none", "library", "toolchain"}
VALID_PRESENT = {"yes", "no", "n/a"}
CRITERIA_IDS = [
    "problem",
    "quantitative_reach",
    "alternatives",
    "scope_restraint",
    "adoption_cost",
    "future_evolution",
    "benchmarks",
    "why_standard",
    "checkable_artifact",
    "field_experience",
]


def normalize(s):
    out = s or ""
    out = out.replace("\u2018", "'").replace("\u2019", "'")
    out = out.replace("\u201c", '"').replace("\u201d", '"')
    out = out.replace("\u2013", "-").replace("\u2014", "-")
    out = out.replace("\r\n", "\n").replace("\r", "\n")
    out = out.replace("\x15", "-").replace("\x1b", "ff").replace("\x1c", "fi")
    out = out.replace("\x1d", "fl").replace("\x1e", "ffi").replace("\x1f", "ffl")
    return re.sub(r"\s+", " ", out.lower()).strip()


def word_count(s):
    return len((s or "").split())


def load_paper_norms(manifest):
    norms = {}
    for doc, meta in manifest.items():
        p = PAPERS / f"{doc}.md"
        if p.exists():
            norms[doc] = normalize(p.read_text(encoding="utf-8", errors="ignore"))
    return norms


def validate_quote(pnorm, required, quote):
    if not required:
        if normalize(quote) != "":
            return "quote must be empty when mark is no/n/a"
        return None
    wc = word_count(quote)
    if wc < 4 or wc > 85:
        return f"quote word count {wc} outside [4, 85]"
    if pnorm is not None and normalize(quote) not in pnorm:
        return "quote not found verbatim in local papers/ snapshot (check PDF conversion artifact vs typo)"
    return None


def main():
    ap = argparse.ArgumentParser(description="Validate blind calibration CSVs and compute inter-reviewer agreement.")
    ap.add_argument("--triage", nargs="+", required=True, help="One or more filled triage-<handle>.csv files")
    ap.add_argument("--checks", nargs="+", required=True, help="Matching checks-<handle>.csv files")
    args = ap.parse_args()

    if len(args.triage) != len(args.checks):
        sys.exit("Error: pass the same number of --triage and --checks files.")

    manifest = json.loads(HASHES.read_text(encoding="utf-8"))
    docs = sorted(manifest.keys())
    norms = load_paper_norms(manifest)

    reviewers = []
    triage_data = {}
    checks_data = {}
    issues = []

    for idx, (tf, cf) in enumerate(zip(args.triage, args.checks), 1):
        trows = list(csv.DictReader(pathlib.Path(tf).open(encoding="utf-8", newline="")))
        crows = list(csv.DictReader(pathlib.Path(cf).open(encoding="utf-8", newline="")))
        rname = next((r["reviewer"].strip() for r in trows if r.get("reviewer", "").strip()), f"r{idx}")
        if rname in reviewers:
            rname = f"{rname}_{idx}"
        reviewers.append(rname)
        triage_data[rname] = {}
        checks_data[rname] = {}

        for r in trows:
            doc = r["paper"].strip()
            st = r["triage_status"].strip().lower()
            tr = r["triage_track"].strip().lower()
            q = r.get("triage_quote", "")
            if doc not in manifest:
                issues.append(f"[{rname} triage {doc}] unknown paper")
                continue
            if st not in VALID_STATUS:
                issues.append(f"[{rname} triage {doc}] invalid triage_status={st!r}")
            if tr not in VALID_TRACK:
                issues.append(f"[{rname} triage {doc}] invalid triage_track={tr!r}")
            if st == "not_proposal" and tr != "none":
                issues.append(f"[{rname} triage {doc}] track must be 'none' for not_proposal")
            if st in ("library", "toolchain") and tr != st:
                issues.append(f"[{rname} triage {doc}] track must match status '{st}'")
            if st == "early_design" and tr == "none":
                issues.append(f"[{rname} triage {doc}] track must be library or toolchain for early_design")
            qerr = validate_quote(norms.get(doc), True, q)
            if qerr:
                issues.append(f"[{rname} triage {doc}] {qerr}")
            triage_data[rname][doc] = (st, tr)

        for r in crows:
            doc = r["paper"].strip()
            cid = r["criterion_id"].strip()
            pres = r["present"].strip().lower()
            q = r.get("quote", "")
            if doc not in manifest or cid not in CRITERIA_IDS:
                issues.append(f"[{rname} check {doc}/{cid}] unknown paper or criterion_id")
                continue
            if pres not in VALID_PRESENT:
                issues.append(f"[{rname} check {doc}/{cid}] invalid present={pres!r}")
                continue
            tinfo = triage_data[rname].get(doc)
            if tinfo and tinfo[0] == "not_proposal" and pres != "n/a":
                issues.append(f"[{rname} check {doc}/{cid}] expected n/a for not_proposal")
            if tinfo and tinfo[0] != "not_proposal" and pres == "n/a":
                issues.append(f"[{rname} check {doc}/{cid}] expected yes/no for {tinfo[0]}")
            qerr = validate_quote(norms.get(doc), pres == "yes", q)
            if qerr:
                issues.append(f"[{rname} check {doc}/{cid}] {qerr}")
            checks_data[rname][(doc, cid)] = pres

        missing_t = [d for d in docs if d not in triage_data[rname]]
        if missing_t:
            issues.append(f"[{rname}] missing triage rows: {missing_t}")
        missing_c = [(d, c) for d in docs for c in CRITERIA_IDS if (d, c) not in checks_data[rname]]
        if missing_c:
            issues.append(f"[{rname}] missing {len(missing_c)} check rows")

    print(f"Reviewers loaded: {len(reviewers)} ({', '.join(reviewers)})")
    print(f"Local paper snapshots found for quote validation: {len(norms)}/{len(docs)}")
    print(f"Validation issues: {len(issues)}")
    for msg in issues:
        print(f"  - {msg}")

    if len(reviewers) < 2:
        print("\nAdd at least 2 reviewers to compute inter-reviewer agreement.")
        return

    # Triage agreement
    print("\n## Triage agreement")
    unanimous_t = 0
    t_splits = []
    for doc in docs:
        vals = [triage_data[r].get(doc, ("?", "?")) for r in reviewers]
        if len(set(vals)) == 1 and "?" not in vals[0]:
            unanimous_t += 1
        else:
            t_splits.append((doc, {r: triage_data[r].get(doc) for r in reviewers}))
    print(f"Unanimous (status, track): {unanimous_t}/{len(docs)}")
    for r1, r2 in itertools.combinations(reviewers, 2):
        agree = sum(1 for d in docs if triage_data[r1].get(d) == triage_data[r2].get(d) and d in triage_data[r1])
        print(f"  Pair {r1} vs {r2}: {agree}/{len(docs)} ({100.0 * agree / len(docs):.1f}%)")
    if t_splits:
        print("Triage splits:")
        for doc, mp in t_splits:
            print(f"  - {doc}: {mp}")

    # Checks agreement on docs unanimously triaged as scored/early_design on the same track
    scored_docs = []
    for doc in docs:
        vals = [triage_data[r].get(doc, ("?", "?")) for r in reviewers]
        statuses = {v[0] for v in vals}
        tracks = {v[1] for v in vals}
        if len(tracks) == 1 and "none" not in tracks and "?" not in statuses:
            scored_docs.append(doc)

    print(f"\n## Check agreement (docs with unanimous non-'none' track: {len(scored_docs)}/{len(docs)})")
    if not scored_docs:
        return

    total_cells = len(scored_docs) * len(CRITERIA_IDS)
    unanimous_c = 0
    per_crit = {cid: [0, 0] for cid in CRITERIA_IDS}
    splits = []
    for doc in scored_docs:
        for cid in CRITERIA_IDS:
            vals = [checks_data[r].get((doc, cid), "?") for r in reviewers]
            per_crit[cid][1] += 1
            if len(set(vals)) == 1 and vals[0] in ("yes", "no"):
                unanimous_c += 1
                per_crit[cid][0] += 1
            else:
                splits.append((doc, cid, {r: checks_data[r].get((doc, cid)) for r in reviewers}))

    print(f"Unanimous cells: {unanimous_c}/{total_cells} ({100.0 * unanimous_c / total_cells:.1f}%)")
    for r1, r2 in itertools.combinations(reviewers, 2):
        agree = 0
        denom = 0
        for doc in scored_docs:
            for cid in CRITERIA_IDS:
                v1 = checks_data[r1].get((doc, cid))
                v2 = checks_data[r2].get((doc, cid))
                if v1 in ("yes", "no") and v2 in ("yes", "no"):
                    denom += 1
                    if v1 == v2:
                        agree += 1
        if denom:
            print(f"  Pair {r1} vs {r2}: {agree}/{denom} ({100.0 * agree / denom:.1f}%)")

    print("\nPer-criterion unanimity:")
    for cid in CRITERIA_IDS:
        ok, tot = per_crit[cid]
        print(f"  {cid:20s}: {ok:2d}/{tot:2d} ({100.0 * ok / tot:.1f}%)")

    if splits:
        print(f"\nCheck splits ({len(splits)}/{total_cells}):")
        for doc, cid, mp in splits:
            print(f"  - {doc} / {cid}: {mp}")


if __name__ == "__main__":
    main()
