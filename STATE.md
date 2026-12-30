# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008, 011, 013, and 016 (`222` V2 single-pass runs across `30` WG21 papers, `7.8 KB` to `431 KB`) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Summary of evidence

- **Drop `rag` alone:** Lost at every size (`0-65 KB`, `70-99 KB`, `176-305 KB`), collapsing to `35/40` (`87.5%`) and `0/4` exact scores on extreme papers.
- **`direct` runs cleanly up to `431 KB`** (`P3045R9`) under 120 seconds per job on both `runpod/deepseek-v4-flash` and `gemini/gemini-helium`.
- **`direct` vs `hybrid_dossier` (pooled Exps 011 + 013, `14` papers, `19-431 KB`):** `direct` `134/140` (`95.7%`) rep, `10/14` exact 10-bit, `19/462` (`4.1%`) retries, human `rho = 0.768`; `hybrid_dossier` `132/140` (`94.3%`) rep, `9/14` exact 10-bit, `16/462` (`3.5%`) retries, human `rho = 0.689`.
- **DeepSeek vs Gemini Helium (Exp 016, `direct`, Joaquín 10):** **`95/100` (`95.0%`)** cross-model majority-vote agreement (`6/6` identical 10-bit vectors on `4/10` papers). Helium hit **`0/330`** retries (`12/330` DeepSeek), **`10/10`** triage unanimity (`9/10`), **`97/100`** repeatability (`95/100`), and **`29/60`** quote stability (`21/63`), while both kept **`7/10`** exact score identity and DeepSeek correlated higher with legacy human means (`r = 0.692` / `rho = 0.768` vs `0.573` / `0.567`).
- **Biggest remaining friction:** `future_evolution` drove `3/5` cross-model disagreements; both models also flagged `P3045R9` as `early_design`.

## Next gate (PI choice - `paperweight.md` untouched)

1. Ship [paperweight.md](paperweight.md) as pure `direct` (decide model binding: `runpod/deepseek-v4-flash` vs `gemini/gemini-helium`).
2. Tighten `future_evolution` wording (and inspect `P3045R9`'s `early_design` trigger) on a targeted regression check before locking.
