# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008, 011, 013, 016, 018, and 020 (342 completed V2 single-pass runs across 30 WG21 papers, 7.8 KB to 431 KB) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Summary of evidence

- **Drop `rag` alone:** Lost at every size (0-65 KB, 70-99 KB, 176-305 KB), collapsing to 35/40 (87.5%) and 0/4 exact scores on extreme papers.
- **`direct` runs cleanly up to 431 KB** (`P3045R9`) on both `runpod/deepseek-v4-flash` and `gemini/gemini-helium`.
- **Helium effort ablation (Exp 020, Joaquín 10, Exp 018 wording):** Reasoning effort caused a monotonic overthinking curve, not model family:
  - `low`: 178.5 K reasoning tokens (5,949/doc), 197/300 (65.7%) pos, **97/100** rep, **37/64 (57.8%)** quote stability, 4/330 (1.2%) retries, `rho = 0.730`, **98/100** agreement with DeepSeek Exp 018.
  - `high` (Exp 018): 967.5 K reasoning tokens (32,252/doc), 184/300 (61.3%) pos, **99/100** rep, **9/10** exact, 1/330 (0.3%) retries, `rho = 0.546`, 93/100 agreement with DeepSeek Exp 018.
  - `xhigh`: 3.23 M reasoning tokens (107,789/doc), 178/300 (59.3%) pos, 97/100 rep, 0/330 retries, 1/30 `empty_reply` failure, `rho = 0.577`, 89/100 agreement with DeepSeek Exp 018.
  - DeepSeek Exp 018 burned 852.0 K reasoning tokens (28,402/doc) with 93/100 rep, 6/10 exact, 19/330 (5.8%) retries, 21/65 (32.3%) quote stability, `rho = 0.705`.
- **Standing rule:** Run comparisons on both `runpod/deepseek-v4-flash` and `gemini/gemini-helium` until the PI says otherwise.

## Active PI sequence (4 steps)

1. **Done (Exp 020):** Helium `low` vs `high` vs `xhigh`. Winner for parity sweep: `low`.
2. **Next:** Run Helium `low` on everything previously run on DeepSeek: Exp 008 (`direct` + `rag`, 96 doc runs), Exp 011 (`direct` + `hybrid_dossier` + `rag`, 36 doc runs), and Exp 013 (`direct` + `hybrid_dossier`, 60 doc runs; existing Exp 016 `high` kept alongside).
3. Analyze strengths of DeepSeek vs Helium (`low` and `high`) and propose a division of labor.
4. Or conclude to stick to one model before updating [paperweight.md](paperweight.md).
