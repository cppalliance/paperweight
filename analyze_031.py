"""Analyze Experiment 031: fresh untouched holdout-v4 (2024-10, synced Exp 028 alternatives wording)."""
import json
import sqlite3
from pathlib import Path

from analyze_013 import CRITS
from analyze_022 import cross_agree, fmt, load_paper_arm, stats_block
from analyze_025_026 import journal_totals

V4_PAPERS = [
    "P3349R0", "P3413R0", "P3425R0", "P3433R0", "P2645R0",
    "P2998R0", "P3324R0", "P3367R0", "P3407R0", "P3421R0",
]


def main():
    root = Path(__file__).resolve().parent
    va = load_paper_arm(str(root / "experiments/results/031_holdout_v4/astra/r{r}_{pid}.json"), V4_PAPERS)
    vh = load_paper_arm(str(root / "experiments/results/031_holdout_v4/helium_low/r{r}_{pid}.json"), V4_PAPERS)

    print("=== 1. EXP 031: HOLDOUT-V4 (10 FRESH 2024-10 R0 PAPERS, SYNCED WORDING) ===")
    fmt("Astra (default)", stats_block(va, V4_PAPERS, CRITS))
    fmt("Helium low", stats_block(vh, V4_PAPERS, CRITS))

    print("\n  Per-paper triage & bits:")
    exact_6 = 0
    for pid in V4_PAPERS:
        at = "/".join(va[r][pid]["status"] for r in (1, 2, 3))
        ht = "/".join(vh[r][pid]["status"] for r in (1, 2, 3))
        ab = [va[r][pid]["bits"] for r in (1, 2, 3)]
        hb = [vh[r][pid]["bits"] for r in (1, 2, 3)]
        if len(set(ab + hb)) == 1:
            exact_6 += 1
        print(f"    {pid:8s} | Astra={at:38s} {' / '.join(ab)}")
        print(f"             | HeLow={ht:38s} {' / '.join(hb)}")
    print(f"  6/6 identical 10-bit papers: {exact_6}/10")

    ag, tot, diffs = cross_agree(va, vh, V4_PAPERS, CRITS)
    alt_idx = CRITS.index("alternatives")
    alt_ag = sum(1 for pid in V4_PAPERS if not any(va[r][pid]["status"] == "not_proposal" for r in (1, 2, 3)) and ((sum(int(va[r][pid]["points"][alt_idx]["present"]) for r in (1, 2, 3)) >= 2) == (sum(int(vh[r][pid]["points"][alt_idx]["present"]) for r in (1, 2, 3)) >= 2)))
    print(f"\n  Cross-model majority-vote agreement: {ag}/{tot} ({100*ag/tot:.1f}%) | alternatives={alt_ag}/{tot//len(CRITS)}")
    for pid, cid, av, hv in diffs:
        idx = CRITS.index(cid)
        am = 1 if sum(av) >= 2 else 0
        hm = 1 if sum(hv) >= 2 else 0
        aq = next((va[r][pid]["points"][idx]["quote"] for r in (1, 2, 3) if int(va[r][pid]["points"][idx]["present"]) == am), "")
        hq = next((vh[r][pid]["points"][idx]["quote"] for r in (1, 2, 3) if int(vh[r][pid]["points"][idx]["present"]) == hm), "")
        print(f"    DIFF {pid:8s} :: {cid:19s} | Astra={av} HeLow={hv}")
        if aq:
            print(f"         Astra: {aq[:155]!r}")
        if hq:
            print(f"         HeLow: {hq[:155]!r}")

    print("\n=== 2. JOURNAL VERIFICATION & TOKENS ===")
    for label, pat in [
        ("astra", ".papers/runs/031_holdout_v4/astra_*.sqlite"),
        ("helium_low", ".papers/runs/031_holdout_v4/he_*.sqlite"),
    ]:
        ok, bad, mods, pt, ct, rt, med, mx = journal_totals(root, pat)
        print(f"  {label:12s}: ok={ok} bad={bad} models={mods} med/max={med:.1f}s/{mx:.1f}s prompt={pt:,} comp={ct:,} reason={rt:,}")


if __name__ == "__main__":
    main()
