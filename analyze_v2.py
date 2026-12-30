"""Analyze Paperweight V2 holdout runs and direct-vs-rag single-variable ablations."""
import json
import sys
from pathlib import Path

CRIT_IDS = [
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


def rankdata(vals):
    """Average ranks for ties (1-based)."""
    n = len(vals)
    order = sorted(range(n), key=lambda i: vals[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(xs, ys):
    if len(xs) < 2:
        return None
    rx, ry = rankdata(xs), rankdata(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    if dx == 0 or dy == 0:
        return None
    return num / (dx * dy)


def load_run(res_dir: Path, run_idx: int):
    out = {}
    for p in sorted(res_dir.glob(f"r{run_idx}_s*.json")):
        for row in json.loads(p.read_text(encoding="utf-8")):
            out[row["id"]] = row
    return out


def summarize_suite(res_dir: Path, key: dict, ref: dict):
    runs = [load_run(res_dir, r) for r in (1, 2, 3) if list(res_dir.glob(f"r{r}_s*.json"))]
    if not runs:
        print(f"No results found in {res_dir}")
        return
    print(f"=== {res_dir} ({len(runs)} run(s)) ===")
    by_real = {v["real_id"]: oid for oid, v in key.items()}

    triage_match_ref = 0
    triage_match_csv = 0
    triage_total = 0
    triage_unanimous = 0
    total_retries = 0
    total_submissions = 0

    check_unanimous = 0
    check_total = 0
    exact_vec = 0
    exact_score = 0
    scored_docs = 0
    stable_pos = 0
    same_quote = 0

    ref_agree = 0
    ref_total = 0
    ref_fp = 0
    ref_fn = 0
    per_crit_ref = {c: [0, 0] for c in CRIT_IDS}
    per_crit_rep = {c: [0, 0] for c in CRIT_IDS}
    track_scores = {"library": [[] for _ in runs], "toolchain": [[] for _ in runs]}

    for real_id in sorted(by_real):
        oid = by_real[real_id]
        meta = key[oid]
        rref = ref[real_id]
        statuses = [rn[oid]["status"] for rn in runs]
        tracks = [rn[oid]["track"] for rn in runs]
        for rn in runs:
            total_retries += rn[oid].get("total_retries", 0)
            total_submissions += 1 + len(rn[oid].get("points", []))
        if len(set(statuses)) == 1:
            triage_unanimous += 1
        for st in statuses:
            triage_total += 1
            if st == rref["triage"]:
                triage_match_ref += 1
            if st == meta["csv_expected_triage"]:
                triage_match_csv += 1

        if rref["triage"] in ("library", "toolchain"):
            for r_idx, rn in enumerate(runs):
                sc = rn[oid]["raw_present_count"] if rn[oid]["status"] != "not_proposal" else 0
                track_scores[rref["triage"]][r_idx].append(sc)

        if rref["triage"] != "not_proposal" and all(rn[oid]["points"] for rn in runs):
            scored_docs += 1
            bits_list = [rn[oid]["bits"] for rn in runs]
            if len(set(bits_list)) == 1:
                exact_vec += 1
            cnts = [rn[oid]["raw_present_count"] for rn in runs]
            if len(set(cnts)) == 1:
                exact_score += 1
            for i, cid in enumerate(CRIT_IDS):
                check_total += 1
                per_crit_rep[cid][1] += 1
                bset = {b[i] for b in bits_list}
                if len(bset) == 1:
                    check_unanimous += 1
                    per_crit_rep[cid][0] += 1
                if all(b[i] == "1" for b in bits_list):
                    stable_pos += 1
                    if len({rn[oid]["points"][i]["quote"] for rn in runs}) == 1:
                        same_quote += 1
                exp = bool(rref["checks"][cid]["present"])
                for rn in runs:
                    got = bool(rn[oid]["points"][i]["present"])
                    ref_total += 1
                    per_crit_ref[cid][1] += 1
                    if got == exp:
                        ref_agree += 1
                        per_crit_ref[cid][0] += 1
                    elif got and not exp:
                        ref_fp += 1
                    else:
                        ref_fn += 1

        print(f"  {real_id:8s} ({meta['size_bucket']:5s}) ref={rref['triage']:12s} got={'/'.join(statuses)} bits={' / '.join(rn[oid]['bits'] for rn in runs)}")

    print(f"\nTriage vs original CSV guesses: {triage_match_csv}/{triage_total}")
    print(f"Triage vs locked reference:     {triage_match_ref}/{triage_total}")
    print(f"Triage 3-run unanimity:         {triage_unanimous}/{len(by_real)}")
    print(f"Per-check repeatability:        {check_unanimous}/{check_total} ({100*check_unanimous/max(1,check_total):.1f}%)")
    print(f"Exact 10-bit vector identity:   {exact_vec}/{scored_docs}")
    print(f"Exact score identity:           {exact_score}/{scored_docs}")
    print(f"Exact quote stability (pos):    {same_quote}/{stable_pos}")
    print(f"Stop-tool retries / accepted:   {total_retries}/{total_submissions} ({100*total_retries/max(1,total_submissions):.1f}%)")
    print(f"Agreement vs reference labels:  {ref_agree}/{ref_total} ({100*ref_agree/max(1,ref_total):.1f}%) | FP={ref_fp} FN={ref_fn}")
    if len(runs) >= 2:
        for tr in ("library", "toolchain"):
            rhos = [spearman(track_scores[tr][a], track_scores[tr][b]) for a in range(len(runs)) for b in range(a + 1, len(runs))]
            print(f"Spearman rank ({tr:9s}):      {rhos}")
    print("\nPer-criterion repeatability | ref agreement:")
    for cid in CRIT_IDS:
        ru, rt = per_crit_rep[cid]
        au, at = per_crit_ref[cid]
        print(f"  {cid:20s}: rep {ru:2d}/{rt:2d} | ref {au:2d}/{at:2d}")


def main():
    root = Path(__file__).resolve().parent
    key = json.loads((root / ".papers/eval_v2/answer_key.json").read_text(encoding="utf-8"))
    ref = json.loads((root / "holdout-v2-reference-labels.json").read_text(encoding="utf-8"))["papers"]
    targets = sys.argv[1:] or ["experiments/results/v2_direct", "experiments/results/v2_rag"]
    for t in targets:
        p = root / t
        if p.exists():
            summarize_suite(p, key, ref)


if __name__ == "__main__":
    main()
