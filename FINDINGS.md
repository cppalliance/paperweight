# Paperweight V2 Findings

- Principal investigator: Vinnie Falco
- Updated: 2026-12-30
- Active rubric: [RUBRIC.md](RUBRIC.md) (locked, Entries 001-004)
- Prior run: [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) (tagged `v1` at `23fad97`)
- Legacy human benchmark: [2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)

## Headline so far

On a fresh, stratified 16-document holdout spanning 7.8 KB to 99.2 KB, **direct full-paper context beat hybrid `rag` + `std/read` investigation on every measured metric in both size buckets (`<= 65 KB` and `> 65 KB`).** V2 `direct` also raised exact whole-paper scorecard identity from 3/9 (33.3%) on the V1 holdout to 8/14 (57.1%), while running six large 70-99 KB papers that V1's holdout lacked.

Four checks - `problem`, `quantitative_reach`, `alternatives`, and `benchmarks` - achieved **14/14 (100%) three-run repeatability and 42/42 (100%) agreement against independent blind reference labels** in both `direct` and `rag` modes.

## Experiment 008 - Direct vs RAG single-variable ablation (0 to 99.2 KB)

Pre-registered in [LOG.md](LOG.md) Entry 008 (`834415e`); raw results archived in `experiments/results/v2_direct/` and `experiments/results/v2_rag/` (`0883c6b`).

- **Design:** Holding [experiments/v2-ablation.md](experiments/v2-ablation.md) wording, rules, model (`runpod/deepseek-v4-flash`), and provider-default `temperature` identical, we ran three independent single-pass trials of `direct` (48 doc runs) and three of `rag` (48 doc runs) across all 16 blinded documents in [holdout-v2.csv](holdout-v2.csv) (zero post-hoc prompt edits).
- **Reference labels:** [holdout-v2-reference-labels.json](holdout-v2-reference-labels.json) (drafted blindly by a separate model family before any DeepSeek V2 run and approved by the PI after summary/borderline review).

| Metric | `direct` always | `rag` always |
| --- | --- | --- |
| Triage vs original CSV guesses | **40/48 (83.3%)** | 38/48 (79.2%) |
| Triage vs locked reference | **46/48 (95.8%)** | 44/48 (91.7%) |
| Triage 3-run unanimity | **15/16 (93.8%)** | **15/16 (93.8%)** |
| Per-check 3-run unanimity | **133/140 (95.0%)** | 130/140 (92.9%) |
| Exact 10-bit / score identity | **8/14 (57.1%)** | 6/14 (42.9%) |
| Exact quote stability (3/3 pos) | **29/85 (34.1%)** | 25/83 (30.1%) |
| Agreement vs reference (FP / FN) | **389/420 (92.6%)** (18 / 13) | 380/420 (90.5%) (22 / 18) |
| Small `<= 65 KB` (8 docs): rep / ref | **75/80 (93.8%) / 221/240 (92.1%)** | 74/80 (92.5%) / 218/240 (90.8%) |
| Large `> 65 KB` (6 docs): rep / ref | **58/60 (96.7%) / 168/180 (93.3%)** | 56/60 (93.3%) / 162/180 (90.0%) |
| Spearman rank (`library`) | **0.89 - 0.97** | 0.73 - 0.95 |
| Spearman rank (`toolchain`) | **0.89 - 0.97** | 0.87 - 1.00 |

### Per-check breakdown (Experiment 008)

| Check | `direct` rep | `direct` ref | `rag` rep | `rag` ref |
| --- | --- | --- | --- | --- |
| `problem` | **14/14** | **42/42** | **14/14** | **42/42** |
| `quantitative_reach` | **14/14** | **42/42** | **14/14** | **42/42** |
| `alternatives` | **14/14** | **42/42** | **14/14** | **42/42** |
| `scope_restraint` | 13/14 | 37/42 | 12/14 | 36/42 |
| `adoption_cost` | 13/14 | 41/42 | 13/14 | 40/42 |
| `future_evolution` | 13/14 | 34/42 | 13/14 | 34/42 |
| `benchmarks` | **14/14** | **42/42** | **14/14** | **42/42** |
| `why_standard` | 12/14 | 33/42 | 13/14 | 34/42 |
| `checkable_artifact` | **13/14** | **38/42** | 13/14 | 31/42 |
| `field_experience` | **13/14** | **38/42** | 10/14 | 37/42 |

### What broke under `rag` (and what stayed noisy in `direct`)

- **Retrieval regressions:** Replacing full context with RAG hits plus a 3-call read budget dropped `checkable_artifact` reference agreement from 38/42 to 31/42 and dropped `field_experience` repeatability from 13/14 to 10/14.
- **Metadata triage surprises caught blind:** Both `direct` and `rag` flagged P1935R0 (87 KB, *"starts the discussion"*) and P3715R0 (92 KB, *"full proposal ... not yet provided"*) as `early_design` on 3/3 runs, matching the blind reference labels. Original CSV guesses stay unchanged in [holdout-v2.csv](holdout-v2.csv) (40/48 CSV vs 46/48 reference on `direct`).
- **Real PDF conversion quirk:** P1031R0 contains raw PDF TeX ligature/dash control bytes (`\x15`, `\x1b`..`\x1f`). Deterministic cleanup in `clean_paper()` repairs them before both reading and substring validation.
- **Scope limit:** The largest paper in Experiment 008 was 99.2 KB (P0707R0). These numbers do not yet tell us what happens on 175-305 KB proposals.

## Context from legacy human ground truth

[2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md) (provided by Joaquín López Muñoz, 2026-12-30) records three human reviewers grading ten papers on the old 7-criterion 0/1/2 scale. Reviewers disagreed on 9/10 papers for `insufficiency` (r = 0.48), 8/10 for `audience` (r = 0.50), 7/10 for `coordination`, and 6/10 for `vehicle`, spanning 2.90 total points per paper on average (one reviewer vs the other two: MAE 1.70, r = 0.84). That directly supports V2's shift away from 0/1/2 whole-paper quality grading toward binary quote-verified disclosures.

## Active next experiment

Experiment 011 (next entry in [LOG.md](LOG.md)) tests **extreme-length papers (175 KB to 305 KB)**: P2300R0 (175.9 KB), P2392R0 (180.0 KB), P0709R0 (185.7 KB), and P3045R0 (304.8 KB), comparing three single-pass modes with identical rules:

1. `direct` (full paper alone)
2. `rag` (RAG + `std/read` investigator, no full paper)
3. `hybrid_dossier` (full paper **plus** a pre-computed, zero-model-call `rag.query` lead dossier prepended as non-exhaustive pointers)

## Reproducing Experiment 008

1. Restore `.papers/holdout-v2/` matching SHA-256 hashes in [holdout-v2-hashes.json](holdout-v2-hashes.json).
2. Run `python -X utf8 build_v2_eval.py` to verify criteria parity and rebuild blinded shards.
3. Run `python -X utf8 analyze_v2.py experiments/results/v2_direct experiments/results/v2_rag` to recount the archived JSON outputs.
