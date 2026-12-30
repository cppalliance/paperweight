"""Build blinded whole-paper inputs and mutation ground truth for Experiment 023."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
spec = json.loads((root / "whole-paper-fixtures.json").read_text(encoding="utf-8"))
out = root / ".papers/pilot023"
out.mkdir(parents=True, exist_ok=True)

papers = {}
key = {}

for entry in spec["natural_papers"]:
    pid = entry["id"]
    raw = (root / f".papers/raw/{pid}.md").read_bytes().decode("utf-8-sig")
    papers[pid] = raw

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

blinded.sort(key=lambda r: r["id"])
# Split into 4 balanced shards (4 papers per shard) so each shard finishes comfortably within a single Runvil wait window.
for shard_idx in range(4):
    shard_items = blinded[shard_idx * 4 : (shard_idx + 1) * 4]
    (out / f"shard_{shard_idx + 1}.json").write_text(
        json.dumps({"items": shard_items}), encoding="utf-8"
    )
    print(
        f"shard_{shard_idx + 1}:",
        [(it["id"], key[it["id"]]["real_id"], key[it["id"]]["bytes"] // 1024) for it in shard_items],
    )

(out / "answer_key.json").write_text(json.dumps(key, indent=2), encoding="utf-8")
