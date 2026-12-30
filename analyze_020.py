"""Analyze Experiment 020: Gemini Helium effort ablation (low vs high vs xhigh) vs Exp 018 DeepSeek."""
import json
import sqlite3
from pathlib import Path

from analyze_013 import CRITS, PAPERS, load_human_means, pearson, spearman
from analyze_018 import load_arm, summarize


def journal_stats(db_paths):
    durs = []
    reasoning = prompt_tok = comp_tok = 0
    models, statuses = set(), set()
    for p in db_paths:
        con = sqlite3.connect(str(p))
        row = con.execute("SELECT model, status, started_at, ended_at FROM runs WHERE run_id=1").fetchone()
        models.add(row[0])
        statuses.add(row[1])
        if isinstance(row[2], (int, float)) and isinstance(row[3], (int, float)):
            durs.append((row[3] - row[2]) / 1000.0)
        tables = {t[0] for t in con.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
        if "records" in tables:
            for (payload,) in con.execute("SELECT payload FROM records").fetchall():
                if payload and "reasoning" in payload:
                    pass
        con.close()
    durs.sort()
    return {
        "n": len(db_paths),
        "models": models,
        "statuses": statuses,
        "min": durs[0] if durs else 0.0,
        "med": durs[len(durs) // 2] if durs else 0.0,
        "max": durs[-1] if durs else 0.0,
    }


def pos_rate(data):
    pos = tot = 0
    for r in (1, 2, 3):
        for pid in PAPERS:
            pts = data[r][pid]["points"]
            pos += sum(1 for pt in pts if pt["present"])
            tot += len(pts)
    return pos, tot


def agree_vs(a, b):
    agree = total = 0
    diffs = []
    for pid in PAPERS:
        for i, cid in enumerate(CRITS):
            av = [int(a[r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            bv = [int(b[r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            am = 1 if sum(av) >= 2 else 0
            bm = 1 if sum(bv) >= 2 else 0
            total += 1
            if am == bm:
                agree += 1
            else:
                aq = next((a[r][pid]["points"][i]["quote"] for r in (1, 2, 3) if int(a[r][pid]["points"][i]["present"]) == am), "")
                bq = next((b[r][pid]["points"][i]["quote"] for r in (1, 2, 3) if int(b[r][pid]["points"][i]["present"]) == bm), "")
                diffs.append((pid, cid, av, bv, aq, bq))
    return agree, total, diffs


def main():
    root = Path(__file__).resolve().parent
    _, human_totals = load_human_means(root / "2026-12-30-paperweight-ground-data.md")

    arms = {
        "helium_low": load_arm(str(root / "experiments/results/020_effort/low/r{r}_{pid}.json")),
        "helium_high_018": load_arm(str(root / "experiments/results/018_v2/helium/r{r}_{pid}.json")),
        "helium_xhigh": load_arm(str(root / "experiments/results/020_effort/xhigh/r{r}_{pid}.json")),
        "deepseek_018": load_arm(str(root / "experiments/results/018_v2/deepseek/r{r}_{pid}.json")),
    }

    print("=== 1. HELIUM EFFORT ABLATION (LOW / HIGH / XHIGH) VS DEEPSEEK EXP 018 ===")
    for name, data in arms.items():
        summarize(name, data, human_totals)
        p, t = pos_rate(data)
        print(f"    positive rate: {p}/{t} ({100*p/t:.1f}%)")

    print("\n=== 2. JOURNAL VERIFICATION & DURATIONS ===")
    for label, glob_pat in [
        ("helium_low", ".papers/runs/020_effort/low_*.sqlite"),
        ("helium_high_018", ".papers/runs/018_v2/he_*.sqlite"),
        ("helium_xhigh", ".papers/runs/020_effort/xhigh_*.sqlite"),
        ("deepseek_018", ".papers/runs/018_v2/ds_*.sqlite"),
    ]:
        st = journal_stats(sorted(root.glob(glob_pat)))
        print(f"  {label:16s}: n={st['n']} models={st['models']} statuses={st['statuses']} dur min/med/max={st['min']:.1f}s / {st['med']:.1f}s / {st['max']:.1f}s")

    print("\n=== 3. PAIRWISE MAJORITY-VOTE AGREEMENT ===")
    for a_name, b_name in [
        ("helium_low", "helium_high_018"),
        ("helium_xhigh", "helium_high_018"),
        ("helium_low", "helium_xhigh"),
        ("helium_low", "deepseek_018"),
        ("helium_high_018", "deepseek_018"),
        ("helium_xhigh", "deepseek_018"),
    ]:
        ag, tot, diffs = agree_vs(arms[a_name], arms[b_name])
        print(f"\n  {a_name} vs {b_name}: {ag}/{tot} ({100*ag/tot:.1f}%)")
        for pid, cid, av, bv, aq, bq in diffs:
            print(f"    DIFF {pid:8s} :: {cid:19s} | {a_name}={av} {b_name}={bv}")

    print("\n=== 4. THE 7 EXP 018 CROSS-MODEL DISAGREEMENTS ACROSS EFFORTS ===")
    seven = [
        ("P3091R6", "future_evolution"),
        ("P2806R5", "future_evolution"),
        ("P2719R7", "future_evolution"),
        ("P3045R9", "quantitative_reach"),
        ("P3100R8", "checkable_artifact"),
        ("P2826R4", "scope_restraint"),
        ("P2287R6", "alternatives"),
    ]
    for pid, cid in seven:
        idx = CRITS.index(cid)
        row = []
        for nm in ("helium_low", "helium_high_018", "helium_xhigh", "deepseek_018"):
            vs = [int(arms[nm][r][pid]["points"][idx]["present"]) for r in (1, 2, 3)]
            row.append(f"{nm}={vs}")
        print(f"  {pid:8s} :: {cid:19s} | " + " | ".join(row))

    print("\n=== 5. P3045R9 & P2728R14 TARGET CHECKS ===")
    fe = CRITS.index("future_evolution")
    for pid in ("P3045R9", "P2728R14"):
        row = []
        for nm in ("helium_low", "helium_high_018", "helium_xhigh", "deepseek_018"):
            vs = [int(arms[nm][r][pid]["points"][fe]["present"]) for r in (1, 2, 3)]
            row.append(f"{nm}={vs}")
        print(f"  {pid:8s} :: future_evolution    | " + " | ".join(row))
    for nm in ("helium_low", "helium_high_018", "helium_xhigh", "deepseek_018"):
        ts = [arms[nm][r]["P3045R9"]["status"] for r in (1, 2, 3)]
        print(f"  P3045R9  :: triage {nm:16s} = {ts}")


if __name__ == "__main__":
    main()
