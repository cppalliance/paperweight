"""Build blinded shards for V2 holdout evaluation and single-variable direct-vs-rag ablation."""
import csv
import hashlib
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent

# Verify root paperweight.md and experiments/v2-ablation.md share identical criteria tables.
def extract_criteria_block(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    m = re.search(r"(local COMMON = \{.*?function M\.criteria_for)", text, re.DOTALL)
    assert m, f"criteria block missing in {path}"
    return m.group(1)

assert extract_criteria_block(root / "paperweight.md") == extract_criteria_block(root / "experiments/v2-ablation.md"), (
    "paperweight.md and experiments/v2-ablation.md criteria tables diverged!"
)

hashes = json.loads((root / "holdout-v2-hashes.json").read_text(encoding="utf-8"))
rows = list(csv.DictReader((root / "holdout-v2.csv").read_text(encoding="utf-8").splitlines()))

out_dir = root / ".papers/eval_v2"
out_dir.mkdir(parents=True, exist_ok=True)

items = []
answer_key = {}
for row in rows:
    pid = row["paper"]
    raw_bytes = (root / f".papers/holdout-v2/{pid}.md").read_bytes()
    assert hashlib.sha256(raw_bytes).hexdigest() == hashes[pid]["sha256"], f"hash mismatch on {pid}"
    text = raw_bytes.decode("utf-8-sig")
    oid = hashlib.sha256((pid + "\0" + text).encode("utf-8")).hexdigest()[:12]
    items.append({"id": oid, "paper": text})
    answer_key[oid] = {
        "real_id": pid,
        "mailing": row["mailing"],
        "csv_expected_triage": row["expected_triage"],
        "size_bytes": len(raw_bytes),
        "size_bucket": row["size_bucket"],
    }

# Balance 4 shards by byte size so large papers (>65 KB) are evenly distributed.
items.sort(key=lambda r: answer_key[r["id"]]["size_bytes"], reverse=True)
shards = [[], [], [], []]
shard_bytes = [0, 0, 0, 0]
for it in items:
    idx = min(range(4), key=lambda i: (len(shards[i]), shard_bytes[i]))
    shards[idx].append(it)
    shard_bytes[idx] += answer_key[it["id"]]["size_bytes"]

for idx, s_items in enumerate(shards, 1):
    s_items.sort(key=lambda r: r["id"])
    (out_dir / f"shard_{idx}.json").write_text(json.dumps({"items": s_items}), encoding="utf-8")
    print(
        f"shard_{idx} ({len(s_items)} docs, {shard_bytes[idx - 1] // 1024} KB):",
        [(it["id"], answer_key[it["id"]]["real_id"]) for it in s_items],
    )

(out_dir / "answer_key.json").write_text(json.dumps(answer_key, indent=2) + "\n", encoding="utf-8")
print("Criteria parity check passed; wrote 4 blinded shards for 16 holdout docs.")
