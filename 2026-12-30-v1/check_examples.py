"""Hypothesis: all 12 passages in log entries 004 and 005 survived screening.
One missing line fails the check. Run after extract.py.
"""
from pathlib import Path

examples = {
    "P0008R0": [(89, 93)],
    "P0009R0": [(26, 26)],
    "P0029R0": [(113, 113), (131, 131)],
    "P3411R0": [(465, 469), (523, 525)],
    "P1144R0": [(62, 62), (897, 902), (42, 42), (905, 905)],
    "P2662R0": [(149, 149)],
    "P3628R0": [(515, 519)],
}

root = Path(__file__).resolve().parent
failures = 0
for paper, spans in examples.items():
    kept = set()
    for pair in (root / f"ranges/{paper}.txt").read_text().split()[1:]:
        a, b = map(int, pair.split("-"))
        kept.update(range(a, b + 1))
    for a, b in spans:
        missing = sorted(set(range(a, b + 1)) - kept)
        print(paper, a, b, f"missing {missing}" if missing else "pass")
        failures += bool(missing)
raise SystemExit(bool(failures))
