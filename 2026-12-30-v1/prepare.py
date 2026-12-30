"""Reconstruct pilot passages without exposing labels to the reader."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / ".papers/pilot"
out.mkdir(parents=True, exist_ok=True)
seen = set()
items = []
answer_key = {}

FAMILIES = [
    ("standardization", "fixtures.json"),
    ("evolution", "evolution-fixtures.json"),
    ("minimality", "minimality-fixtures.json"),
]

for family, name in FAMILIES:
    spec = json.loads((root / name).read_text(encoding="utf-8"))
    source = spec["source"]
    data = (root / source["path"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != source["sha256"]:
        raise ValueError(source["path"])
    base_line = data.decode("utf-8-sig").splitlines()[source["line"] - 1]
    for case in spec["cases"]:
        if "synthetic" in case:
            text = case["synthetic"]
        else:
            text = case.get("prefix", "") + base_line + case.get("suffix", "")
            for old, new in case.get("edits", []):
                if text.count(old) != 1:
                    raise ValueError(f"{name}:{case['id']}")
                text = text.replace(old, new, 1)
        key = hashlib.sha256((family + "\0" + text).encode()).hexdigest()[:12]
        if key in seen:
            raise ValueError(f"Duplicate passage: {key}")
        seen.add(key)
        if name in ("fixtures.json", "evolution-fixtures.json"):
            legacy_key = hashlib.sha256(text.encode()).hexdigest()[:12]
            (out / f"{legacy_key}.md").write_text(spec["question"] + "\n\n" + text, encoding="utf-8")
        items.append({"id": key, "family": family, "passage": text})
        answer_key[key] = {"family": family, "file": name, "case": case["id"], "expected": case["expected"]}
        print(key, family, case["id"], json.dumps(case["expected"]))

items.sort(key=lambda row: row["id"])
(out / "isolated_input.json").write_text(json.dumps({"items": items}, indent=2), encoding="utf-8")
(out / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
