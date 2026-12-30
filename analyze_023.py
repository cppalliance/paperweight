"""Analyze Experiment 023 3-run whole-paper repeatability, triage, and mutation deltas."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
key = json.loads((root / ".papers/pilot023/answer_key.json").read_text(encoding="utf-8"))

runs = {1: {}, 2: {}, 3: {}}
for r in (1, 2, 3):
    for s in (1, 2, 3, 4):
        rows = json.loads((root / f"experiments/results/023/r{r}_s{s}.json").read_text(encoding="utf-8"))
        for row in rows:
            runs[r][row["id"]] = row

by_real = {meta["real_id"]: oid for oid, meta in key.items()}

print("=== 1. TRIAGE & SCORES ACROSS 3 RUNS ===")
triage_hits = 0
triage_total = 0
exact_paper_unanimous = 0
proposal_count = 0
crit_unanimous = 0
crit_total = 0
splits = []

for real_id in sorted(by_real):
    oid = by_real[real_id]
    exp_status = key[oid]["expected_status"]
    r1, r2, r3 = runs[1][oid], runs[2][oid], runs[3][oid]
    statuses = [r1["status"], r2["status"], r3["status"]]
    for st in statuses:
        triage_total += 1
        if st == exp_status:
            triage_hits += 1
    scores = [r1["score"], r2["score"], r3["score"]]
    bits = [r1["bits"], r2["bits"], r3["bits"]]
    retries = [r1.get("total_retries", r1.get("triage_retries", 0)) for r1 in (r1, r2, r3)]
    print(f"{real_id:22s} | exp={exp_status:12s} | got={'/'.join(statuses)} | scores={scores} | bits={' / '.join(bits)} | retries={retries}")

    if exp_status != "not_proposal" and all(st == exp_status for st in statuses):
        proposal_count += 1
        if bits[0] == bits[1] == bits[2]:
            exact_paper_unanimous += 1
        for i in range(10):
            crit_total += 1
            b_triple = (bits[0][i], bits[1][i], bits[2][i])
            if b_triple[0] == b_triple[1] == b_triple[2]:
                crit_unanimous += 1
            else:
                cid = r1["points"][i]["id"]
                quotes = [runs[k][oid]["points"][i]["quote"] for k in (1, 2, 3)]
                splits.append((real_id, cid, "".join(b_triple), quotes))

print(f"\nTriage accuracy: {triage_hits}/{triage_total}")
print(f"Exact 10-bit vector identical across all 3 runs: {exact_paper_unanimous}/{proposal_count} papers")
print(f"Per-criterion 3-run unanimity: {crit_unanimous}/{crit_total} ({100*crit_unanimous/max(1,crit_total):.1f}%)")

print("\n=== 2. SPLIT CRITERIA DETAILS ===")
for real_id, cid, bstr, quotes in splits:
    print(f"SPLIT {real_id} :: {cid} -> {bstr}")
    for idx, q in enumerate(quotes, 1):
        print(f"   R{idx}: {q!r}")

print("\n=== 3. MUTATION SENSITIVITY & SPECIFICITY ===")
spec = json.loads((root / "whole-paper-fixtures.json").read_text(encoding="utf-8"))
for mut in spec["mutations"]:
    mid = mut["id"]
    bid = mut["base"]
    exp_delta = mut["expected_delta"]
    moid, boid = by_real[mid], by_real[bid]
    print(f"\nMutation {mid} vs {bid} (expected delta: {exp_delta}):")
    for r in (1, 2, 3):
        mr, br = runs[r][moid], runs[r][boid]
        diffs = {}
        for i in range(10):
            cid = mr["points"][i]["id"]
            d = (1 if mr["points"][i]["present"] else 0) - (1 if br["points"][i]["present"] else 0)
            if d != 0:
                diffs[cid] = d
        ok = diffs == exp_delta
        print(f"   R{r}: base={br['bits']} ({br['score']}) -> mut={mr['bits']} ({mr['score']}) | actual_delta={diffs} | match={ok}")

import sys
if "--quotes" in sys.argv:
    for pid in ("P2662R0", "P2662R0+future_evo", "P2662R0+measurements", "P2900R0", "P3655R0", "P1144R0", "P2300R0"):
        row = runs[1][by_real[pid]]
        print(f"\n=== {pid} ({row['score']}/10) ===")
        for p in row["points"]:
            print(f"  {p['id']:20s} {int(p['present'])} {p['quote'][:120]!r}")
