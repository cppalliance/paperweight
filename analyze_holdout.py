"""Analyze the blind out-of-sample 12-document holdout across 3 independent runs."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
key = json.loads((root / ".papers/eval_holdout/answer_key.json").read_text(encoding="utf-8"))

runs = {1: {}, 2: {}, 3: {}}
for r in (1, 2, 3):
    for s in (1, 2, 3):
        rows = json.loads((root / f"experiments/results/holdout/r{r}_s{s}.json").read_text(encoding="utf-8"))
        for row in rows:
            runs[r][row["id"]] = row

by_real = {meta["real_id"]: oid for oid, meta in key.items()}

print("=== OUT-OF-SAMPLE HOLDOUT (12 UNTOUCHED DOCUMENTS x 3 RUNS) ===")
triage_kind_hits = 0
triage_kind_total = 0
triage_status_unanimous = 0
exact_vec_unanimous = 0
exact_score_unanimous = 0
proposal_count = 0
crit_unanimous = 0
crit_total = 0
splits = []

for real_id in sorted(by_real):
    oid = by_real[real_id]
    meta = key[oid]
    r1, r2, r3 = runs[1][oid], runs[2][oid], runs[3][oid]
    statuses = [r1["status"], r2["status"], r3["status"]]
    if statuses[0] == statuses[1] == statuses[2]:
        triage_status_unanimous += 1
    for st in statuses:
        triage_kind_total += 1
        got_kind = "non_proposal" if st == "not_proposal" else "proposal"
        if got_kind == meta["kind"]:
            triage_kind_hits += 1
    scores = [r1["score"], r2["score"], r3["score"]]
    bits = [r1["bits"], r2["bits"], r3["bits"]]
    print(f"{real_id:10s} ({meta['kind']:12s}, {meta['area']:8s}) | got={'/'.join(statuses)} | scores={scores} | bits={' / '.join(bits)}")

    if meta["kind"] == "proposal" and all(st != "not_proposal" for st in statuses) and statuses[0] == statuses[1] == statuses[2]:
        proposal_count += 1
        if bits[0] == bits[1] == bits[2]:
            exact_vec_unanimous += 1
        if scores[0] == scores[1] == scores[2]:
            exact_score_unanimous += 1
        for i in range(10):
            crit_total += 1
            b_triple = (bits[0][i], bits[1][i], bits[2][i])
            if b_triple[0] == b_triple[1] == b_triple[2]:
                crit_unanimous += 1
            else:
                cid = r1["points"][i]["id"]
                quotes = [runs[k][oid]["points"][i]["quote"] for k in (1, 2, 3)]
                splits.append((real_id, cid, "".join(b_triple), quotes))

print(f"\nProposal vs non-proposal accuracy: {triage_kind_hits}/{triage_kind_total} ({100*triage_kind_hits/triage_kind_total:.1f}%)")
print(f"Track/status 3-run unanimity: {triage_status_unanimous}/{len(by_real)} ({100*triage_status_unanimous/len(by_real):.1f}%)")
print(f"Exact integer score identical across all 3 runs: {exact_score_unanimous}/{proposal_count} ({100*exact_score_unanimous/max(1,proposal_count):.1f}%)")
print(f"Exact 10-bit vector identical across all 3 runs: {exact_vec_unanimous}/{proposal_count} ({100*exact_vec_unanimous/max(1,proposal_count):.1f}%)")
print(f"Out-of-sample per-criterion 3-run unanimity: {crit_unanimous}/{crit_total} ({100*crit_unanimous/max(1,crit_total):.1f}%)")

for real_id, cid, bstr, quotes in splits:
    print(f"SPLIT {real_id} :: {cid} -> {bstr}")
    for idx, q in enumerate(quotes, 1):
        print(f"   R{idx}: {q!r}")
