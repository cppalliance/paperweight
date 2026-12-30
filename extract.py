"""Rebuild verbatim evidence candidates from reviewed inclusive line ranges."""
import csv
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / ".papers/extracts"
out.mkdir(parents=True, exist_ok=True)
for row in (row for name in ("candidates.csv", "controls.csv")
            for row in csv.DictReader((root / name).read_text().splitlines())):
    paper = row["paper"]
    data = (root / f".papers/raw/{paper}.md").read_bytes()
    selection = (root / f"ranges/{paper}.txt").read_text().split()
    if hashlib.sha256(data).hexdigest() != selection[0]:
        raise ValueError(f"{paper}: source changed")
    lines = data.decode("utf-8-sig").splitlines()
    blocks = [f"# {paper} | Candidate evidence"]
    end = kept = 0
    for span in selection[1:]:
        start, last = map(int, span.split("-"))
        if not end < start <= last <= len(lines):
            raise ValueError(f"{paper}: invalid range {span}")
        blocks.extend([f"### Source lines {span}", "\n".join(lines[start-1:last])])
        kept += last - start + 1
        end = last
    (out / f"{paper}.md").write_text("\n\n".join(blocks) + "\n", encoding="utf-8")
    print(paper, kept, len(lines))
