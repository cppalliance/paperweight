# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008-031 (792 completed V2 single-pass doc runs across 52 WG21 docs, 5.5 KB to 431 KB, 3 model families) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Current shipped baseline ([paperweight.md](paperweight.md), [RUBRIC.md](RUBRIC.md))

- **Architecture:** Pure `direct` mode (zero `rag`/`std` pack dependencies), PDF ligature cleanup, full-paper triage + 10 parallel `GradeDirect` workers, quote-first `adhoc` stop tools.
- **Locked wording:** Includes Exp 018 tightened `future_evolution`/`early_design` and Exp 028 tightened `alternatives` (both synced in [paperweight.md](paperweight.md) and [RUBRIC.md](RUBRIC.md)).
- **Dual-clerk mode (opt-in):** `dual_clerk: true` (default `false`) with `roles.fast` bound to a second family (e.g. `gemini/gemini-helium`, auto-selecting `effort = "low"`). Never votes: emits `[x]`, `[ ]`, or `[~]` (contested).
- **Recommended default model:** **`openai-responses/gpt-6.3-astra`** (42/42 triage and 373/380 = 98.2% rep in Exps 025-026; 89/90 = 98.9% rep, 8/9 exact, 0/320 retries, and 103 reasoning tokens/doc on fresh `holdout-v4`). `runpod/deepseek-v4-flash` is retired.

## Latest out-of-sample finding (Exp 031, `holdout-v4.csv`, `2024-10`)

- Overall agreement was **79/90 (87.8%)** (`alternatives` **7/9**). Astra beat Helium `low` on repeatability (89/90 vs 85/90), exact scores (8/9 vs 6/9), and reasoning tokens (3.1K vs 146.1K), **but Helium `low` caught 3 real `toolchain` compiler-prototype `field_experience` lessons** (`P2998R0`, `P3367R0`, `P3421R0`) Astra missed 3/3, while Astra caught 3 real `adoption_cost`/`future_evolution` items Helium `low` missed 3/3. That gives `dual_clerk: true` a concrete real-world justification on short R0s.

## Next step

- Keep [paperweight.md](paperweight.md) frozen (no further rubric tuning from Exp 031 yet) and decide whether to port it into `wg21-website`'s pinned `vendor/paperflow/crates/paperweight` worker (with `dual_clerk: true` for R0s or single-model Astra).
