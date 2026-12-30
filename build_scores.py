"""Assemble scores.csv across all 37 R0 candidates (sorted by Paperweight score) and summarize evidence prevalence."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent

# Load the 9 natural candidates + 2 controls from Experiment 034 R1
key_034 = json.loads((root / ".papers/pilot032/answer_key.json").read_text(encoding="utf-8"))
r1_034 = {}
for s in (1, 2, 3, 4):
    for row in json.load(open(root / f"experiments/results/034/r1_s{s}.json", encoding="utf-8")):
        meta = key_034[row["id"]]
        if meta["base_id"] is None:
            r1_034[meta["real_id"]] = row

# Load the remaining 28 R0 candidates from corpus shards 1..4
key_rem = json.loads((root / ".papers/eval_corpus/answer_key.json").read_text(encoding="utf-8"))
rem_rows = {}
for s in (1, 2, 3, 4):
    for row in json.load(open(root / f"experiments/results/corpus/s{s}.json", encoding="utf-8")):
        meta = key_rem[row["id"]]
        rem_rows[meta["real_id"]] = row

all_results = {**r1_034, **rem_rows}

cand_meta = list(csv.DictReader((root / "candidates.csv").read_text(encoding="utf-8").splitlines()))
records = []
crit_ids = ["problem", "quantitative_reach", "alternatives", "scope_restraint", "adoption_cost", "future_evolution", "benchmarks", "why_standard", "checkable_artifact", "field_experience"]

for c in cand_meta:
    pid = c["paper"]
    res = all_results[pid]
    row = {
        "paper": pid,
        "mailing": c["mailing"],
        "feature": c["feature"],
        "track": res["status"],
        "score": res["score"] if res["score"] is not None else "",
        "bits": res["bits"],
    }
    pts = {p["id"]: int(bool(p["present"])) for p in res.get("points", [])}
    for cid in crit_ids:
        row[cid] = pts.get(cid, "")
    records.append(row)

records.sort(key=lambda r: (-(r["score"] if isinstance(r["score"], int) else -1), r["mailing"], r["paper"]))

fieldnames = ["paper", "mailing", "feature", "track", "score", "bits"] + crit_ids
with open(root / "scores.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(records)

print("=== 37-PAPER R0 MAILING LEADERBOARD ===")
for r in records:
    print(f"{str(r['score']).rjust(2)}/10 | {r['paper']:8s} | {r['mailing']} | {r['track']:12s} | {r['bits']:10s} | {r['feature']}")

scored = [r for r in records if isinstance(r["score"], int)]
print(f"\nScored proposals: {len(scored)}/{len(records)} (not_proposal flagged: {len(records) - len(scored)})")
print("\n=== EVIDENCE PREVALENCE ACROSS SCORED R0 PROPOSALS ===")
for cid in crit_ids:
    hits = sum(r[cid] for r in scored)
    print(f"  {cid:20s}: {hits:2d}/{len(scored)} ({100*hits/len(scored):.1f}%)")
