"""Reconstruct pilot passages without exposing labels to the reader."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / ".papers/pilot"
out.mkdir(parents=True, exist_ok=True)
seen = set()
for name in ("fixtures.json", "evolution-fixtures.json"):
    spec = json.loads((root / name).read_text(encoding="utf-8"))
    source = spec["source"]
    data = (root / source["path"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != source["sha256"]:
        raise ValueError(source["path"])
    line = data.decode("utf-8-sig").splitlines()[source["line"] - 1]
    for case in spec["cases"]:
        text = case.get("prefix", "") + line + case.get("suffix", "")
        for old, new in case.get("edits", []):
            if text.count(old) != 1:
                raise ValueError(case["id"])
            text = text.replace(old, new, 1)
        key = hashlib.sha256(text.encode()).hexdigest()[:12]
        if key in seen:
            raise ValueError(f"Duplicate passage: {key}")
        seen.add(key)
        (out / f"{key}.md").write_text(spec["question"] + "\n\n" + text, encoding="utf-8")
        print(key, name, case["id"], json.dumps(case["expected"]))
