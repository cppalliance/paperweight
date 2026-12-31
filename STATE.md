# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). `origin/master` is pushed through `c0d657e`. Read [FINDINGS.md](FINDINGS.md) for Experiments 008-038 (1,098 completed V2 single-pass doc/claim runs across 52 WG21 docs, 5.5 KB to 431 KB, 4 model families), the `<del>`/`<ins>` audit (Entry 040), and Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Current shipped baseline ([paperweight.md](paperweight.md), [RUBRIC.md](RUBRIC.md))

- **Core:** Pure `direct` mode (zero `rag`/`std` packs), Markdown-prose `## Criteria` loaded verbatim via `prompt.section()`, PDF ligature cleanup (`clean_paper()` leaves `<del>`/`<ins>` untouched), full-paper triage + 10 parallel `GradeDirect` workers, quote-first `adhoc` stop tools.
- **Opt-in flags (both default `false`):**
  - `dual_clerk: true`: binds `roles.fast` to a second family at provider default (optional `secondary_effort` override, e.g. `"low"` for Helium); never votes, emits `[~]` contested flags.
  - `verify_claims: true`: parallel `VerifyDirect` full-paper pass annotating cited claims with `Context note (`verdict`): "<verbatim quote>"` (zero generated prose, never deletes claims).

## 52-doc champion pairing (Exp 038 - 47 unanimously scored, 156 runs/model)

- **`openai-responses/gpt-6.3-astra` (default):** 51/52 triage, **462/470 (98.3%)** rep, **40/47 (85.1%)** exact vec/score, 201/272 (73.9%) quote stab, 5/1,563 (0.3%) retries, `joaquin-10` `r = 0.675` / **`rho = 0.787`**.
- **`anthropic/claude-opus-5-6` (`medium` default):** **52/52 (100%)** triage, 455/470 (96.8%) rep, 33/47 (70.2%) exact vec/score, **202/270 (74.8%)** quote stab, **4/1,563 (0.3%)** retries, `joaquin-10` **`r = 0.730`** / `rho = 0.767`.
- **Cross-model agreement:** Astra vs Opus `med` **443/470 (94.3%)**.

## Latest milestones (Entries 040-041)

- **Entry 040 ([audit_diff_tags.py](audit_diff_tags.py)):** 0/5,839 benchmark quotes pulled real deleted diffs; all 27/5,839 with literal `<del>` came from `tomd` PDF artifacts. Leave `clean_paper()` unchanged.
- **Entry 041 ([2026-12-30-human-calibration/](2026-12-30-human-calibration/README.md)):** Blind 16-paper human V2 calibration packet (5.5 KB to 77.5 KB, shuffled, byte-matched rubric, offline `score_calibration.py`, third-person `INSTRUCTIONS.md`, gitignored `papers/` snapshots on disk matching `manifest-hashes.json`). Ready to hand off.

## Next refinement options

1. Hand off `2026-12-30-human-calibration/` and wait for completed blind CSVs before scoring model-vs-human V2 accuracy.
2. Run a broader `VerifyDirect` sweep across `holdout-v4` + `joaquin-10` `[x]` claims to measure false-alarm vs true-catch rate.
3. Add typed JSON output alongside Markdown in `paperweight.md`.
4. Push `master` (`32dc53a` and Entry 041) to `origin`.
