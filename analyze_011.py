"""Analyze Experiment 011: direct vs rag vs hybrid_dossier on 175-305 KB WG21 papers."""
import json
from pathlib import Path

CRITS = [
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
PAPERS = ["P2300R0", "P2392R0", "P0709R0", "P3045R0"]
ARMS = ["direct", "hybrid_dossier", "rag"]

root = Path(__file__).resolve().parent
data = {}
for arm in ARMS:
    data[arm] = {}
    for r in (1, 2, 3):
        data[arm][r] = {}
        for pid in PAPERS:
            rows = json.loads((root / f"experiments/results/011/{arm}/r{r}_{pid}.json").read_text(encoding="utf-8"))
            data[arm][r][pid] = rows[0]

print("=== 1. ARM SUMMARY (4 EXTREME PAPERS: 176-305 KB, 3 RUNS EACH) ===")
for arm in ARMS:
    triage_u = check_u = check_tot = ex_vec = ex_sc = stable_pos = same_q = retries = subs = 0
    for pid in PAPERS:
        rows = [data[arm][r][pid] for r in (1, 2, 3)]
        retries += sum(row.get("total_retries", 0) for row in rows)
        subs += sum(1 + len(row.get("points", [])) for row in rows)
        if len({(row["status"], row["track"]) for row in rows}) == 1:
            triage_u += 1
        bs = [row["bits"] for row in rows]
        cs = [row["raw_present_count"] for row in rows]
        if len(set(bs)) == 1:
            ex_vec += 1
        if len(set(cs)) == 1:
            ex_sc += 1
        for i in range(10):
            check_tot += 1
            if len({b[i] for b in bs}) == 1:
                check_u += 1
            if all(b[i] == "1" for b in bs):
                stable_pos += 1
                if len({row["points"][i]["quote"] for row in rows}) == 1:
                    same_q += 1
    print(f"  {arm:15s}: triage_u={triage_u}/4 | rep={check_u}/{check_tot} ({100*check_u/check_tot:.1f}%) | exact_vec={ex_vec}/4 | exact_score={ex_sc}/4 | quote_stab={same_q}/{stable_pos} | retries={retries}/{subs} ({100*retries/max(1,subs):.1f}%)")
    for pid in PAPERS:
        rows = [data[arm][r][pid] for r in (1, 2, 3)]
        print(f"    {pid}: {'/'.join(r['status'] for r in rows)} | scores={[r['raw_present_count'] for r in rows]} | bits={' / '.join(r['bits'] for r in rows)}")

print("\n=== 2. CROSS-ARM DIFFERENCES (MAJORITY VOTE PER ARM, FOR DIAGNOSTIC INSPECTION ONLY) ===")
for pid in PAPERS:
    for i, cid in enumerate(CRITS):
        arm_votes = {}
        for arm in ARMS:
            votes = [int(data[arm][r][pid]["points"][i]["present"]) for r in (1, 2, 3)]
            maj = 1 if sum(votes) >= 2 else 0
            q = next((data[arm][r][pid]["points"][i]["quote"] for r in (1, 2, 3) if int(data[arm][r][pid]["points"][i]["present"]) == maj), "")
            arm_votes[arm] = (maj, votes, q)
        if len({v[0] for v in arm_votes.values()}) > 1:
            print(f"DIFF {pid} :: {cid}")
            for arm in ARMS:
                maj, votes, q = arm_votes[arm]
                print(f"   {arm:15s}: maj={maj} votes={votes} q={q[:120]!r}")
