# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008, 011, and 013 (`192` V2 single-pass runs across `30` WG21 papers from `7.8 KB` to `431 KB`) plus Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Summary of evidence

- **Drop `rag` alone:** Lost at every size (`0-65 KB`, `70-99 KB`, `176-305 KB`), collapsing to `87.5%` repeatability and `0/4` exact scores on extreme papers.
- **Even `431 KB` (`P3045R9`) runs cleanly in `direct` mode** inside `deepseek-v4-flash`'s 393,216-token window under 120 seconds.
- **`direct` vs `hybrid_dossier` pooled across `14` papers (`19-431 KB`, Exps 011 + 013):**
  - `direct`: **`134/140` (`95.7%`)** repeatability, **`10/14`** exact 10-bit identity, `10/14` exact score, `29/94` quote stability, `19/462` (`4.1%`) stop-tool retries, human-mean **`r = 0.692` / `rho = 0.768`**.
  - `hybrid_dossier`: `132/140` (`94.3%`) repeatability, `9/14` exact 10-bit identity, `10/14` exact score, **`33/96`** quote stability, **`16/462` (`3.5%`)** stop-tool retries, human-mean `r = 0.668` / `rho = 0.689`; surfaced real buried passages in `P3045R0` and `P0260R20` missed `3/3` by `direct`, while dropping `future_evolution` once each on `P3045R0` and `P3100R8`.
- **Single largest remaining noise source:** `future_evolution` (`8/10` `direct`, `7/10` `hybrid_dossier`). Five checks hit `10/10` in both arms on Joaquín's 10 papers (`problem`, `quantitative_reach`, `alternatives`, `scope_restraint`, `benchmarks`).

## Next gate (PI choice - `paperweight.md` untouched)

1. Ship [paperweight.md](paperweight.md) as pure `direct` (slight edge on repeatability, exact 10-bit vectors, and human-mean correlation).
2. Ship [paperweight.md](paperweight.md) as `hybrid_dossier` (slight edge on quote stability, retries, and buried-passage recall).
3. First refine `future_evolution` wording on a fresh pilot before freezing `paperweight.md`.
