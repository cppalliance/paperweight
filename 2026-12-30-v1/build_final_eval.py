"""Download validation holdout and build shards for out-of-sample validation and 37-paper corpus."""
import csv
import hashlib
import json
import urllib.request
from pathlib import Path

import sys

root = Path(__file__).resolve().parent
val_dir = root / ".papers/validation"
val_dir.mkdir(parents=True, exist_ok=True)

if len(sys.argv) > 1:
    payload = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()[0])
    assert not payload.get("errors"), f"MCP errors: {payload.get('errors')}"
    for pid, exp_bytes, url in payload["rows"]:
        dest = val_dir / f"{pid}.md"
        if not dest.exists() or dest.stat().st_size != exp_bytes:
            urllib.request.urlretrieve(url, dest)
        assert dest.stat().st_size == exp_bytes

val_hashes = {
    p.stem: hashlib.sha256(p.read_bytes()).hexdigest()
    for p in sorted(val_dir.glob("*.md"))
}

# 1. Build blinded out-of-sample validation shards (3 shards of 4 docs)
val_out = root / ".papers/eval_holdout"
val_out.mkdir(parents=True, exist_ok=True)
val_key = {}
val_items = []
for row in csv.DictReader((root / "validation.csv").read_text(encoding="utf-8").splitlines()):
    pid = row["paper"]
    text = (val_dir / f"{pid}.md").read_bytes().decode("utf-8-sig")
    oid = hashlib.sha256((pid + "\0" + text).encode("utf-8")).hexdigest()[:12]
    val_items.append({"id": oid, "paper": text})
    val_key[oid] = {
        "real_id": pid,
        "mailing": row["mailing"],
        "area": row["area"],
        "kind": row["kind"],
        "title": row["title"],
        "sha256": val_hashes[pid],
        "bytes": len(text.encode("utf-8")),
    }

val_items.sort(key=lambda r: val_key[r["id"]]["bytes"], reverse=True)
vshards = [[], [], []]
for idx, it in enumerate(val_items):
    vshards[idx % 3].append(it)
for idx, s_items in enumerate(vshards, 1):
    s_items.sort(key=lambda r: r["id"])
    (val_out / f"shard_{idx}.json").write_text(json.dumps({"items": s_items}), encoding="utf-8")
    print(f"holdout shard_{idx}:", [(it["id"], val_key[it["id"]]["real_id"], val_key[it["id"]]["bytes"] // 1024) for it in s_items])
(val_out / "answer_key.json").write_text(json.dumps(val_key, indent=2), encoding="utf-8")

# 2. Build shards for the remaining 28 R0 candidates not already in pilot032
already = {
    meta["real_id"]
    for meta in json.loads((root / ".papers/pilot032/answer_key.json").read_text(encoding="utf-8")).values()
    if meta["base_id"] is None
}
rem_out = root / ".papers/eval_corpus"
rem_out.mkdir(parents=True, exist_ok=True)
rem_items = []
rem_key = {}
for row in csv.DictReader((root / "candidates.csv").read_text(encoding="utf-8").splitlines()):
    pid = row["paper"]
    if pid in already:
        continue
    text = (root / f".papers/raw/{pid}.md").read_bytes().decode("utf-8-sig")
    oid = hashlib.sha256((pid + "\0" + text).encode("utf-8")).hexdigest()[:12]
    rem_items.append({"id": oid, "paper": text})
    rem_key[oid] = {
        "real_id": pid,
        "mailing": row["mailing"],
        "area": row["area"],
        "feature": row["feature"],
        "bytes": len(text.encode("utf-8")),
    }

rem_items.sort(key=lambda r: rem_key[r["id"]]["bytes"], reverse=True)
rshards = [[], [], [], []]
for idx, it in enumerate(rem_items):
    rshards[idx % 4].append(it)
for idx, s_items in enumerate(rshards, 1):
    s_items.sort(key=lambda r: r["id"])
    (rem_out / f"shard_{idx}.json").write_text(json.dumps({"items": s_items}), encoding="utf-8")
    print(f"corpus shard_{idx}:", [(it["id"], rem_key[it["id"]]["real_id"], rem_key[it["id"]]["bytes"] // 1024) for it in s_items])
(rem_out / "answer_key.json").write_text(json.dumps(rem_key, indent=2), encoding="utf-8")
