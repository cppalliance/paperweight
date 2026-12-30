# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008-026 (696 completed V2 single-pass doc runs across 42 WG21 docs, 7.8 KB to 431 KB, 3 model families) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Current shipped baseline ([paperweight.md](paperweight.md))

- **Architecture:** Pure `direct` mode (zero `rag`/`std` pack dependencies), PDF ligature cleanup, full-paper triage + 10 parallel binary `GradeDirect` workers, quote-first `adhoc` stop tools, Exp 018 tightened `future_evolution` and `early_design` wording.
- **Recommended default model:** **`openai-responses/gpt-6.3-astra`** (provider default; ~46-64 reasoning tokens/doc). `runpod/deepseek-v4-flash` is retired. `gemini/gemini-helium` (`effort = "low"`) stays as the cross-family comparison model.

## Pooled results (42 docs / 38 scored papers, Exps 025 + 026)

- **Astra:** **42/42** triage, **373/380 (98.2%)** rep, **32/38 (84.2%)** exact 10-bit/score, **172/233 (73.8%)** quote stab, **5/1,266 (0.4%)** retries. On unconfounded Exp 008 ref labels: **397/420 (94.5%)**, **48/48** triage, **1.0/1.0 Spearman** on both tracks. On fresh `holdout-v3`: 95/100 rep, 83.7% quote stab, 0/336 retries, 10/10 `future_evolution` agreement with Helium `low`, 93/100 overall cross-agree.
- **Helium `low`:** 41/42 triage, 367/380 (96.6%) rep, 27/38 (71.1%) exact, 124/220 (56.4%) quote stab, 14/1,266 (1.1%) retries (~102x Astra's reasoning tokens on `holdout-v3`).

## Open items (PI choice)

1. Decide whether to ship **single-model Astra** or **Astra + Helium `low`** (`contested` flag on the ~5-7% disagreements, e.g., `alternatives` drove 4/7 diffs on `holdout-v3`).
2. Decide whether to push `master` to `origin` and tighten `alternatives` wording (prior revisions/referenced papers vs competing designs).
