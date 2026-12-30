"""Analyze Experiment 023: openai-responses/gpt-6.3-astra vs Helium (low/high/xhigh) vs DeepSeek (Exp 018)."""
import json
import sqlite3
from pathlib import Path

from analyze_013 import CRITS, PAPERS, load_human_means
from analyze_018 import load_arm, summarize
from analyze_020 import agree_vs, pos_rate


def journal_usage(glob_pat: str, docs_expected: int = 30):
    dbs = sorted(Path(".").glob(glob_pat))
    pt = ct = rt = calls = docs = 0
    durs = []
    models, statuses = set(), set()
    for db in dbs:
        con = sqlite3.connect(str(db))
        s, e, st, mod = con.execute("SELECT started_at, ended_at, status, model FROM runs WHERE run_id=1").fetchone()
        models.add(mod)
        statuses.add(st)
        if st != "completed":
            con.close()
            continue
        docs += 1
        if isinstance(s, (int, float)) and isinstance(e, (int, float)):
            durs.append((e - s) / 1000.0)
        for (ans,) in con.execute("SELECT answer FROM records WHERE kind='answer' AND answer LIKE '%prompt_tokens%'").fetchall():
            j = json.loads(ans)
            u = j.get("Ok", {}).get("metrics", {}).get("usage") or {}
            if u:
                calls += 1
                pt += u.get("prompt_tokens", 0) or 0
                ct += u.get("completion_tokens", 0) or 0
                rt += u.get("reasoning_tokens", 0) or 0
        con.close()
    durs.sort()
    return {
        "n_dbs": len(dbs),
        "docs": docs,
        "calls": calls,
        "models": models,
        "statuses": statuses,
        "prompt": pt,
        "comp": ct,
        "reasoning": rt,
        "avg_reason": rt / max(1, docs),
        "min_s": durs[0] if durs else 0.0,
        "med_s": durs[len(durs) // 2] if durs else 0.0,
        "max_s": durs[-1] if durs else 0.0,
    }


def main():
    root = Path(__file__).resolve().parent
    _, human_totals = load_human_means(root / "2026-12-30-paperweight-ground-data.md")
    arms = {
        "astra_default": load_arm(str(root / "experiments/results/023_astra/r{r}_{pid}.json")),
        "helium_low": load_arm(str(root / "experiments/results/020_effort/low/r{r}_{pid}.json")),
        "helium_high_018": load_arm(str(root / "experiments/results/018_v2/helium/r{r}_{pid}.json")),
        "helium_xhigh": load_arm(str(root / "experiments/results/020_effort/xhigh/r{r}_{pid}.json")),
        "deepseek_018": load_arm(str(root / "experiments/results/018_v2/deepseek/r{r}_{pid}.json")),
    }
    print("=== 1. EXP 023 THREE-FAMILY COMPARISON (JOAQUIN 10, EXP 018 WORDING) ===")
    for name, data in arms.items():
        summarize(name, data, human_totals)
        p, t = pos_rate(data)
        print(f"    positive rate: {p}/{t} ({100*p/t:.1f}%)")

    print("\n=== 2. JOURNALS, DURATIONS, TOKENS ===")
    for label, pat in [
        ("astra_default", ".papers/runs/023_astra/*.sqlite"),
        ("helium_low", ".papers/runs/020_effort/low_*.sqlite"),
        ("helium_high_018", ".papers/runs/018_v2/he_*.sqlite"),
        ("helium_xhigh", ".papers/runs/020_effort/xhigh_*.sqlite"),
        ("deepseek_018", ".papers/runs/018_v2/ds_*.sqlite"),
    ]:
        u = journal_usage(pat)
        print(f"  {label:16s}: dbs={u['n_dbs']} ok={u['docs']} models={u['models']} statuses={u['statuses']} dur={u['min_s']:.1f}/{u['med_s']:.1f}/{u['max_s']:.1f}s prompt={u['prompt']:,} comp={u['comp']:,} reason={u['reasoning']:,} ({u['avg_reason']:,.0f}/doc)")

    print("\n=== 3. ASTRA MAJORITY-VOTE AGREEMENT ===")
    for other in ("helium_low", "helium_high_018", "helium_xhigh", "deepseek_018"):
        ag, tot, diffs = agree_vs(arms["astra_default"], arms[other])
        print(f"  astra_default vs {other:16s}: {ag}/{tot} ({100*ag/tot:.1f}%) | diffs={[(p, c, a, b) for p, c, a, b, _, _ in diffs]}")


if __name__ == "__main__":
    main()
