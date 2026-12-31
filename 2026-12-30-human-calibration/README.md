# 2026-12-30 Blind Human Calibration Packet

Start with [INSTRUCTIONS.md](INSTRUCTIONS.md). This folder contains zero automated scores, model quotes, or prior verdicts so human reviewers can grade strictly blind.

- [INSTRUCTIONS.md](INSTRUCTIONS.md) - Study protocol, blinding rules, workflow, and scope limits.
- [RUBRIC-BLIND.md](RUBRIC-BLIND.md) - Frozen reviewer copy of the triage definitions and 10 binary rules (copied verbatim from `paperweight.md`).
- [manifest.csv](manifest.csv) - Shuffled 16-paper list with mailings, titles, `wg21.link` URLs, byte sizes, and SHA-256 hashes.
- [manifest-hashes.json](manifest-hashes.json) - Machine-readable hashes and snapshot paths.
- [triage-template.csv](triage-template.csv) - Blank 16-row triage sheet (copy per reviewer).
- [checks-template.csv](checks-template.csv) - Blank 160-row binary disclosure sheet (copy per reviewer).
- [rubric-feedback.md](rubric-feedback.md) - Optional post-grading feedback form and publication-consent record.
- [score_calibration.py](score_calibration.py) - Offline validator and inter-reviewer agreement script (zero external dependencies).
- `papers/` - Frozen Markdown snapshots of all 16 WG21 documents on disk (gitignored via root `.gitignore`; verify against `manifest-hashes.json` or `wg21.link`).
