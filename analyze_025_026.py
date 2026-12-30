"""Analyze Experiments 025 (Astra 30-paper direct parity) and 026 (fresh holdout-v3: Astra vs Helium low)."""
import json
import sqlite3
from pathlib import Path

from analyze_013 import CRITS, PAPERS as J_PAPERS
from analyze_022 import E11_PAPERS, cross_agree, fmt, load_008_arm, load_paper_arm, stats_block

V3_PAPERS = [
    "P2930R0", "P3933R0", "P3833R0", "P4453R0",
    "P2795R0", "P2946R0", "P4452R0", "P4449R0",
    "P4431R0", "P2921R0", "N5065", "N5033",
]


def journal_totals(root: Path, glob_pat: str):
    dbs = sorted(root.glob(glob_pat))
    ok = bad = pt = ct = rt = 0
    models = set()
    durs = []
    for db in dbs:
        con = sqlite3.connect(str(db))
        s, e, st, mod = con.execute("SELECT started_at, ended_at, status, model FROM runs WHERE run_id=1").fetchone()
        models.add(mod)
        if st == "completed":
            ok += 1
            if isinstance(s, (int, float)) and isinstance(e, (int, float)):
                durs.append((e - s) / 1000.0)
            for (ans,) in con.execute("SELECT answer FROM records WHERE kind='answer' AND answer LIKE '%prompt_tokens%'").fetchall():
                u = json.loads(ans).get("Ok", {}).get("metrics", {}).get("usage") or {}
                pt += u.get("prompt_tokens", 0) or 0
                ct += u.get("completion_tokens", 0) or 0
                rt += u.get("reasoning_tokens", 0) or 0
        else:
            bad += 1
        con.close()
    durs.sort()
    med = durs[len(durs) // 2] if durs else 0.0
    mx = durs[-1] if durs else 0.0
    return ok, bad, models, pt, ct, rt, med, mx


def main():
    root = Path(__file__).resolve().parent
    e8_pids = sorted(load_008_arm(root / "experiments/results/v2_direct")[1].keys())

    print("=== 1. EXP 025: 3-FAMILY DIRECT PARITY (30 DOCS, 28 SCORED, 7.8-431 KB) ===")
    cohorts = [
        ("008_direct (16 docs)", e8_pids, {
            "DeepSeek": load_008_arm(root / "experiments/results/v2_direct"),
            "Helium low": load_008_arm(root / "experiments/results/022_helium_low/008_direct"),
            "Astra": load_008_arm(root / "experiments/results/025_astra/008_direct"),
        }),
        ("011_direct (4 docs)", E11_PAPERS, {
            "DeepSeek": load_paper_arm(str(root / "experiments/results/011/direct/r{r}_{pid}.json"), E11_PAPERS),
            "Helium low": load_paper_arm(str(root / "experiments/results/022_helium_low/011_direct/r{r}_{pid}.json"), E11_PAPERS),
            "Astra": load_paper_arm(str(root / "experiments/results/025_astra/011_direct/r{r}_{pid}.json"), E11_PAPERS),
        }),
        ("013_direct (10 docs)", J_PAPERS, {
            "DeepSeek": load_paper_arm(str(root / "experiments/results/013/direct/r{r}_{pid}.json"), J_PAPERS),
            "Helium low": load_paper_arm(str(root / "experiments/results/022_helium_low/013_direct/r{r}_{pid}.json"), J_PAPERS),
            "Astra (018 word)": load_paper_arm(str(root / "experiments/results/023_astra/r{r}_{pid}.json"), J_PAPERS),
        }),
    ]
    pooled = {k: {"triage_u": 0, "n_docs": 0, "check_u": 0, "check_tot": 0, "ex_vec": 0, "ex_sc": 0, "n_scored": 0, "same_q": 0, "stable_pos": 0, "retries": 0, "subs": 0, "pos": 0, "pos_tot": 0} for k in ("DeepSeek", "Helium low", "Astra")}
    for cname, pids, arms in cohorts:
        print(f"\n[{cname}]")
        for mname, data in arms.items():
            s = stats_block(data, pids, CRITS)
            fmt(mname, s)
            pk = "Astra" if mname.startswith("Astra") else mname
            for k in pooled[pk]:
                pooled[pk][k] += s[k]
    print("\n[POOLED DIRECT (30 docs, 28 scored, 90 runs/model)]")
    for mname in ("DeepSeek", "Helium low", "Astra"):
        fmt(mname, pooled[mname])
    print("  (Note: Astra's 10 Joaquin papers used Exp 018 tightened wording; 008 and 011 matched DS and Helium low byte-for-byte.)")

    # Cross-agree Astra vs DS and Astra vs Helium low on 008 and 011
    for cname, pids, arms in cohorts[:2]:
        ag_d, tot, _ = cross_agree(arms["Astra"], arms["DeepSeek"], pids, CRITS)
        ag_h, _, _ = cross_agree(arms["Astra"], arms["Helium low"], pids, CRITS)
        print(f"  {cname} cross-agree: Astra vs DS = {ag_d}/{tot} ({100*ag_d/tot:.1f}%) | Astra vs HeL = {ag_h}/{tot} ({100*ag_h/tot:.1f}%)")

    print("\n=== 2. EXP 026: FRESH UNTOUCHED HOLDOUT-V3 (12 DOCS, EXP 018 WORDING) ===")
    v3_a = load_paper_arm(str(root / "experiments/results/026_holdout_v3/astra/r{r}_{pid}.json"), V3_PAPERS)
    v3_h = load_paper_arm(str(root / "experiments/results/026_holdout_v3/helium_low/r{r}_{pid}.json"), V3_PAPERS)
    sa = stats_block(v3_a, V3_PAPERS, CRITS)
    sh = stats_block(v3_h, V3_PAPERS, CRITS)
    fmt("Astra (default)", sa)
    fmt("Helium low", sh)
    print("\n  Per-paper triage & bits:")
    for pid in V3_PAPERS:
        at = "/".join(v3_a[r][pid]["status"] for r in (1, 2, 3))
        ht = "/".join(v3_h[r][pid]["status"] for r in (1, 2, 3))
        ab = " / ".join(v3_a[r][pid]["bits"] for r in (1, 2, 3))
        hb = " / ".join(v3_h[r][pid]["bits"] for r in (1, 2, 3))
        print(f"    {pid:8s} | Astra={at:38s} {ab}")
        print(f"             | HeLow={ht:38s} {hb}")

    ag, tot, diffs = cross_agree(v3_a, v3_h, V3_PAPERS, CRITS)
    print(f"\n  Cross-model majority-vote agreement (holdout-v3): {ag}/{tot} ({100*ag/tot:.1f}%)")
    for pid, cid, av, hv in diffs:
        idx = CRITS.index(cid)
        am = 1 if sum(av) >= 2 else 0
        hm = 1 if sum(hv) >= 2 else 0
        aq = next((v3_a[r][pid]["points"][idx]["quote"] for r in (1, 2, 3) if int(v3_a[r][pid]["points"][idx]["present"]) == am), "")
        hq = next((v3_h[r][pid]["points"][idx]["quote"] for r in (1, 2, 3) if int(v3_h[r][pid]["points"][idx]["present"]) == hm), "")
        print(f"    DIFF {pid:8s} :: {cid:19s} | Astra={av} HeLow={hv}")
        if aq:
            print(f"         Astra: {aq[:160]!r}")
        if hq:
            print(f"         HeLow: {hq[:160]!r}")

    print("\n=== 3. JOURNAL VERIFICATION & TOKEN/LATENCY TOTALS ===")
    for label, pat in [
        ("025 astra 008_direct", ".papers/runs/025_astra/008_direct_*.sqlite"),
        ("025 astra 011_direct", ".papers/runs/025_astra/011_direct_*.sqlite"),
        ("026 astra v3", ".papers/runs/026_holdout_v3/astra_*.sqlite"),
        ("026 he_low v3", ".papers/runs/026_holdout_v3/he_low_*.sqlite"),
    ]:
        ok, bad, mods, pt, ct, rt, med, mx = journal_totals(root, pat)
        print(f"  {label:22s}: ok={ok} bad={bad} models={mods} med/max={med:.1f}s/{mx:.1f}s prompt={pt:,} comp={ct:,} reason={rt:,}")


if __name__ == "__main__":
    main()
