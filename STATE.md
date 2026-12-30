# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). `origin/master` is pushed through `3d06809`. Read [FINDINGS.md](FINDINGS.md) for Experiments 008-028 (732 completed V2 single-pass doc runs across 42 WG21 docs, 7.8 KB to 431 KB, 3 model families) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Current shipped baseline ([paperweight.md](paperweight.md))

- **Architecture:** Pure `direct` mode (zero `rag`/`std` pack dependencies), PDF ligature cleanup, full-paper triage + 10 parallel `GradeDirect` workers, quote-first `adhoc` stop tools, Exp 018 tightened `future_evolution` and `early_design` wording.
- **Dual-clerk mode (opt-in):** `dual_clerk: true` (default `false` so single-model runs never touch offline `roles.fast`) with `roles.fast` bound to a second model family (e.g. `gemini/gemini-helium`, auto-selecting `effort = "low"`). Never votes: emits `[x]`, `[ ]`, or `[~]` (contested, naming both clerks and quoting the cited passage).
- **Recommended default model:** **`openai-responses/gpt-6.3-astra`** (42/42 triage, 373/380 = 98.2% rep, 32/38 exact, 172/233 = 73.8% quote stab, 5/1,266 = 0.4% retries, ~46-64 reasoning tokens/doc). `runpod/deepseek-v4-flash` is retired.

## Latest result (Exp 028 - tightened `alternatives`)

- Staged in [experiments/028-alternatives.md](experiments/028-alternatives.md) (not yet in `paperweight.md`). Cross-model agreement on the 6 test papers (`P3833R0`, `P3933R0`, `P4449R0`, `P2921R0`, `P2287R6`, `P2930R0`) jumped **2/6 -> 6/6 (100.0%)** with **36/36 (100.0%)** run unanimity.

## Open items (PI choice)

1. Sign off on folding Exp 028's `alternatives` wording into [paperweight.md](paperweight.md) and [RUBRIC.md](RUBRIC.md) (plus optional fresh out-of-sample check).
2. Decide whether to push the latest commits (`dual_clerk` + Exp 028) to `origin`.
