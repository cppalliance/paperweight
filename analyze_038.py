"""Analyze Experiment 038: Opus 5.6 effort curve (low/med/high) and full 52-doc parity vs Astra, Helium low, DeepSeek."""
import json
import sqlite3
from pathlib import Path

from analyze_013 import CRITS, PAPERS as J_PAPERS, load_human_means, pearson, spearman
from analyze_022 import E11_PAPERS, cross_agree, fmt, load_008_arm, load_paper_arm, stats_block
from analyze_025_026 import V3_PAPERS, journal_totals
from analyze_031 import V4_PAPERS

SCORED9 = [p for p in V4_PAPERS if p != "P2645R0"]


def human_corr(data, ht):
    ms = [sum(data[r][p]["raw_present_count"] for r in (1, 2, 3)) / 3.0 for p in J_PAPERS]
    ys = [ht[p] for p in J_PAPERS]
    return pearson(ms, ys), spearman(ms, ys)


def add_pool(dst, src):
    for k in dst:
        dst[k] += src[k]


def main():
    root = Path(__file__).resolve().parent
    _, ht = load_human_means(root / "2026-12-30-paperweight-ground-data.md")
    e8_pids = sorted(load_008_arm(root / "experiments/results/v2_direct")[1].keys())

    print("=== 1. PART A: OPUS 5.6 EFFORT CURVE (HOLDOUT-V4, 9 UNANIMOUSLY SCORED) ===")
    astra_v4 = load_paper_arm(str(root / "experiments/results/031_holdout_v4/astra/r{r}_{pid}.json"), V4_PAPERS)
    for lbl, tmpl in [
        ("Opus low", "experiments/results/036_holdout_v4_panel/opus56_low/r{r}_{pid}.json"),
        ("Opus medium", "experiments/results/038_opus_effort/medium/r{r}_{pid}.json"),
        ("Opus high", "experiments/results/038_opus_effort/high/r{r}_{pid}.json"),
    ]:
        data = load_paper_arm(str(root / tmpl), V4_PAPERS)
        s = stats_block(data, SCORED9, CRITS)
        s["triage_u"] = sum(1 for p in V4_PAPERS if len({(data[r][p]["status"], data[r][p]["track"]) for r in (1, 2, 3)}) == 1)
        s["n_docs"] = 10
        fmt(lbl, s)
        ag, tot, _ = cross_agree(data, astra_v4, SCORED9, CRITS)
        print(f"    P2645R0={[data[r]['P2645R0']['status'] for r in (1,2,3)]} | agree vs Astra={ag}/{tot} ({100*ag/tot:.1f}%)")

    print("\n=== 2. PART B: FULL 52-DOC DIRECT PARITY (ASTRA vs OPUS 5.6 MEDIUM vs HELIUM LOW) ===")
    cohorts = [
        ("008_direct (16 docs)", e8_pids, {
            "Astra": load_008_arm(root / "experiments/results/025_astra/008_direct"),
            "Opus med": load_008_arm(root / "experiments/results/038_opus_med_parity/008_direct"),
            "Helium low": load_008_arm(root / "experiments/results/022_helium_low/008_direct"),
            "DeepSeek": load_008_arm(root / "experiments/results/v2_direct"),
        }),
        ("011_direct (4 docs)", E11_PAPERS, {
            "Astra": load_paper_arm(str(root / "experiments/results/025_astra/011_direct/r{r}_{pid}.json"), E11_PAPERS),
            "Opus med": load_paper_arm(str(root / "experiments/results/038_opus_med_parity/011_direct/r{r}_{pid}.json"), E11_PAPERS),
            "Helium low": load_paper_arm(str(root / "experiments/results/022_helium_low/011_direct/r{r}_{pid}.json"), E11_PAPERS),
            "DeepSeek": load_paper_arm(str(root / "experiments/results/011/direct/r{r}_{pid}.json"), E11_PAPERS),
        }),
        ("joaquin-10 (10 docs)", J_PAPERS, {
            "Astra": load_paper_arm(str(root / "experiments/results/023_astra/r{r}_{pid}.json"), J_PAPERS),
            "Opus med": load_paper_arm(str(root / "experiments/results/038_opus_med_parity/joaquin/r{r}_{pid}.json"), J_PAPERS),
            "Helium low": load_paper_arm(str(root / "experiments/results/022_helium_low/013_direct/r{r}_{pid}.json"), J_PAPERS),
            "DeepSeek": load_paper_arm(str(root / "experiments/results/013/direct/r{r}_{pid}.json"), J_PAPERS),
        }),
        ("holdout-v3 (12 docs)", V3_PAPERS, {
            "Astra": load_paper_arm(str(root / "experiments/results/026_holdout_v3/astra/r{r}_{pid}.json"), V3_PAPERS),
            "Opus med": load_paper_arm(str(root / "experiments/results/038_opus_med_parity/holdout_v3/r{r}_{pid}.json"), V3_PAPERS),
            "Helium low": load_paper_arm(str(root / "experiments/results/026_holdout_v3/helium_low/r{r}_{pid}.json"), V3_PAPERS),
        }),
        ("holdout-v4 (10 docs, 9 scored)", SCORED9, {
            "Astra": astra_v4,
            "Opus med": load_paper_arm(str(root / "experiments/results/038_opus_effort/medium/r{r}_{pid}.json"), V4_PAPERS),
            "Helium low": load_paper_arm(str(root / "experiments/results/031_holdout_v4/helium_low/r{r}_{pid}.json"), V4_PAPERS),
        }),
    ]

    empty = {"triage_u": 0, "n_docs": 0, "check_u": 0, "check_tot": 0, "ex_vec": 0, "ex_sc": 0, "n_scored": 0, "same_q": 0, "stable_pos": 0, "retries": 0, "subs": 0, "pos": 0, "pos_tot": 0}
    pooled = {k: dict(empty) for k in ("Astra", "Opus med", "Helium low")}
    ag_ao = ag_ah = ag_oh = ag_tot = 0

    for cname, pids, arms in cohorts:
        print(f"\n[{cname}]")
        for mname, data in arms.items():
            s = stats_block(data, pids, CRITS)
            if cname.startswith("holdout-v4"):
                s["triage_u"] = sum(1 for p in V4_PAPERS if len({(data[r][p]["status"], data[r][p]["track"]) for r in (1, 2, 3)}) == 1)
                s["n_docs"] = 10
            fmt(mname, s)
            if mname in pooled:
                add_pool(pooled[mname], s)
            if cname.startswith("joaquin-10"):
                rr, rho = human_corr(data, ht)
                print(f"    human mean (diag): r={rr:.3f} / rho={rho:.3f}")
        a1, t1, _ = cross_agree(arms["Astra"], arms["Opus med"], pids, CRITS)
        a2, _, _ = cross_agree(arms["Astra"], arms["Helium low"], pids, CRITS)
        a3, _, _ = cross_agree(arms["Opus med"], arms["Helium low"], pids, CRITS)
        print(f"    cross-agree: Astra vs Opus={a1}/{t1} ({100*a1/t1:.1f}%) | Astra vs HeL={a2}/{t1} ({100*a2/t1:.1f}%) | Opus vs HeL={a3}/{t1} ({100*a3/t1:.1f}%)")
        ag_ao += a1; ag_ah += a2; ag_oh += a3; ag_tot += t1

    print("\n=== 3. POOLED 52-DOC DIRECT TOTALS (47 UNANIMOUSLY SCORED, 156 RUNS/MODEL) ===")
    for nm in ("Astra", "Opus med", "Helium low"):
        fmt(nm, pooled[nm])
    print(f"  Pooled cross-agree: Astra vs Opus={ag_ao}/{ag_tot} ({100*ag_ao/ag_tot:.1f}%) | Astra vs HeL={ag_ah}/{ag_tot} ({100*ag_ah/ag_tot:.1f}%) | Opus vs HeL={ag_oh}/{ag_tot} ({100*ag_oh/ag_tot:.1f}%)")

    print("\n=== 4. OPUS 5.6 MEDIUM JOURNAL VERIFICATION ===")
    for lbl, pat in [
        ("008_direct", ".papers/runs/038_opus_med_parity/008_direct_*.sqlite"),
        ("011_direct", ".papers/runs/038_opus_med_parity/011_direct_*.sqlite"),
        ("joaquin", ".papers/runs/038_opus_med_parity/joaquin_*.sqlite"),
        ("v3", ".papers/runs/038_opus_med_parity/v3_*.sqlite"),
        ("v4_med", ".papers/runs/038_opus_effort/med_*.sqlite"),
        ("v4_high", ".papers/runs/038_opus_effort/high_*.sqlite"),
    ]:
        ok, bad, mods, pt, ct, rt, med, mx = journal_totals(root, pat)
        print(f"  {lbl:12s}: ok={ok} bad={bad} models={mods} med/max={med:.1f}s/{mx:.1f}s prompt={pt:,} comp={ct:,}")


if __name__ == "__main__":
    main()
