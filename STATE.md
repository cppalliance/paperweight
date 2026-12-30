# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008, 011, 013, 016, and 018 (282 V2 single-pass runs across 30 WG21 papers, 7.8 KB to 431 KB) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Summary of evidence

- **Drop `rag` alone:** Lost at every size (0-65 KB, 70-99 KB, 176-305 KB), collapsing to 35/40 (87.5%) and 0/4 exact scores on extreme papers.
- **`direct` runs cleanly up to 431 KB** (`P3045R9`) under 120 seconds per job on both `runpod/deepseek-v4-flash` and `gemini/gemini-helium` (Exp 018 medians: Helium 63.2s, DeepSeek 77.0s).
- **`direct` vs `hybrid_dossier` (pooled Exps 011 + 013, 14 papers, 19-431 KB):** `direct` 134/140 (95.7%) rep, 10/14 exact 10-bit, 19/462 (4.1%) retries, human `rho = 0.768`; `hybrid_dossier` 132/140 (94.3%) rep, 9/14 exact 10-bit, 16/462 (3.5%) retries, human `rho = 0.689`.
- **DeepSeek vs Gemini Helium (Exp 016 baseline, `direct`, Joaquín 10):** 95/100 (95.0%) cross-model majority-vote agreement (6/6 identical vectors on 4/10 papers). Helium had 0/330 retries (vs 12/330), 10/10 triage unanimity (vs 9/10), 97/100 repeatability (vs 95/100), and 29/60 quote stability (vs 21/63); both kept 7/10 exact scores.
- **Tightened wording test (Exp 018, dual-model, Joaquín 10):** Same wording edit pushed the two models in opposite directions. Helium jumped to **99/100 (99.0%)** repeatability, **9/10** exact 10-bit/scores, **10/10** triage unanimity, **1/330 (0.3%)** retries, and 5/5 targeted `future_evolution` labels (including `P3045R9` 3/3 on `'L'`). DeepSeek fell from 95/100 to **93/100 (93.0%)** repeatability, 7/10 to **6/10** exact 10-bit/scores, and 12/330 (3.6%) to **19/330 (5.8%)** retries (while hitting 10/10 triage unanimity on `P3045R9` `early_design`). Cross-model agreement fell to **93/100 (93.0%)** (2/10 6/6 exact papers).
- **Standing rule:** Keep running every experiment separately on both `runpod/deepseek-v4-flash` and `gemini/gemini-helium` until the PI says otherwise.
- **Biggest remaining split:** Model recall-vs-precision threshold on borderline disclosures (Helium is stricter and cleaner; DeepSeek caught defensible passages on `P2826R4` `scope_restraint`, `P3100R8` `checkable_artifact`, `P2287R6` `alternatives`, `P3091R6` `P1255`, and `P2719R7` `std::type_identity`). Note the Exp 018 wording used `std::optional` and `Proposed Wording` cues from Exp 016, so generalization still needs a fresh untouched holdout.

## Next gate (PI choice - `paperweight.md` untouched)

1. Test the **Helium+RAG quote-verifier** hypothesis (DeepSeek generates candidates; Helium+RAG verifies only `true` quotes to test pairing DS recall with Helium precision without V1 Entry 028's one-sided FP shift).
2. Re-test the Exp 018 wording (plus clarifying whether prior revisions of the same paper count for `alternatives`) on a **fresh untouched holdout**, dual-model.
3. Sync [paperweight.md](paperweight.md) once the model/verifier architecture and wording are chosen.
