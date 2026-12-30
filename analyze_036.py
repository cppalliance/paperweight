"""Analyze Experiment 036: 4-model frontier panel on holdout-v4 (Astra, GPT-5.5 low, Helium low, Claude Opus 5.6 low)."""
import json
from pathlib import Path

from analyze_013 import CRITS
from analyze_022 import cross_agree, fmt, load_paper_arm, stats_block
from analyze_025_026 import journal_totals
from analyze_031 import V4_PAPERS

# Exclude P2645R0 (triage split across not_proposal/early_design) from 9-paper unanimity comparison
SCORED9 = [p for p in V4_PAPERS if p != "P2645R0"]


def main():
    root = Path(__file__).resolve().parent
    arms = {
        "Astra (default)": load_paper_arm(str(root / "experiments/results/031_holdout_v4/astra/r{r}_{pid}.json"), V4_PAPERS),
        "GPT-5.5 (low)": load_paper_arm(str(root / "experiments/results/036_holdout_v4_panel/gpt55_low/r{r}_{pid}.json"), V4_PAPERS),
        "Helium (low)": load_paper_arm(str(root / "experiments/results/031_holdout_v4/helium_low/r{r}_{pid}.json"), V4_PAPERS),
        "Opus 5.6 (low)": load_paper_arm(str(root / "experiments/results/036_holdout_v4_panel/opus56_low/r{r}_{pid}.json"), V4_PAPERS),
    }

    print("=== 1. EXP 036: 4-MODEL PANEL ON HOLDOUT-V4 (10 PAPERS, 9 UNANIMOUSLY SCORED) ===")
    for nm, data in arms.items():
        # stats_block handles not_proposal skipping per model, so also print 9-paper common metrics
        s9 = stats_block(data, SCORED9, CRITS)
        tri = sum(1 for p in V4_PAPERS if len({(data[r][p]["status"], data[r][p]["track"]) for r in (1, 2, 3)}) == 1)
        s9["triage_u"] = tri
        s9["n_docs"] = 10
        fmt(nm, s9)

    print("\n  P2645R0 triage across all 4 models:")
    for nm, data in arms.items():
        print(f"    {nm:16s}: {[data[r]['P2645R0']['status'] for r in (1, 2, 3)]}")

    print("\n=== 2. PAIRWISE MAJORITY-VOTE AGREEMENT (90 PAPER-CHECK PAIRS) ===")
    names = list(arms.keys())
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            ag, tot, _ = cross_agree(arms[names[i]], arms[names[j]], SCORED9, CRITS)
            print(f"  {names[i]:16s} vs {names[j]:16s}: {ag}/{tot} ({100*ag/tot:.1f}%)")

    print("\n=== 3. THE 11 EXP 031 DISAGREEMENTS ACROSS ALL 4 MODELS ===")
    eleven = [
        ("P3349R0", "adoption_cost"),
        ("P3413R0", "future_evolution"),
        ("P3425R0", "alternatives"),
        ("P3433R0", "alternatives"),
        ("P2998R0", "scope_restraint"),
        ("P2998R0", "field_experience"),
        ("P3324R0", "scope_restraint"),
        ("P3367R0", "problem"),
        ("P3367R0", "field_experience"),
        ("P3421R0", "adoption_cost"),
        ("P3421R0", "field_experience"),
    ]
    for pid, cid in eleven:
        idx = CRITS.index(cid)
        parts = [f"{nm.split()[0]}={[int(arms[nm][r][pid]['points'][idx]['present']) for r in (1,2,3)]}" for nm in names]
        print(f"  {pid:8s} :: {cid:19s} | " + " | ".join(parts))

    print("\n=== 4. NEW DIFFS INTRODUCED BY OPUS 5.6 OR GPT-5.5 ===")
    seen_11 = set(eleven)
    for pid in SCORED9:
        for idx, cid in enumerate(CRITS):
            if (pid, cid) in seen_11:
                continue
            majs = {nm: (1 if sum(int(arms[nm][r][pid]["points"][idx]["present"]) for r in (1, 2, 3)) >= 2 else 0) for nm in names}
            if len(set(majs.values())) > 1:
                parts = [f"{nm.split()[0]}={[int(arms[nm][r][pid]['points'][idx]['present']) for r in (1,2,3)]}" for nm in names]
                print(f"  {pid:8s} :: {cid:19s} | " + " | ".join(parts))

    print("\n=== 5. JOURNAL VERIFICATION & TOKENS ===")
    for label, pat in [
        ("Astra (031)", ".papers/runs/031_holdout_v4/astra_*.sqlite"),
        ("GPT-5.5 low", ".papers/runs/036_holdout_v4_panel/gpt55_*.sqlite"),
        ("Helium low (031)", ".papers/runs/031_holdout_v4/he_*.sqlite"),
        ("Opus 5.6 low", ".papers/runs/036_holdout_v4_panel/opus_*.sqlite"),
    ]:
        ok, bad, mods, pt, ct, rt, med, mx = journal_totals(root, pat)
        print(f"  {label:18s}: ok={ok} bad={bad} models={mods} med/max={med:.1f}s/{mx:.1f}s prompt={pt:,} comp={ct:,} reason={rt:,}")


if __name__ == "__main__":
    main()
