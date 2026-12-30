# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008-033 (852 completed V2 single-pass doc/claim runs across 52 WG21 docs, 5.5 KB to 431 KB, 3 model families) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Current shipped baseline ([paperweight.md](paperweight.md), [RUBRIC.md](RUBRIC.md))

- Pure `direct` mode (zero `rag`/`std` packs), PDF ligature cleanup, 10 parallel `GradeDirect` workers, quote-first `adhoc` stop tools, Exp 018 + Exp 028 tightened wording, opt-in `dual_clerk: true` (default `false`).
- Default model: **`openai-responses/gpt-6.3-astra`** (~46-103 reasoning tokens/doc). `gemini/gemini-helium` (`low`) stays for `dual_clerk` / cross-family checks. `runpod/deepseek-v4-flash` is retired.

## Latest finding (Exp 033 - post-report verification: `rag_verify` vs `direct_verify`)

- Post-report verification **does catch real context/rule issues** (`P2826R4` `if consteval` qualifier, `P3091R6` rejected R0 trap, `P3045R9` GitHub stars, `P3433R0` `<del>` diff, `P3367R0` bare goal, `P3421R0` motivation-as-cost; 0/60 outright contradictions).
- **`direct_verify` beat `rag_verify` on accuracy and speed:** 2.7s med / 4.7s max on Astra (vs 26.9s / 101.1s for `rag_verify`) and caught `P3100R8` `P3850` missing public URL (which `rag_verify` missed on both models). `rag_verify`'s sole win was 11.9x fewer prompt tokens (45.9K vs 546.5K).
- Keep verifiers as **annotations** (showing the verbatim caveat quote), never silent deletions, since Astra flagged Helium's `c13`/`c14` Clang effort notes as `misapplied`.

## Next options (PI choice)

1. Add an optional **post-report `direct_verify` annotation pass** to [paperweight.md](paperweight.md) (adds ~3s/claim on Astra, zero `rag` pack needed).
2. Keep [paperweight.md](paperweight.md) as-is and port it into `wg21-website` / `vendor/paperflow/crates/paperweight`.
