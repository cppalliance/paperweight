# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). Read [FINDINGS.md](FINDINGS.md) for Experiments 008 and 011 plus legacy ground-data context ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## What V2 has proven (132 single-pass runs, 7.8 KB to 304.8 KB)

- **`rag` alone loses at every document size:** `92.5%` vs `93.8%` (`<= 65 KB`), `93.3%` vs `96.7%` (`70-99 KB`), and **`87.5%` (`0/4` exact scores) vs `97.5%` (`3/4` exact scores)** (`176-305 KB`). Do not use RAG-only mode for `runpod/deepseek-v4-flash`.
- **No chunking needed up to 305 KB:** `P3045R0` (`304.8 KB`, ~76k tokens) fits inside `deepseek-v4-flash`'s 393,216-token context window and completed inline under 120 seconds.
- **`direct` vs `hybrid_dossier` (full paper + pre-computed RAG leads) are close on extreme papers:** `direct` hit `39/40` repeatability (`3/4` triage unanimity, `3/4` exact score, `7` retries); `hybrid_dossier` hit `38/40` repeatability (`4/4` triage unanimity, `4/4` exact score, `5` retries) and surfaced a real borderline 90%-of-GitHub-stars passage inside `P3045R0` that `direct` missed 3/3.
- **Four checks hit `14/14` repeatability and `42/42` ref agreement (Exp 008):** `problem`, `quantitative_reach`, `alternatives`, `benchmarks`.

## Next gate (PI choice - `paperweight.md` untouched)

1. Simplify `paperweight.md` to pure `direct` (zero `rag`/`std` pack dependencies, simplest for `wg21-paperflow`).
2. Switch `paperweight.md` to `hybrid_dossier` (keeps `rag` pack as a zero-model-call lead spotter beside full paper).
3. Test `direct` vs `hybrid_dossier` on Joaquín's 10 legacy papers before choosing.
