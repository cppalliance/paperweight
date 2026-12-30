# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008-036 (912 completed V2 single-pass doc/claim runs across 52 WG21 docs, 5.5 KB to 431 KB, 4 model families) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Current shipped baseline ([paperweight.md](paperweight.md), [RUBRIC.md](RUBRIC.md))

- **Core:** Pure `direct` mode (zero `rag`/`std` packs), Markdown-prose `## Criteria` loaded verbatim via `prompt.section()` (`3e86504`, zero rule prose inside Lua), PDF ligature cleanup, full-paper triage + 10 parallel `GradeDirect` workers, quote-first `adhoc` stop tools.
- **Opt-in flags (both default `false`):**
  - `dual_clerk: true`: binds `roles.fast` to a second family (auto-selecting `effort = "low"` when available); never votes, emits `[~]` contested flags.
  - `verify_claims: true`: parallel `VerifyDirect` full-paper pass annotating cited claims with `Context note (`verdict`): "<verbatim quote>"` (zero generated prose, never deletes claims).
- **Best pairing from 4-model panel (Exp 036, cost unconstrained):** **`openai-responses/gpt-6.3-astra`** (default; 89/90 = 98.9% rep, 8/9 exact) + **`anthropic/claude-opus-5-6` (`low`)** (10/10 triage including `P2645R0` `not_proposal`, 86/90 = 95.6% rep, 0/297 retries, 82/90 = 91.1% vs Astra, 85/90 = 94.4% vs Helium `low`, rejected `<del>` markup). GPT-5.5 `low` is dominated (40.9% quote stab, 8/297 retries).

## Next refinement options

1. Test **Opus 5.6 `medium` vs `low`** (since cost doesn't matter and we haven't checked Opus's overthinking curve yet, plus test Opus on `008`/`011`/`joaquin-10` for full parity).
2. Add **HTML `<del>`/`<ins>` diff handling** in `clean_paper()` (or `## Criteria` note) and test on diff-heavy WG21 papers.
3. Add **typed JSON output** alongside Markdown (still inside this repo, before any `wg21-website` integration).
