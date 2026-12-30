# Paperweight V2: current thinking

V1 is archived untouched in [2026-12-30-v1/](2026-12-30-v1/README.md) (git tag `v1` at `23fad97`, pushed to `origin`). Read [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) for V1 evidence and limits.

## Status (Entry 006)

`AGENTS.md`, `PRINCIPLES.md`, `RUBRIC.md`, and [holdout-v2.csv](holdout-v2.csv) are **LOCKED**. All 16 holdout Markdown files are downloaded locally (hashes in [holdout-v2-hashes.json](holdout-v2-hashes.json)). Zero DeepSeek V2 model calls have run.

- **Provisional blind reference labels:** Saved in [holdout-v2-reference-labels.json](holdout-v2-reference-labels.json) (separate model family from DeepSeek; 103 of 103 verbatim quotes verified with 0 failures).
- **Triage surprises vs metadata guesses:** `P1935R0` and `P3715R0` both explicitly disclaim being full proposals (`early_design`). That leaves 6 `library`, 4 `toolchain`, 4 `early_design`, and 2 `not_proposal` (with 4 papers `> 65 KB` across `library` and `toolchain`, plus 2 large `early_design`).
- **Flagged for PI spot-check:** 3 borderline triage labels and 47 borderline checks (notably `P1031R0` `\u001c` ligatures and unlinked `afio::`, `P1402R0` table `adoption_cost` / invariant `scope_restraint`, `P3715R0` uncited `100x` penalty / `100` GCC bug duplicates, and `P1935R0` / `P3153R0` / `P0773R0` `why_standard`).

## Next gate (no DeepSeek V2 runs yet)

1. PI spot-checks the triage surprises and highest-impact borderline flags in [holdout-v2-reference-labels.json](holdout-v2-reference-labels.json) and locks the reference labels.
2. Build V2 `paperweight.md` implementing the locked V2 `RUBRIC.md`, then run one-variable-at-a-time ablations (direct full context vs `rag` + `std/read` on the same mixed-size set) before final holdout scoring.
