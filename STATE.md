# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008, 011, 013, 016, 018, 020, 022, and 023 (564 completed V2 single-pass doc runs across 30 WG21 papers, 7.8 KB to 431 KB, 3 model families) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Summary of evidence

- **Overthinking curve (Exps 020 + 023, Joaquín 10, Exp 018 wording):** Because checks are already decomposed into binary quote lookups, heavy reasoning hurts speed, cost, quote stability, and recall:
  - **`openai-responses/gpt-6.3-astra` (default):** 64 reasoning tokens/doc (1,911 total), 22.9K completion, 36.6s med, **99/100** rep, **9/10** exact, **50/67 (74.6%)** quote stab, **1/330 (0.3%)** retries, 202/300 (67.3%) pos, **`r = 0.675 / rho = 0.787`**.
  - **`gemini/gemini-helium` `low`:** 5,949 reasoning/doc (178.5K), 97/100 rep, 7/10 exact, 37/64 (57.8%) quote stab, 4/330 (1.2%) retries, 197/300 (65.7%) pos, `rho = 0.730`, 95/100 agree vs Astra.
  - **`runpod/deepseek-v4-flash`:** 28,402 reasoning/doc (852.0K), 93/100 rep, 6/10 exact, 21/65 (32.3%) quote stab, 19/330 (5.8%) retries, 205/300 (68.3%) pos, `rho = 0.705`, 97/100 agree vs Astra.
  - **`gemini/gemini-helium` `high`:** 32,252 reasoning/doc (967.5K), 99/100 rep, 9/10 exact, 27/61 (44.3%) quote stab, 1/330 (0.3%) retries, 184/300 (61.3%) pos, `rho = 0.546`.
  - **`gemini/gemini-helium` `xhigh`:** 107,789 reasoning/doc (3.23M), 97/100 rep, 8/10 exact, 1/30 `empty_reply`, 178/300 (59.3%) pos, 157.1s med.
- **Full parity sweep (Exp 022, 192 doc runs/model across 008/011/013):** Helium `low` beat DeepSeek across pooled all-mode totals: 63/64 vs 59/64 triage, **577/600 (96.2%)** vs 564/600 (94.0%) rep, **39/60** vs 33/60 exact vec, **217/383 (56.7%)** vs 125/385 (32.5%) quote stab, **21/1,992 (1.1%)** vs 80/1,992 (4.0%) retries. Pooled `direct` (28 scored papers, 7.8-431 KB): Helium `low` 270/280 (96.4%) vs DeepSeek 267/280 (95.4%), 260/280 (92.9%) cross-agree.
- **Conclusion (Steps 3 & 4):** Drop DeepSeek V4 Flash. Both Helium `low` and Astra dominate it. Keep [paperweight.md](paperweight.md) untouched until Astra is confirmed on Exp 008 + Exp 011 (or decide Astra alone vs Astra + Helium `low` `contested` flag).

## Next gate (PI choice)

1. Run **`openai-responses/gpt-6.3-astra`** on Exp 008 `direct` (48 doc runs) + Exp 011 `direct` (12 doc runs) to confirm it beats Helium `low` across all 30 papers (7.8-431 KB).
2. Optional fresh untouched holdout (zero overlap with seen papers) on Astra + Helium `low` (and decide single-model Astra vs Astra + Helium `low` `contested` flag).
3. Sync [paperweight.md](paperweight.md) to pure `direct` with Exp 018 wording and chosen model(s), and update `AGENTS.md` standing dual-model rule if retiring DeepSeek.
