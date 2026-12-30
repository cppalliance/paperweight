# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008-033 (852 completed V2 single-pass doc/claim runs across 52 WG21 docs, 5.5 KB to 431 KB, 3 model families) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Current shipped baseline ([paperweight.md](paperweight.md), [RUBRIC.md](RUBRIC.md))

- **Core:** Pure `direct` mode (zero `rag`/`std` packs), PDF ligature cleanup, full-paper triage + 10 parallel `GradeDirect` workers, quote-first `adhoc` stop tools, Exp 018 + Exp 028 tightened wording.
- **Opt-in `dual_clerk: true`** (default `false`): bind `roles.fast` to a second family (e.g. `gemini/gemini-helium`, auto-selecting `effort = "low"`); never votes, emits `[~]` contested flags.
- **Opt-in `verify_claims: true`** (default `false`): parallel `VerifyDirect` full-paper pass annotating cited claims with `Context note (`verdict`): "<verbatim quote>"` when `qualified`, `contradicted`, or `misapplied` (zero generated prose, never deletes claims; ~2.7s/claim on Astra).
- **Default model:** **`openai-responses/gpt-6.3-astra`** (~46-103 reasoning tokens/doc). `gemini/gemini-helium` (`low`) stays for `dual_clerk`. `runpod/deepseek-v4-flash` is retired.

## Next optional step

- Port [paperweight.md](paperweight.md) into `wg21-website` / `vendor/paperflow/crates/paperweight` when ready for production rollout.
