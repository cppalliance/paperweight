"""Reproduce the 52-doc <del>/<ins> diff-markup audit across .papers/ and experiments/results/.

Checks:
1. Which benchmark docs (52 total) contain <del> or <ins>, and whether <del> sits before a Wording heading.
2. Whether any archived positive quote (excluding 033_rag_verify) contains literal <del>/<ins> tags.
3. Exact per-paper <del> inner text for the 5 benchmark docs with <del> before Wording (plus raw P3412R0).
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
PAPERS = ROOT / ".papers"
RESULTS = ROOT / "experiments" / "results"

COHORTS = [
    ("holdout-v2", None),
    ("holdout-v3", None),
    ("holdout-v4", None),
    ("joaquin-10", None),
    ("extreme-v2", None),
    ("raw", {"P2300R0", "P2392R0"}),
]

def main():
    docs = {}
    before_wording = []
    for cohort, allow in COHORTS:
        dp = PAPERS / cohort
        if not dp.exists():
            continue
        for p in sorted(dp.glob("*.md")):
            if allow is not None and p.stem not in allow:
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            c_del = len(re.findall(r"<del\b", txt, re.I))
            c_ins = len(re.findall(r"<ins\b", txt, re.I))
            if c_del == 0 and c_ins == 0:
                continue
            w = re.search(r"^#+\s*.*wording", txt, re.I | re.M)
            wpos = w.start() if w else len(txt)
            del_before = sum(1 for m in re.finditer(r"<del\b", txt, re.I) if m.start() < wpos)
            tomd = bool(re.search(r"<!--\s*tomd:", txt))
            docs[p.stem] = (cohort, c_del, del_before, c_del - del_before, c_ins, tomd, bool(w))
            if del_before > 0:
                dels = re.findall(r"<del\b[^>]*>(.*?)</del>", txt, re.I | re.S)
                before_wording.append((cohort, p.name, tomd, bool(w), del_before, dels))

    n_any = len(docs)
    n_del = sum(1 for v in docs.values() if v[1] > 0)
    print(f"Benchmark docs with <del>/<ins>: {n_any}/52")
    print(f"Benchmark docs with <del>: {n_del}/52")
    print(f"Benchmark docs with <del> before Wording heading: {len(before_wording)}/{n_del}")
    for cohort, name, tomd, has_w, db, dels in before_wording:
        print(f"  {cohort}/{name}: tomd={tomd} has_wording={has_w} del_before={db} inner={dels}")

    p3412 = PAPERS / "raw" / "P3412R0.md"
    if p3412.exists():
        txt = p3412.read_text(encoding="utf-8", errors="ignore")
        dels = re.findall(r"<del\b[^>]*>(.*?)</del>", txt, re.I | re.S)
        print(f"Out-of-benchmark raw/P3412R0.md: tomd={bool(re.search(r'<!--\s*tomd:', txt))} del={len(dels)} inner={dels}")

    total_quotes = 0
    lit_by_doc = {}
    for fn in sorted(RESULTS.rglob("*.json")):
        if "033_rag_verify" in fn.parts:
            continue
        data = json.loads(fn.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            continue
        for rec in data:
            if not isinstance(rec, dict):
                continue
            doc = rec.get("doc") or rec.get("id") or "unknown"
            for pt in rec.get("points", []):
                if not isinstance(pt, dict):
                    continue
                q = pt.get("quote") or ""
                if q:
                    total_quotes += 1
                if re.search(r"</?(?:del|ins)\b", q, re.I):
                    key = (doc, pt.get("id"))
                    lit_by_doc[key] = lit_by_doc.get(key, 0) + 1

    total_lit = sum(lit_by_doc.values())
    print(f"Total positive quotes scanned (excl 033_rag_verify): {total_quotes}")
    print(f"Quotes containing literal <del>/<ins> tags: {total_lit}/{total_quotes}")
    for (doc, cid), cnt in sorted(lit_by_doc.items()):
        print(f"  {doc} / {cid}: {cnt}")

    # Verify Exp 033 c10 verifier reasons
    c10_files = sorted((RESULTS / "033_rag_verify").rglob("*c10*.json"))
    print(f"Exp 033 c10_p3433_alt_del files: {len(c10_files)}")
    for fn in c10_files:
        d = json.loads(fn.read_text(encoding="utf-8"))
        print(f"  {fn.name} ({d.get('mode')}): verdict={d.get('verdict')} reason={d.get('reason')}")

if __name__ == "__main__":
    main()
