"""Build blinded whole-paper inputs and mutation ground truth for Experiment 025."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
spec = json.loads((root / "whole-paper-fixtures-v2.json").read_text(encoding="utf-8"))
out = root / ".papers/pilot025"
out.mkdir(parents=True, exist_ok=True)

papers = {}
key = {}

for entry in spec["natural_papers"]:
    pid = entry["id"]
    papers[pid] = (root / f".papers/raw/{pid}.md").read_bytes().decode("utf-8-sig")

for mut in spec["mutations"]:
    mid = mut["id"]
    base_bytes = (root / f".papers/raw/{mut['base']}.md").read_bytes()
    if hashlib.sha256(base_bytes).hexdigest() != mut["sha256"]:
        raise ValueError(f"hash mismatch on {mut['base']}")
    text = base_bytes.decode("utf-8-sig")
    for old, new in mut["edits"]:
        if text.count(old) != 1:
            raise ValueError(f"{mid}: edit pattern matched {text.count(old)} times")
        text = text.replace(old, new, 1)
    papers[mid] = text

all_entries = (
    [(e["id"], e["expected_status"], None, None) for e in spec["natural_papers"]]
    + [(m["id"], m["expected_status"], m["base"], m["expected_delta"]) for m in spec["mutations"]]
)

blinded = []
for real_id, expected_status, base_id, delta in all_entries:
    text = papers[real_id]
    opaque = hashlib.sha256((real_id + "\0" + text).encode("utf-8")).hexdigest()[:12]
    blinded.append({"id": opaque, "paper": text})
    key[opaque] = {
        "real_id": real_id,
        "expected_status": expected_status,
        "base_id": base_id,
        "expected_delta": delta,
        "bytes": len(text.encode("utf-8")),
    }

# Balance shards by byte size so the two 170+ KB papers sit in separate shards!
blinded.sort(key=lambda r: key[r["id"]]["bytes"], reverse=True)
shards = [[], [], [], []]
shard_bytes = [0, 0, 0, 0]
for item in blinded:
    idx = min(range(4), key=lambda i: shard_bytes[i])
    shards[idx].append(item)
    shard_bytes[idx] += key[item["id"]]["bytes"]

for idx, shard_items in enumerate(shards, 1):
    shard_items.sort(key=lambda r: r["id"])
    (out / f"shard_{idx}.json").write_text(
        json.dumps({"items": shard_items}), encoding="utf-8"
    )
    print(
        f"shard_{idx} ({shard_bytes[idx - 1] // 1024} KB):",
        [(it["id"], key[it["id"]]["real_id"]) for it in shard_items],
    )

(out / "answer_key.json").write_text(json.dumps(key, indent=2), encoding="utf-8")
