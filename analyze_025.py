"""Analyze Experiment 025 v2 3-run whole-paper repeatability, triage, and mutation deltas."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
key = json.loads((root / ".papers/pilot025/answer_key.json").read_text(encoding="utf-8"))

exp_id = next((a for a in sys.argv[1:] if not a.startswith("-")), "025")
runs = {1: {}, 2: {}, 3: {}}
for r in (1, 2, 3):
    for s in (1, 2, 3, 4):
        rows = json.loads((root / f"experiments/results/{exp_id}/r{r}_s{s}.json").read_text(encoding="utf-8"))
        for row in rows:
            runs[r][row["id"]] = row

by_real = {meta["real_id"]: oid for oid, meta in key.items()}

print("=== 1. TRIAGE & SCORES ACROSS 3 RUNS ===")
triage_hits = 0
triage_total = 0
exact_paper_unanimous = 0
exact_score_unanimous = 0
proposal_count = 0
crit_unanimous = 0
crit_total = 0
splits = []
per_crit_splits = {}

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
    retries = [rk.get("total_retries", rk.get("triage_retries", 0)) for rk in (r1, r2, r3)]
    print(f"{real_id:22s} | exp={exp_status:12s} | got={'/'.join(statuses)} | scores={scores} | bits={' / '.join(bits)} | retries={retries}")

    if exp_status != "not_proposal" and all(st == exp_status for st in statuses):
        proposal_count += 1
        if bits[0] == bits[1] == bits[2]:
            exact_paper_unanimous += 1
        if scores[0] == scores[1] == scores[2]:
            exact_score_unanimous += 1
        for i in range(10):
            crit_total += 1
            cid = r1["points"][i]["id"]
            per_crit_splits.setdefault(cid, [0, 0])
            per_crit_splits[cid][1] += 1
            b_triple = (bits[0][i], bits[1][i], bits[2][i])
            if b_triple[0] == b_triple[1] == b_triple[2]:
                crit_unanimous += 1
                per_crit_splits[cid][0] += 1
            else:
                quotes = [runs[k][oid]["points"][i]["quote"] for k in (1, 2, 3)]
                splits.append((real_id, cid, "".join(b_triple), quotes))

print(f"\nTriage accuracy: {triage_hits}/{triage_total} ({100*triage_hits/triage_total:.1f}%)")
print(f"Exact integer score identical across all 3 runs: {exact_score_unanimous}/{proposal_count} ({100*exact_score_unanimous/proposal_count:.1f}%)")
print(f"Exact 10-bit vector identical across all 3 runs: {exact_paper_unanimous}/{proposal_count} ({100*exact_paper_unanimous/proposal_count:.1f}%)")
print(f"Per-criterion 3-run unanimity: {crit_unanimous}/{crit_total} ({100*crit_unanimous/crit_total:.1f}%)")

print("\n=== PER-CRITERION UNANIMITY ===")
for cid, (u, tot) in per_crit_splits.items():
    print(f"  {cid:20s}: {u}/{tot} ({100*u/tot:.1f}%)")

print("\n=== 2. SPLIT CRITERIA DETAILS ===")
for real_id, cid, bstr, quotes in splits:
    print(f"SPLIT {real_id} :: {cid} -> {bstr}")
    for idx, q in enumerate(quotes, 1):
        print(f"   R{idx}: {q!r}")

print("\n=== 3. MUTATION SENSITIVITY & SPECIFICITY ===")
spec = json.loads((root / "whole-paper-fixtures-v2.json").read_text(encoding="utf-8"))
target_hits = 0
target_total = 0
spec_hits = 0
spec_total = 0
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
            if cid in exp_delta:
                target_total += 1
                if d == exp_delta[cid]:
                    target_hits += 1
            else:
                spec_total += 1
                if d == 0:
                    spec_hits += 1
        ok = diffs == exp_delta
        print(f"   R{r}: base={br['bits']} ({br['score']}) -> mut={mr['bits']} ({mr['score']}) | actual_delta={diffs} | exact={ok}")

print(f"\nTarget bit flips: {target_hits}/{target_total} ({100*target_hits/max(1,target_total):.1f}%)")
print(f"Non-target specificity pairs unchanged: {spec_hits}/{spec_total} ({100*spec_hits/max(1,spec_total):.1f}%)")

if "--quotes" in sys.argv:
    for pid in ("P0661R0", "P2662R0", "P2900R0", "P2300R0", "P2392R0", "P1371R0", "P0645R0", "P3655R0", "P1144R0"):
        row = runs[1][by_real[pid]]
        print(f"\n=== {pid} ({row['score']}/10) ===")
        for p in row["points"]:
            print(f"  {p['id']:20s} {int(p['present'])} {p['quote'][:110]!r}")
