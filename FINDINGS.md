# Paperweight V2 Findings

- Principal investigator: Vinnie Falco
- Updated: 2026-12-30
- Active rubric: [RUBRIC.md](RUBRIC.md) (locked, Entries 001-004)
- Prior run: [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) (tagged `v1` at `23fad97`)
- Legacy human benchmark: [2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)

## Headline so far

Across **20 WG21 papers spanning 7.8 KB to 304.8 KB** (Experiments 008 and 011, 132 single-pass runs total), **direct full-paper context beat RAG-only investigation at every single size bucket** - overturning V1's untested assumption that papers above 65 KB need chunked retrieval:

- `0 - 65 KB` (Exp 008, 8 docs): `direct` **93.8%** vs `rag` 92.5% per-check repeatability.
- `70 - 99 KB` (Exp 008, 6 docs): `direct` **96.7%** vs `rag` 93.3% per-check repeatability.
- `176 - 305 KB` (Exp 011, 4 docs): `direct` **97.5%** (3/4 exact scores) vs `rag` **87.5%** (**0/4 exact scores**).

On the 176-305 KB cohort, the PI's **`hybrid_dossier`** idea (full paper **plus** a compact, zero-model-call pre-retrieved RAG lead dossier) closely matched `direct` (`38/40 = 95.0%` vs `39/40 = 97.5%`), achieved **4/4 triage unanimity**, **4/4 exact integer scores**, fewer stop-tool validation retries (5/132 vs 7/132), and surfaced a real passage in 305 KB P3045R0 (*"more than 90% of all the stars on GitHub"*) that both `direct` and `rag` missed 3/3 times.

In **Experiment 013** (Joaquín's 10 legacy ground-truth papers, 19 KB to **431 KB** P3045R9, 60 runs), `direct` and `hybrid_dossier` again finished very close: `direct` edged ahead on repeatability (**95/100** vs 94/100), exact 10-bit identity (**7/10** vs 6/10), and rank correlation with the three human reviewers (**Spearman rho = 0.768** vs 0.689), while `hybrid_dossier` edged ahead on quote stability (**25/65** vs 21/63) and stop-tool retries (**11/330** vs 12/330) and surfaced two real P0260R20 passages (`why_standard` and `field_experience` citing `[Hughes97]`) that `direct` missed 3/3 times.

In **Experiment 016** (`gemini/gemini-helium` vs `runpod/deepseek-v4-flash`, both `direct` on Joaquín's 10 papers, 30 runs each), the two completely different model families agreed on **95/100 (95.0%)** majority-vote decisions, with four papers (`P2728R14`, `P0260R20`, `P1040R11`, `P2719R7`) producing the exact same 10-bit vector **6/6 times across both models**. Gemini Helium cut stop-tool retries to **0/330 (0.0%)**, hit **10/10** triage unanimity, **97/100 (97.0%)** repeatability (including **10/10** on `future_evolution`), and **29/60 (48.3%)** quote stability - yet kept the same **7/10** exact whole-paper score identity and showed lower correlation against legacy human means (**r = 0.573, rho = 0.567** vs DeepSeek's **0.692 / 0.768**) because it applied `future_evolution`, `scope_restraint`, and `checkable_artifact` more strictly.

In **Experiment 018** (tightened `future_evolution` and `early_design` wording, run separately on both `runpod/deepseek-v4-flash` and `gemini/gemini-helium` across Joaquín's 10 papers, 30 runs each), the same wording edit pushed the two models in **opposite directions**. Gemini Helium hit **99/100 (99.0%)** repeatability, **9/10 (90.0%)** exact 10-bit vectors and exact scores, **10/10** triage unanimity, **1/330 (0.3%)** stop-tool retries, and **5/5** pre-registered `future_evolution` targets (recovering `P3045R9` 3/3 on the `'L'` reservation). DeepSeek V4 Flash regressed from 95/100 to **93/100 (93.0%)** repeatability, 7/10 to **6/10 (60.0%)** exact 10-bit vectors/scores, and 12/330 (3.6%) to **19/330 (5.8%)** retries, while picking up `P2806R5` (3/3) and `P2719R7` (3/3) on `future_evolution`. Cross-model majority-vote agreement dipped from 95/100 (95.0%) to **93/100 (93.0%)**. Note that inspecting full quotes also revealed `P3091R6`'s `future_evolution` citation names `P1255` (`std::reference_or`) after the snippet truncated in Experiment 016, making it a genuine borderline clause (a) passage rather than a clear false positive.

In **Experiment 020** (Gemini Helium effort ablation on Joaquín's 10 papers, `experiments/020-effort.md` matching Exp 018 wording), reasoning effort produced a **monotonic overthinking curve**. Turning effort down from `high` (967.5 K total reasoning tokens, 32,252/doc) to **`low`** (178.5 K total, 5,949/doc - 5.4x fewer) raised positive rate from 184/300 (61.3%) to **197/300 (65.7%)**, lifted agreement with DeepSeek Exp 018 from 93/100 to **98/100 (98.0%)**, hit **37/64 (57.8%)** quote stability (highest measured), held **97/100 (97.0%)** repeatability and **10/10** triage unanimity with **4/330 (1.2%)** retries, and beat both `high` and DeepSeek on human rank correlation (`rho = 0.730`). Cranking effort up to **`xhigh`** (3.23 M total reasoning tokens, 107,789/doc - 18.1x `low`) dropped positive rate to 178/300 (59.3%), agreement with DeepSeek to 89/100, median duration to 157.1s (max 235.4s), and caused 1/30 `empty_reply` failure.

In **Experiment 022** (full parity sweep of `gemini/gemini-helium` at `effort = "low"` across all 192 V2 doc runs previously run on DeepSeek: Exp 008 `direct`+`rag`, Exp 011 `direct`+`hybrid_dossier`+`rag`, Exp 013 `direct`+`hybrid_dossier`), Helium `low` beat DeepSeek across pooled all-mode metrics: **63/64 (98.4%)** vs 59/64 triage unanimity, **577/600 (96.2%)** vs 564/600 repeatability, **39/60 (65.0%)** vs 33/60 exact 10-bit vectors, **217/383 (56.7%)** vs 125/385 quote stability, and **21/1,992 (1.1%)** vs 80/1,992 retries, at nearly identical positive rate (1,188/1,800 = 66.0% vs 1,211/1,800 = 67.3%).

In **Experiment 023** (third model family: `openai-responses/gpt-6.3-astra` at provider default, Joaquín 10, Exp 018 wording, 30 runs), Astra **matched or beat both DeepSeek and Helium `low` on every metric while using 64 reasoning tokens/doc** (1,911 total vs 178,461 Helium `low`, 852,049 DeepSeek, 967,547 Helium `high`, and 3,233,677 Helium `xhigh`): **99/100 (99.0%)** repeatability, **9/10 (90%)** exact 10-bit/scores, **10/10** triage unanimity, **50/67 (74.6%)** exact quote stability, **1/330 (0.3%)** retries, **36.6s** median wall time, **202/300 (67.3%)** positive rate, and **r = 0.675 / rho = 0.787** against legacy human means (highest rank correlation measured).

In **Experiment 025** (full 30-paper `direct` parity across all three families, 7.8 KB to 431 KB, 90 runs/model), **`openai-responses/gpt-6.3-astra` dominated both DeepSeek and Helium `low`**: **30/30 (100%)** triage unanimity (vs 29/30 Helium `low`, 27/30 DeepSeek), **278/280 (99.3%)** repeatability (vs 270/280, 267/280), **26/28 (92.9%)** exact 10-bit vectors and scores (vs 20/28, 18/28), **131/184 (71.2%)** quote stability (vs 101/177, 58/179), and **5/930 (0.5%)** retries (vs 8/930, 48/930). On Exp 008 `direct`, where reference labels came from a completely separate model family, Astra hit **397/420 (94.5%, FP=11 FN=12)**, **48/48** triage, **139/140 (99.3%)** rep, **13/14** exact scores, and **1.0/1.0 Spearman on both tracks**.

In **Experiment 026** (fresh untouched `holdout-v3.csv`, 12 docs from 2023-2026, Exp 018 wording), both Astra and Helium `low` hit **12/12** triage unanimity and **10/10** cross-model agreement on `future_evolution`. Astra posted **95/100** rep, **41/49 (83.7%)** quote stability, **0/336 (0.0%)** retries, and **1,675** reasoning tokens (46/doc) vs Helium `low`'s **97/100** rep, **23/43 (53.5%)** quote stability, **6/336 (1.8%)** retries, and **171,264** reasoning tokens (4,757/doc, 102x Astra). Cross-model agreement was **93/100 (93.0%)**.

Four checks - `problem`, `quantitative_reach`, `alternatives`, and `benchmarks` - achieved **14/14 (100%) three-run repeatability and 42/42 (100%) agreement against independent blind reference labels** in both `direct` and `rag` modes on Experiment 008, and **10/10 (100%)** repeatability on Joaquín's 10 papers (alongside `scope_restraint` at 10/10).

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
| Stop-tool retries / accepted | 29/468 (6.2%) | **11/468 (2.4%)** |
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

## Experiment 011 - Extreme-length 3-arm ablation (175.9 to 304.8 KB)

Pre-registered in [LOG.md](LOG.md) Entry 011 (`38a3d10`); raw results archived in `experiments/results/011/` ([analyze_011.py](analyze_011.py)).

- **Cohort:** Four massive standalone R0 proposals (2 library, 2 toolchain): P2300R0 (175.9 KB), P2392R0 (180.0 KB), P0709R0 (185.7 KB), and P3045R0 (304.8 KB), hashes in [extreme-v2-hashes.json](extreme-v2-hashes.json).
- **Arms:** [experiments/011-extreme-ablation.md](experiments/011-extreme-ablation.md) with criteria byte-matched to [paperweight.md](paperweight.md), untouched provider `temperature`, 3 single-pass runs per arm (36 doc runs total).

| Arm | Triage unanimity | Per-check repeatability | Exact 10-bit identity | Exact score identity | Quote stability (3/3 pos) | Retries / accepted |
| --- | --- | --- | --- | --- | --- | --- |
| `direct` | 3/4 | **39/40 (97.5%)** | **3/4 (75%)** | 3/4 (75%) | 8/31 (25.8%) | 7/132 (5.3%) |
| `hybrid_dossier` | **4/4** | 38/40 (95.0%) | **3/4 (75%)** | **4/4 (100%)** | 8/31 (25.8%) | **5/132 (3.8%)** |
| `rag` alone | **4/4** | 35/40 (87.5%) | 0/4 (0%) | 0/4 (0%) | **9/27 (33.3%)** | **5/132 (3.8%)** |

*Note on retries:* counts how many times Lua `adhoc` stop-tool validation (`submit_triage` / `submit_point`) rejected a submission for mechanical quote or status/track errors and sent it back for another turn, divided by accepted submissions (`1` triage + `len(points)` per doc run). Not network errors or voting.

### Key observations from Experiment 011

- **`rag` alone collapsed at extreme length:** Zero of four papers kept a stable score or bit vector across three runs. `rag` completely missed `future_evolution` on both P0709R0 (1/3 runs) and P3045R0 (0/3 runs, missing *"`'L'` is reserved for possible future localization use in case C++ standard library gets access to the ICU-like database"*).
- **Chunking is unnecessary on `runpod/deepseek-v4-flash` up to 305 KB:** Even P3045R0 (304.8 KB, ~76k tokens) fits comfortably inside the model's 393,216-token context window and completed inline under 120 seconds.
- **Where `hybrid_dossier` showed real promise:** One P3045R0 run under `hybrid_dossier` surfaced a real, borderline `quantitative_reach` passage (*"have more than 90% of all the stars on GitHub in the field of physical units libraries for C++"*) that both `direct` and `rag` missed on all three runs. On the flip side, `hybrid_dossier` dropped `future_evolution` on that same run (`38/40` vs `direct`'s `39/40`). With n = 4 papers, `direct` and `hybrid_dossier` are effectively tied on stability; both decisively outperform `rag` alone.
- **Lone `direct` triage flip:** On P2392R0 (*"Posit for the sake of discussion"*), `direct` returned `toolchain` / `early_design` / `toolchain`, whereas both `rag` and `hybrid_dossier` returned `toolchain` 3/3.
- **Tradeoff for deployment:** Pure `direct` drops Runvil's `rag` and `std` pack dependencies entirely (simpler, zero local embedding model needed), while `hybrid_dossier` adds a zero-model-call RAG lead pre-pass at the cost of requiring the `rag` pack.

## Experiment 013 - Direct vs `hybrid_dossier` on Joaquín's 10 legacy papers (19 to 431 KB)

Pre-registered in [LOG.md](LOG.md) Entry 013 (`cc24a26`); raw results archived in `experiments/results/013/` ([analyze_013.py](analyze_013.py)).

- **Cohort:** P3045R9 (431 KB), P3100R8 (284 KB), P2719R7 (100 KB), P1040R11 (97 KB), P2728R14 (85 KB), P0260R20 (80 KB), P2806R5 (65 KB), P3091R6 (31 KB), P2287R6 (23 KB), and P2826R4 (19 KB). Hashes in [joaquin-10-hashes.json](joaquin-10-hashes.json).
- **Arms:** [experiments/011-extreme-ablation.md](experiments/011-extreme-ablation.md) unmodified, 3 single-pass runs per arm (60 doc runs total, zero timeouts, zero errors). Even 431 KB P3045R9 finished every run cleanly under 120 seconds.

| Metric | `direct` | `hybrid_dossier` |
| --- | --- | --- |
| Triage unanimity | **9/10** | **9/10** |
| Per-check 3-run unanimity | **95/100 (95.0%)** | 94/100 (94.0%) |
| Exact 10-bit / score identity | **7/10 (70%)** | 6/10 (60%) |
| Exact quote stability (3/3 pos) | 21/63 (33.3%) | **25/65 (38.5%)** |
| Retries / accepted | 12/330 (3.6%) | **11/330 (3.3%)** |
| Mean V2 total vs human mean (0-14): Pearson `r` / Spearman `rho` | **0.692 / 0.768** | 0.668 / 0.689 |
| `why_standard` vs human `vehicle` (`r`) | **0.460** | 0.432 |
| `artifact+field` vs human `implementation` (`r`) | **0.515** | 0.458 |

### Pooled across Experiments 011 and 013 (14 papers, 19 to 431 KB, 84 runs)

- **`direct`:** per-check repeatability **134/140 (95.7%)**, exact 10-bit **10/14 (71.4%)**, exact score **10/14 (71.4%)**, quote stability 29/94 (30.9%), retries 19/462 (4.1%).
- **`hybrid_dossier`:** per-check repeatability 132/140 (94.3%), exact 10-bit 9/14 (64.3%), exact score **10/14 (71.4%)**, quote stability **33/96 (34.4%)**, retries **16/462 (3.5%)**.

### Key observations from Experiment 013

- **Why `hybrid_dossier` is interesting but not yet a clear winner:** On P0260R20 (80 KB), `hybrid_dossier` surfaced real `why_standard` and `field_experience` (`[Hughes97]`) passages that `direct` missed 3/3 times, and stabilized P3100R8's `why_standard` and `checkable_artifact`. However, it also made P0260R20 noisier overall (6/7/7 vs `direct`'s 5/5/5) and dropped `future_evolution` on P3100R8 (1/3 vs `direct`'s 3/3).
- **The dominant remaining instability is `future_evolution`:** `8/10` in `direct`, `7/10` in `hybrid_dossier` (while `problem`, `quantitative_reach`, `alternatives`, `scope_restraint`, and `benchmarks` all hit `10/10` in both arms).
- **Expected rubric divergence vs legacy human grades:** P2728R14 received the lowest human mean (4.00/14) but scored 7/10 on all 6 V2 runs because V2 credits any explicit, quote-backed attempt regardless of persuasiveness. And `quantitative_reach` returned 0/10 on all 10 papers (including P3100R8, whose "81 instances" counts UB wording inside the standard itself rather than affected projects or users).

## Experiment 016 - Frontier model comparison: Gemini Helium vs DeepSeek V4 Flash

Pre-registered in [LOG.md](LOG.md) Entry 016 (`a509417`); raw results archived in `experiments/results/016/` ([analyze_016.py](analyze_016.py)).

- **Design:** Single-variable model swap using [experiments/011-extreme-ablation.md](experiments/011-extreme-ablation.md) unmodified (`context_mode = "direct"`, untouched provider defaults) on Joaquín's 10 legacy papers (19 to 431 KB, 3 single-pass runs, 30 doc runs, 330 accepted stop-tool submissions). Verified in Runvil journal that `gemini/gemini-helium` (`context`: 1,048,576, `thinking`: `always`, `default_effort`: `high`) served the calls.

| Metric (`direct`, Joaquín 10) | `runpod/deepseek-v4-flash` (Exp 013) | `gemini/gemini-helium` (Exp 016) |
| --- | --- | --- |
| Triage unanimity | 9/10 | **10/10** |
| Per-check 3-run unanimity | 95/100 (95.0%) | **97/100 (97.0%)** |
| `future_evolution` repeatability | 8/10 | **10/10** (0/10 positive) |
| Exact 10-bit / score identity | **7/10 (70%)** | **7/10 (70%)** |
| Exact quote stability (3/3 pos) | 21/63 (33.3%) | **29/60 (48.3%)** |
| Stop-tool retries / accepted | 12/330 (3.6%) | **0/330 (0.0%)** |
| Mean V2 total vs human mean (0-14): `r` / `rho` | **0.692 / 0.768** | 0.573 / 0.567 |
| Cross-model majority-vote agreement | **95/100 (95.0%)** | **95/100 (95.0%)** |

### Key observations from Experiment 016

- **Strong cross-model validity of the V2 rubric:** Two unrelated model families agreed on **95/100 (95.0%)** majority-vote decisions, and matched bit-for-bit on **6/6 runs** for P2728R14 (`1011111010`), P0260R20 (`1011100010`), P1040R11 (`1011101111`), and P2719R7 (`1011100101`).
- **Gemini Helium crushed mechanical hygiene and `future_evolution` stability, not exact whole-paper score identity:** 0/330 stop-tool retries (vs 12/330), 29/60 quote stability (vs 21/63), and 10/10 triage unanimity, yet both models produced 7/10 exact full scorecards (Helium's 3 flips were `P3045R9` `quantitative_reach`, `P3091R6` `adoption_cost`, and `P2287R6` `alternatives`).
- **The 5 cross-model disagreements (`MODEL-DIFF`) show asymmetric strictness rather than random noise:**
  - DeepSeek caught two valid positives Helium rejected: P3045R9 `future_evolution` (*"`'L'` is reserved for possible future localization use..."*) and P2826R4 `scope_restraint` (*"Direct recursion is generally not supported, as eager AST substitution must terminate."*).
  - Helium rightly rejected two weak DeepSeek positives on `future_evolution`: P3091R6 (current C++17 `std::optional` functionality) and P3100R8 (pending contract design options rather than future-revision compatibility).
  - P3100R8 `checkable_artifact` split on a reference to the P3850 prototype (DeepSeek 2/3, Helium 0/3).
- **Both models still flagged `P3045R9` as `early_design`** (DeepSeek 2/3, Helium 3/3) despite human reviewers treating it as a mature proposal.

## Experiment 018 - Tightened `future_evolution` and `early_design` wording (dual-model)

Pre-registered in [LOG.md](LOG.md) Entry 018 (`802d946`); raw results archived in `experiments/results/018_v2/` ([analyze_018.py](analyze_018.py)).

- **Design:** Only two wording changes from [experiments/011-extreme-ablation.md](experiments/011-extreme-ablation.md) in [experiments/018-tightened.md](experiments/018-tightened.md): (1) `future_evolution` explicitly admits (b) reserving a syntax slot/token/specifier for a named future capability and (c) warning an ABI choice cannot change later without breaking ABI, while excluding existing features (`std::optional`), pending unchosen options, and alternative designs; (2) `early_design` clarifies that a formal `Proposed Wording` section overrides stale introductory feedback notes, while an explicit incomplete/early-feedback disclaimer with no formal wording stays `early_design`. Run separately on `runpod/deepseek-v4-flash` and `gemini/gemini-helium` (`context_mode = "direct"`, untouched provider defaults, Joaquín's 10 papers, 3 single-pass runs per model = 60 doc runs, 660 accepted stop-tool submissions). All 60 SQLite journals verified exact served model and `completed` status.

| Metric (`direct`, Joaquín 10) | Exp 013 DS | Exp 018 DS | Exp 016 Helium | Exp 018 Helium |
| --- | --- | --- | --- | --- |
| Triage unanimity | 9/10 | **10/10** | **10/10** | **10/10** |
| Per-check 3-run unanimity | 95/100 (95.0%) | 93/100 (93.0%) | 97/100 (97.0%) | **99/100 (99.0%)** |
| `future_evolution` repeatability | 8/10 | 8/10 | **10/10** (0/10 pos) | **10/10** (2/10 pos) |
| Exact 10-bit / score identity | 7/10 (70%) | 6/10 (60%) | 7/10 (70%) | **9/10 (90%)** |
| Exact quote stability (3/3 pos) | 21/63 (33.3%) | 21/65 (32.3%) | **29/60 (48.3%)** | 27/61 (44.3%) |
| Stop-tool retries / accepted | 12/330 (3.6%) | 19/330 (5.8%) | **0/330 (0.0%)** | 1/330 (0.3%) |
| Duration (min / median / max) | - | 40.6s / 77.0s / 115.7s | - | **33.7s / 63.2s / 95.9s** |
| Mean V2 total vs human mean (0-14): `r` / `rho` | **0.692 / 0.768** | 0.675 / 0.705 | 0.573 / 0.567 | 0.605 / 0.546 |
| Cross-model majority-vote agreement | 95/100 (95.0%) | 93/100 (93.0%) | 95/100 (95.0%) | 93/100 (93.0%) |
| Identical 10-bit vectors on 6/6 runs | 4/10 | 2/10 | 4/10 | 2/10 |

DeepSeek's 19/330 retries split into 5 triage retries and 14 point retries (`checkable_artifact` 4, `scope_restraint` 3, `adoption_cost` 2, `why_standard` 2, `future_evolution` 1, `quantitative_reach` 1, `problem` 1). Helium's 1/330 retry was on `scope_restraint`.

### Targeted `future_evolution` and `early_design` check

| Paper | Exp 018 target | DS 013 -> 018 | Helium 016 -> 018 | Note from full quotes |
| --- | --- | --- | --- | --- |
| P3045R9 | 1 | `[1,1,1] -> [1,1,1]` | **`[0,0,0] -> [1,1,1]`** | Both quote `'L'` reserved for possible future localization (3/3 each). |
| P2728R14 | 1 | `[1,1,1] -> [1,1,1]` | `[1,1,1] -> [1,1,1]` | Both quote output buffer size ABI constraint (3/3 each). |
| P3091R6 | 0 (revised note) | `[1,1,0] -> [1,1,0]` | `[0,0,0] -> [0,0,0]` | Full quote names `P1255` (`std::reference_or`) after Exp 016's 115-char truncation; genuine borderline clause (a). |
| P2806R5 | 0 | `[0,0,1] -> [1,1,1]` | `[0,0,0] -> [0,0,0]` | DS cites reflection macro injection (r1) and shipping `do` before pattern matching so it can be removed (r2, r3). |
| P3100R8 | 0 | **`[1,1,1] -> [0,0,1]`** | `[0,0,0] -> [0,0,0]` | DS mostly dropped Option C/D; r3 cited Option A evolving to Option C if `P4298R0` lands. |
| P2719R7 | not listed | `[0,0,0] -> [1,1,1]` | `[0,0,0] -> [0,0,0]` | DS quotes making implicit parameters mandatory so future parameters use `std::type_identity` without API explosion. |

- **Triage:** `P3045R9` hit **3/3 `early_design`** on both models (giving **10/10** triage unanimity on DeepSeek too), both quoting line 200's explicit *"incomplete and many chapters are still missing. It is published to gather early feedback"* note. P3045R9 has no `Proposed Wording` section, so this matches the document text.
- **Pre-registered predictions:** All three failed strictly on the cross-model/DeepSeek side (`future_evolution` cross-model stayed 7/10 vs predicted >= 9/10; overall cross-model fell from 95/100 to 93/100; DeepSeek `future_evolution` repeatability stayed 8/10 vs predicted >= 9/10). Only Helium matched every pre-registered `future_evolution` target (5/5, 3/3 each).
- **The 7 cross-model diffs (Exp 018):** `P3091R6`, `P2806R5`, and `P2719R7` on `future_evolution` (DS higher recall, Helium stricter); `P3045R9` on `quantitative_reach` (DS 2/3 on >90% GitHub stars, Helium 0/3); `P3100R8` on `checkable_artifact` (DS 3/3 on `P3850` prototype, Helium 0/3); `P2826R4` on `scope_restraint` (DS 3/3 on direct recursion exclusion, Helium 0/3); and `P2287R6` on `alternatives` (DS 3/3 on prior revision proposing `b1`, Helium 1/3 on GCC `-std=c++17` mode - Helium's sole flip across all 100 pairs).
- **Overfitting caveat:** The `std::optional` exclusion and `Proposed Wording` triage clause were informed by Experiment 016 on this same 10-paper cohort. Confirming whether the wording generalizes requires a fresh untouched holdout evaluated on both models.
- **Model choice implication:** The model effect is now larger than the wording effect on borderline precision vs recall. Helium is substantially cleaner and faster (99/100 rep, 9/10 exact scores, 1/330 retries, 63.2s median vs 77.0s), yet strictly drops several defensible passages that DeepSeek catches (`P2826R4` `scope_restraint`, `P3100R8` `checkable_artifact`, `P2287R6` `alternatives`, `P3091R6` `P1255`, `P2719R7` `std::type_identity`).

## Experiment 020 - Gemini Helium effort ablation (`low` vs `high` vs `xhigh`)

Pre-registered in [LOG.md](LOG.md) Entry 020 (`19d5333`); raw results archived in `experiments/results/020_effort/` ([analyze_020.py](analyze_020.py)).

- **Design:** Exact wording from [experiments/018-tightened.md](experiments/018-tightened.md), adding only `models.use("default", { effort = args.effort })` in [experiments/020-effort.md](experiments/020-effort.md). Joaquín's 10 papers (19 to 431 KB), `context_mode = "direct"`, 3 single-pass runs per effort level (`low` and `xhigh` new = 60 completed runs + 1 failed initial `xhigh` run on `P2719R7`; `high` reused from Exp 018 Helium). All SQLite journals verified `gemini/gemini-helium` (and `runpod/deepseek-v4-flash` for Exp 018 DeepSeek reference).

| Metric (Joaquín 10, Exp 018 wording) | Helium `low` | Helium `high` (Exp 018) | Helium `xhigh` | DeepSeek (Exp 018) |
| --- | --- | --- | --- | --- |
| Completed / failed runs | **30/30** (0 failed) | **30/30** (0 failed) | 30/31 (1 `empty_reply`) | **30/30** (0 failed) |
| Triage unanimity | **10/10** | **10/10** | **10/10** | **10/10** |
| Per-check 3-run unanimity | 97/100 (97.0%) | **99/100 (99.0%)** | 97/100 (97.0%) | 93/100 (93.0%) |
| Exact 10-bit / score identity | 7/10 (70%) | **9/10 (90%)** | 8/10 (80%) | 6/10 (60%) |
| Exact quote stability (3/3 pos) | **37/64 (57.8%)** | 27/61 (44.3%) | 29/58 (50.0%) | 21/65 (32.3%) |
| Stop-tool retries / accepted | 4/330 (1.2%) | 1/330 (0.3%) | **0/330 (0.0%)** | 19/330 (5.8%) |
| Positive rate | 197/300 (65.7%) | 184/300 (61.3%) | 178/300 (59.3%) | 205/300 (68.3%) |
| Total reasoning tokens (30 runs) | **178,461** (5,949/doc) | 967,547 (32,252/doc) | 3,233,677 (107,789/doc) | 852,049 (28,402/doc) |
| Total completion tokens (30 runs) | **200,832** | 991,231 | 3,258,751 | 887,386 |
| Wall duration (min / med / max) | 46.3s / 94.4s / 114.0s | **33.7s / 63.2s / 95.9s** | 96.7s / 157.1s / 235.4s | 40.6s / 77.0s / 115.7s |
| Human mean `r` / `rho` (diagnostic) | 0.657 / **0.730** | 0.605 / 0.546 | 0.643 / 0.577 | **0.675** / 0.705 |
| Agree vs DeepSeek Exp 018 | **98/100 (98.0%)** | 93/100 (93.0%) | 89/100 (89.0%) | 100/100 |

Note on `low` wall duration: the 94.4s median reflects concurrent batch queueing of 10 simultaneous jobs; on `P2728R14` sum `model_ms` across calls scaled monotonically (`low` 35.5s, `high` 120.9s, `xhigh` 384.5s). Prompt tokens stayed ~11.4M across all 4 arms.

### Key findings from Experiment 020

- **Reasoning effort drove the strictness gap, not model family:** At `low`, Helium agreed **98/100 (98.0%)** with DeepSeek Exp 018 (only 2 diffs: `P3091R6` and `P2806R5` `future_evolution`), recovering all five other passages `high` rejected (`P3045R9` `quantitative_reach` 3/3, `P3100R8` `checkable_artifact` 3/3, `P2826R4` `scope_restraint` 2/3, `P2287R6` `alternatives` 2/3, `P2719R7` `future_evolution` 3/3). Both `P3045R9` `future_evolution` and `P2728R14` `future_evolution` stayed 3/3 and `P3045R9` stayed 3/3 `early_design` across all three effort levels.
- **`xhigh` overthought past the mark:** Positive rate fell monotonically (`low` 65.7% -> `high` 61.3% -> `xhigh` 59.3%), agreement with DeepSeek fell (`98/100 -> 93/100 -> 89/100`), and `xhigh` dropped `P2287R6` `why_standard` (0/3, valid core-language gap) while also introducing 1/30 `empty_reply` failure and passing a bad `P3091R6` `adoption_cost` quote (*"Advantages of the R0 Design Over the Current Design"*). On `P2719R7`, `high` had actually slipped in two weak positives (`alternatives` citing ODR motivation, `field_experience` citing existing specification) that `xhigh` rejected, whereas `low` quoted genuine macro workarounds and edge-case testing.
- **Pre-registered threshold check:** `low` passed >= 97/100 repeatability (97/100) and beat `high` on tokens (5.4x fewer), quote stability (+13.5 pp), and DeepSeek/human alignment; it sat 1 retry above <= 3/330 (4/330) and agreed 95/100 with `high` (vs >= 97/100) specifically because it stopped over-rejecting the 5 passages `high` filtered. Using `low` for Step 2 (full DeepSeek parity sweep) gives the cleanest cost-and-recall comparison while keeping `high` results from Exps 016 and 018 archived alongside it.

## Experiment 022 - Full parity sweep: Helium `low` vs DeepSeek V4 Flash (192 doc runs each)

Pre-registered in [LOG.md](LOG.md) Entry 022 (`ff02fda`); raw results archived in `experiments/results/022_helium_low/` ([analyze_022.py](analyze_022.py)). All 192 completed SQLite journals verified `gemini/gemini-helium` (11 initial `011_rag` journals stopped incomplete during a Runvil daemon restart and were cleanly re-run in `*_b.sqlite`).

| Dataset / Mode | Model | Triage u | Rep | Exact vec / score | Quote stab | Retries / acc | Pos rate | Cross-agree |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 008 `direct` (16 docs) | DeepSeek | 15/16 | 133/140 (95.0%) | 8/14 / 8/14 | 29/85 (34.1%) | 29/468 (6.2%) | 266/420 (63.3%) | 129/140 (92.1%) |
| 008 `direct` (16 docs) | **Helium `low`** | **16/16** | **136/140 (97.1%)** | **11/14 / 11/14** | **48/84 (57.1%)** | **2/468 (0.4%)** | 258/420 (61.4%) | 129/140 (92.1%) |
| 008 `rag` (16 docs) | DeepSeek | 15/16 | 130/140 (92.9%) | 6/14 / 6/14 | 25/83 (30.1%) | 11/468 (2.4%) | 265/420 (63.1%) | 128/140 (91.4%) |
| 008 `rag` (16 docs) | **Helium `low`** | **16/16** | **136/140 (97.1%)** | **10/14 / 10/14** | **49/83 (59.0%)** | **3/468 (0.6%)** | 257/420 (61.2%) | 128/140 (91.4%) |
| 011 `direct` (4 docs) | DeepSeek | 3/4 | **39/40 (97.5%)** | **3/4 / 3/4** | 8/31 (25.8%) | 7/132 (5.3%) | 95/120 (79.2%) | 38/40 (95.0%) |
| 011 `direct` (4 docs) | Helium `low` | **4/4** | 37/40 (92.5%) | 2/4 / 2/4 | **17/31 (54.8%)** | **2/132 (1.5%)** | 99/120 (82.5%) | 38/40 (95.0%) |
| 011 `hybrid_dossier` | DeepSeek | **4/4** | **38/40 (95.0%)** | **3/4 / 4/4** | 8/31 (25.8%) | **5/132 (3.8%)** | 96/120 (80.0%) | 38/40 (95.0%) |
| 011 `hybrid_dossier` | Helium `low` | **4/4** | **38/40 (95.0%)** | 2/4 / 2/4 | **18/30 (60.0%)** | **5/132 (3.8%)** | 94/120 (78.3%) | 38/40 (95.0%) |
| 011 `rag` (4 docs) | DeepSeek | **4/4** | 35/40 (87.5%) | 0/4 / 0/4 | 9/27 (33.3%) | 5/132 (3.8%) | 89/120 (74.2%) | 35/40 (87.5%) |
| 011 `rag` (4 docs) | **Helium `low`** | **4/4** | **38/40 (95.0%)** | **2/4 / 2/4** | **14/30 (46.7%)** | **1/132 (0.8%)** | 93/120 (77.5%) | 35/40 (87.5%) |
| 013 `direct` (10 docs) | DeepSeek | **9/10** | 95/100 (95.0%) | **7/10 / 7/10** | 21/63 (33.3%) | 12/330 (3.6%) | 197/300 (65.7%) | 93/100 (93.0%) |
| 013 `direct` (10 docs) | Helium `low` | **9/10** | **97/100 (97.0%)** | **7/10 / 7/10** | **36/62 (58.1%)** | **4/330 (1.2%)** | 190/300 (63.3%) | 93/100 (93.0%) |
| 013 `hybrid_dossier` | DeepSeek | 9/10 | 94/100 (94.0%) | **6/10 / 6/10** | 25/65 (38.5%) | 11/330 (3.3%) | 203/300 (67.7%) | 95/100 (95.0%) |
| 013 `hybrid_dossier` | Helium `low` | **10/10** | **95/100 (95.0%)** | 5/10 / 5/10 | **35/63 (55.6%)** | **4/330 (1.2%)** | 197/300 (65.7%) | 95/100 (95.0%) |
| **Pooled `direct` (28 scored)** | DeepSeek | 27/30 | 267/280 (95.4%) | 18/28 / 18/28 | 58/179 (32.4%) | 48/930 (5.2%) | 558/840 (66.4%) | 260/280 (92.9%) |
| **Pooled `direct` (28 scored)** | **Helium `low`** | **29/30** | **270/280 (96.4%)** | **20/28 / 20/28** | **101/177 (57.1%)** | **8/930 (0.9%)** | 547/840 (65.1%) | 260/280 (92.9%) |
| **Pooled ALL modes (60 scored)** | DeepSeek | 59/64 | 564/600 (94.0%) | 33/60 / 34/60 | 125/385 (32.5%) | 80/1992 (4.0%) | 1211/1800 (67.3%) | - |
| **Pooled ALL modes (60 scored)** | **Helium `low`** | **63/64** | **577/600 (96.2%)** | **39/60 / 39/60** | **217/383 (56.7%)** | **21/1992 (1.1%)** | 1188/1800 (66.0%) | - |

- **Exp 008 reference labels (circularity caveat - drafted by parent model family):** Helium `low` matched DeepSeek on `008_direct` at 389/420 (92.6%, FP=14 FN=17 vs DeepSeek FP=18 FN=13) and hit 48/48 triage (vs 46/48), `toolchain` Spearman `[1.0, 1.0, 1.0]`. On `008_rag`, Helium `low` hit 388/420 (92.4%, FP=14 FN=18 vs DeepSeek 380/420) and `library`/`toolchain` Spearman `[1.0, 1.0, 1.0]`. Notice one genuine Helium `low` miss on `008_direct` (`085af410bef4` `benchmarks`, *"100 times slower... Averaged over an entire benchmark"*, DS 3/3 vs Helium `low` 0/3).
- **Joaquín 10 human correlation (diagnostic, un-tightened Exp 013):** `direct` DeepSeek `r=0.692/rho=0.768` vs Helium `low` `r=0.586/rho=0.566`; `hybrid_dossier` DeepSeek `r=0.668/rho=0.689` vs Helium `low` `r=0.662/rho=0.646`. (Under Exp 018 tightened wording in Exp 020, Helium `low` rose to `rho=0.730`.)
- **Helium `low` token totals (completed journals):** `008_direct` 269,528 reasoning / 6.97M prompt; `008_rag` 265,740 / 6.69M; `011_direct` 82,882 / 7.71M; `011_hybrid` 80,878 / 8.09M; `011_rag` 84,826 / 2.31M; `013_direct` 181,769 / 11.54M; `013_hybrid` 179,718 / 12.17M. Zero `empty_reply` or `tool_loop_exhausted` failures in any completed mode.

## Experiment 023 - Third model family: `openai-responses/gpt-6.3-astra` (Joaquín 10, Exp 018 wording)

Pre-registered in [LOG.md](LOG.md) Entry 023; raw results archived in `experiments/results/023_astra/` ([analyze_023.py](analyze_023.py)).

- **Transport discovery:** OpenAI Chat Completions (`openai/gpt-6.3-astra`, `openai/gpt-5.5`) rejects reasoning plus function tools with HTTP 400. Switching to OpenAI Responses (`openai-responses/*`) worked cleanly on both: `gpt-5.5` (`effort = "low"`, 18.3s, 1,232 reasoning tokens, score 5, `1011100100`) and `gpt-6.3-astra` (provider default, 23.4s, 17 reasoning tokens, score 5, `1011100100`, 0 retries).
- **All 30 journals verified `openai-responses/gpt-6.3-astra`, `completed`, zero errors.**

| Metric (Joaquín 10, Exp 018 wording) | **Astra (default)** | Helium `low` | Helium `high` | Helium `xhigh` | DeepSeek (Exp 018) |
| --- | --- | --- | --- | --- | --- |
| Completed / failed | **30/30** | **30/30** | **30/30** | 30/31 (1 `empty_reply`) | **30/30** |
| Triage unanimity | **10/10** | **10/10** | **10/10** | **10/10** | **10/10** |
| Per-check repeatability | **99/100 (99.0%)** | 97/100 (97.0%) | **99/100 (99.0%)** | 97/100 (97.0%) | 93/100 (93.0%) |
| Exact 10-bit / score identity | **9/10 (90%)** | 7/10 (70%) | **9/10 (90%)** | 8/10 (80%) | 6/10 (60%) |
| Exact quote stability (3/3 pos) | **50/67 (74.6%)** | 37/64 (57.8%) | 27/61 (44.3%) | 29/58 (50.0%) | 21/65 (32.3%) |
| Stop-tool retries / accepted | 1/330 (0.3%) | 4/330 (1.2%) | 1/330 (0.3%) | **0/330 (0.0%)** | 19/330 (5.8%) |
| Positive rate | 202/300 (67.3%) | 197/300 (65.7%) | 184/300 (61.3%) | 178/300 (59.3%) | 205/300 (68.3%) |
| Total reasoning tokens (30 runs) | **1,911 (64/doc)** | 178,461 (5,949/doc) | 967,547 (32,252/doc) | 3,233,677 (107,789/doc) | 852,049 (28,402/doc) |
| Total completion tokens (30 runs) | **22,881** | 200,832 | 991,231 | 3,258,751 | 887,386 |
| Wall duration (min / med / max) | **14.4s / 36.6s / 122.8s** | 46.3s / 94.4s / 114.0s | 33.7s / 63.2s / 95.9s | 96.7s / 157.1s / 220.6s | 40.6s / 77.0s / 115.7s |
| Human mean `r` / `rho` (diag) | **0.675 / 0.787** | 0.657 / 0.730 | 0.605 / 0.546 | 0.643 / 0.577 | **0.675** / 0.705 |
| Agree vs DeepSeek 018 | 97/100 (97.0%) | **98/100 (98.0%)** | 93/100 (93.0%) | 89/100 (89.0%) | 100/100 |

- **Quote quality check:** On `P3100R8` `future_evolution` (3/3 identical), Astra quoted the `"safe C++"` profile compatibility argument; on `P2806R5` `future_evolution` (3/3 identical), Astra quoted the `*expr-or-braced-init-list*` grammar compatibility with pattern matching; on `P3091R6` `future_evolution` (3/3 identical), Astra quoted `P1255` (`std::reference_or`); on `P2719R7` `future_evolution` (3/3 identical), Astra quoted `std::type_identity` avoiding API explosion; on `P2826R4` `scope_restraint` (3/3), Astra quoted direct recursion; and Astra rejected `P3045R9` `quantitative_reach` (>90% GitHub stars) 3/3. Its lone flip in 100 pairs was `P3100R8` `checkable_artifact` (`[0,0,1]`, citing `P3850` prototype).
- **Cross-model agreement:** Astra agreed 97/100 with DeepSeek 018, 95/100 with Helium `low`, 94/100 with Helium `high`, and 90/100 with Helium `xhigh`.

## Steps 3 & 4 synthesis: model roles vs sticking to one model

- **Core architectural discovery:** Because Paperweight V2 already decomposes scoring into 10 single-pass binary quote lookups, **heavy chain-of-thought reasoning hurts repeatability, quote stability, speed, and cost** across all three families (64 reasoning tokens/doc on Astra beat 5.9 K on Helium `low`, 28.4 K on DeepSeek, 32.3 K on Helium `high`, and 107.8 K on Helium `xhigh`).
- **DeepSeek V4 Flash no longer earns a slot:** Helium `low` beat DeepSeek across all 192 pooled doc runs (577/600 vs 564/600 rep, 39/60 vs 33/60 exact, 56.7% vs 32.5% quote stability, 21/1,992 vs 80/1,992 retries, 4.8x fewer reasoning tokens), and Astra beat both on Joaquín 10 (99/100 rep, 9/10 exact, 74.6% quote stability, 1/330 retries, 36.6s median, 64 reasoning tokens/doc, `rho = 0.787`).
- **Recommendation:** Stick to **one model** - **`openai-responses/gpt-6.3-astra`** (pure `direct` mode) - *if* it confirms the same dominance on Exp 008, Exp 011, and a fresh untouched holdout. Only add a second model (**Astra + Helium `low`**, NOT DeepSeek) if you specifically want a `contested` flag on the ~5% cross-family disagreements (`95/100` agreement).

## Experiments 025 & 026 - Astra 30-paper `direct` parity, fresh `holdout-v3`, and `paperweight.md` sync

Pre-registered in [LOG.md](LOG.md) Entries 025 and 026 (`7a63b74`); raw results archived in `experiments/results/025_astra/` and `experiments/results/026_holdout_v3/` ([analyze_025_026.py](analyze_025_026.py)). All 132 completed SQLite journals verified exact served model and zero failures.

### Experiment 025 - Pooled 3-family `direct` comparison (30 docs, 28 scored, 7.8 to 431 KB, 90 runs/model)

| Cohort | Model | Triage u | Rep | Exact vec / score | Quote stab | Retries / acc | Pos rate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 008 `direct` (16 docs) | DeepSeek | 15/16 | 133/140 (95.0%) | 8/14 / 8/14 | 29/85 (34.1%) | 29/468 (6.2%) | 266/420 (63.3%) |
| 008 `direct` (16 docs) | Helium `low` | **16/16** | 136/140 (97.1%) | 11/14 / 11/14 | 48/84 (57.1%) | **2/468 (0.4%)** | 258/420 (61.4%) |
| 008 `direct` (16 docs) | **Astra** | **16/16** | **139/140 (99.3%)** | **13/14 / 13/14** | **61/86 (70.9%)** | 3/468 (0.6%) | 260/420 (61.9%) |
| 011 `direct` (4 docs) | DeepSeek | 3/4 | 39/40 (97.5%) | 3/4 / 3/4 | 8/31 (25.8%) | 7/132 (5.3%) | 95/120 (79.2%) |
| 011 `direct` (4 docs) | Helium `low` | **4/4** | 37/40 (92.5%) | 2/4 / 2/4 | 17/31 (54.8%) | 2/132 (1.5%) | 99/120 (82.5%) |
| 011 `direct` (4 docs) | **Astra** | **4/4** | **40/40 (100.0%)** | **4/4 / 4/4** | **20/31 (64.5%)** | **1/132 (0.8%)** | 93/120 (77.5%) |
| 013 `direct` (10 docs) | DeepSeek | 9/10 | 95/100 (95.0%) | 7/10 / 7/10 | 21/63 (33.3%) | 12/330 (3.6%) | 197/300 (65.7%) |
| 013 `direct` (10 docs) | Helium `low` | 9/10 | 97/100 (97.0%) | 7/10 / 7/10 | 36/62 (58.1%) | 4/330 (1.2%) | 190/300 (63.3%) |
| 013 `direct` (10 docs, 018 word) | **Astra** | **10/10** | **99/100 (99.0%)** | **9/10 / 9/10** | **50/67 (74.6%)** | **1/330 (0.3%)** | 202/300 (67.3%) |
| **Pooled `direct` (28 scored)** | DeepSeek | 27/30 | 267/280 (95.4%) | 18/28 / 18/28 | 58/179 (32.4%) | 48/930 (5.2%) | 558/840 (66.4%) |
| **Pooled `direct` (28 scored)** | Helium `low` | 29/30 | 270/280 (96.4%) | 20/28 / 20/28 | 101/177 (57.1%) | 8/930 (0.9%) | 547/840 (65.1%) |
| **Pooled `direct` (28 scored)** | **Astra** | **30/30** | **278/280 (99.3%)** | **26/28 / 26/28** | **131/184 (71.2%)** | **5/930 (0.5%)** | 555/840 (66.1%) |

- **Unconfounded Exp 008 reference agreement:** Because `openai-responses/gpt-6.3-astra` is unrelated to the parent model that drafted [holdout-v2-reference-labels.json](holdout-v2-reference-labels.json), Astra's **397/420 (94.5%, FP=11 FN=12)**, **48/48** triage, and **`[1.0, 1.0, 1.0]` Spearman on both `library` and `toolchain`** are clean out-of-family validation.
- **Cross-model agreement:** `008_direct` Astra vs DS **134/140 (95.7%)**, Astra vs Helium `low` **133/140 (95.0%)**; `011_direct` Astra vs DS **39/40 (97.5%)**, Astra vs Helium `low` **37/40 (92.5%)**.
- **Token totals (completed journals):** `025` Astra `008_direct`: 1,970 reasoning / 6.33M prompt; `025` Astra `011_direct`: 1,106 reasoning / 7.04M prompt.

### Experiment 026 - Fresh untouched `holdout-v3.csv` (12 docs, 2023-2026, Exp 018 wording)

| Model | Triage u | Rep | Exact vec / score | Quote stab | Retries / acc | Pos rate | Reasoning tokens | Wall med / max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Astra (default)** | **12/12** | 95/100 (95.0%) | 6/10 / 6/10 | **41/49 (83.7%)** | **0/336 (0.0%)** | 153/300 (51.0%) | **1,675** (46/doc) | **89.6s / 109.5s** |
| Helium `low` | **12/12** | **97/100 (97.0%)** | **7/10 / 7/10** | 23/43 (53.5%) | 6/336 (1.8%) | 134/300 (44.7%) | 171,264 (4,757/doc) | 94.4s / 115.2s |

- **Triage and `future_evolution` generalized cleanly out of sample:** Both models matched metadata triage 12/12 (3/3 each) and agreed **10/10** with **10/10** repeatability on `future_evolution`. Three papers matched bit-for-bit 6/6 (`P2930R0`, `P2946R0`, `P4452R0`).
- **Cross-model agreement:** **93/100 (93.0%)** (met >= 92% prediction).
- **The 7 diffs read verbatim:** Astra won cleanly on `P3833R0` `alternatives` (comparing `std::scoped_lock` vs `std::multi_lock`) and `P3833R0` `adoption_cost` (explicit UB precondition on `pm`); Helium `low` won cleanly on `P4453R0` `checkable_artifact` (`stdexec` GitHub link); four others were borderline (`P3933R0` `alternatives` citing `P3852`, `P4449R0` `alternatives` citing `P1857R3`, `P4431R0` `field_experience` citing unnamed `memcpy` code, and `P2921R0` `alternatives` citing `try_emplace`).
- **Pooled across all 42 docs / 38 scored papers (Exp 025 + Exp 026):** Astra **42/42** triage, **373/380 (98.2%)** rep, **32/38 (84.2%)** exact, **172/233 (73.8%)** quote stab, **5/1,266 (0.4%)** retries; Helium `low` **41/42** triage, **367/380 (96.6%)** rep, **27/38 (71.1%)** exact, **124/220 (56.4%)** quote stab, **14/1,266 (1.1%)** retries.
- **Note on `paperweight.md` and `AGENTS.md`:** [paperweight.md](paperweight.md) is now synced to pure `direct` mode (zero `rag`/`std` pack dependencies, full-paper triage + `GradeDirect`, PDF ligature cleanup, Exp 018 tightened `future_evolution` and `early_design` wording). [AGENTS.md](AGENTS.md) retires `runpod/deepseek-v4-flash` and switches the standing pair to `openai-responses/gpt-6.3-astra` and `gemini/gemini-helium` (`effort = "low"`).

## Experiment 028 - Dual-clerk mode and tightened `alternatives` wording test

Pre-registered in [LOG.md](LOG.md) Entry 028; raw results archived in `experiments/results/028_alternatives/` (36 completed doc runs, zero failures).

- **Dual-clerk mode in [paperweight.md](paperweight.md):** Opt-in via `dual_clerk: true` (default `false` so single-model runs never touch Runvil's default `roles.fast` binding, which pointed to an offline local Unsloth model during smoke testing). With `roles.fast` bound to a different model family (`gemini/gemini-helium`), `prefer_effort(fast_role, "low")` automatically picks `low` when available, runs both clerks without voting, and emits `[~]` contested flags with both clerk tags and the verbatim quote. Dual-clerk smoke run on `P3833R0` (`gpt-6.3-astra` + `gemini-helium (low)`) returned `3/10 confirmed (1 contested)`.
- **Tightened `alternatives` wording ([experiments/028-alternatives.md](experiments/028-alternatives.md)):** Explicitly admits a modified existing `std::` type and an earlier revision's distinct mechanism; explicitly excludes background history explaining current C++ or past adopted papers and bare precedents cited solely to imitate (`follow the example of X`).

| Paper | Astra baseline -> 028 | Helium `low` baseline -> 028 | Note from 028 quotes |
| --- | --- | --- | --- |
| P3833R0 | `[1,1,1] -> [1,1,1]` | **`[0,0,0] -> [1,1,1]`** | Both cite `std::span` rejected alternative (3/3 each). |
| P3933R0 | `[1,1,1] -> [1,1,1]` | **`[0,0,1] -> [1,1,1]`** | Both cite the same complexity-vs-`constexpr` alternative. |
| P4449R0 | **`[1,1,1] -> [0,0,0]`** | `[0,0,0] -> [0,0,0]` | Both cleanly reject the C++20 `P1857R3` history passage. |
| P2921R0 | `[1,1,1] -> [1,1,1]` | **`[0,0,0] -> [1,1,1]`** | Both drop weak `try_emplace` quote and find real `std::expected` API comparison. |
| P2287R6 | `[1,1,1] -> [1,1,1]` | **`[0,1,1] -> [1,1,1]`** | Both cite the exact same prior-revision `b1` passage. |
| P2930R0 (control) | `[1,1,1] -> [1,1,1]` | `[1,1,1] -> [1,1,1]` | Unchanged control (`3/3` each). |

- **Result:** Cross-model agreement on these 6 papers jumped from **2/6 (33.3%) to 6/6 (100.0%)** with **36/36 (100.0%)** per-run unanimity across both models. Overfitting caveat: these 5 target papers informed the wording edit, so confirm out-of-sample on a fresh cohort before relying on the gain. The tightened `alternatives` wording is staged in [experiments/028-alternatives.md](experiments/028-alternatives.md) pending PI sign-off to fold into [paperweight.md](paperweight.md) and [RUBRIC.md](RUBRIC.md).

## Experiment 031 - Fresh out-of-sample check (`holdout-v4.csv`, `2024-10`, synced wording)

Pre-registered in [LOG.md](LOG.md) Entry 031 (`2e238ee`); raw results archived in `experiments/results/031_holdout_v4/` ([analyze_031.py](analyze_031.py)).

- **Cohort:** 10 fresh `2024-10` R0 papers (5,518 to 46,224 bytes, zero overlap with all prior sets, zero PI-authored papers), 3 single-pass `direct` runs per model (60 completed doc runs; 1 Astra journal recorded HTTP 404 from a caller model-slug typo `gpt-6.md` and was cleanly run as `astra_r3_P3433R0_b.sqlite`).

| Model | Triage u | Rep | Exact vec / score | Quote stab | Retries / acc | Pos rate | Reasoning tokens | Wall med / max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Astra (default)** | **9/10** | **89/90 (98.9%)** | **8/9 / 8/9** | 29/39 (74.4%) | **0/320 (0.0%)** | 118/270 (43.7%) | **3,079** (103/doc) | 81.6s / 108.0s |
| Helium `low` | **9/10** | 85/90 (94.4%) | 5/9 / 6/9 | **28/36 (77.8%)** | **0/310 (0.0%)** | 115/270 (42.6%) | 146,142 (4,871/doc) | **74.3s / 110.4s** |

*(Triage denominator `9/10`: `P2645R0` "path_view: a design that took a wrong turn" split between `not_proposal` and `early_design` on both models.)*

- **Pre-registered predictions:** Astra met all three targets (98.9% rep >= 96%, 74.4% quote stab >= 70%, 0.0% retries <= 1%). Out-of-sample cross-model predictions missed: `alternatives` agreed **7/9 (77.8%)** (vs >= 9/10) and overall agreement was **79/90 (87.8%)** (vs >= 93%), with 1/10 exact 6/6 paper (`P3407R0`).
- **Genuine complementary catches found verbatim (validating `dual_clerk` mode):**
  - Helium `low` caught **3 real compiler-prototype `field_experience` lessons** Astra missed 3/3 (`P2998R0` Clang deduction-guide check, `P3367R0` `createLocal` stack rewrite, `P3421R0` Clang `consteval` destructor diagnostic) plus `P2998R0`/`P3324R0` `scope_restraint`.
  - Astra caught **3 real `adoption_cost` / `future_evolution` disclosures** Helium `low` missed 3/3 (`P3349R0` iterator side effects, `P3413R0` `P2988R7` `value_or` evolution, `P3421R0` runtime `constexpr std::vector` destructor execution), while slipping 1 bare goal quote on `P3367R0` `problem` and 2 weak `alternatives` quotes (`P3425R0` hand-flattened `then()`, `P3433R0` HTML `<del>` markup).
- **Implication:** On mature/larger proposals Astra alone hit 99.3% repeatability and 26/28 exact scores; on short `2024-10` R0s, Astra stayed far more repeatable (89/90 vs 85/90) at 47x fewer reasoning tokens, while **`dual_clerk: true` (`[~]` contested flags)** is worth turning on when you specifically want to catch `toolchain` prototype lessons Astra skipped.

## Experiment 033 - Post-report contradiction/context verification: `rag_verify` vs `direct_verify`

Pre-registered in [LOG.md](LOG.md) Entry 033 (`91098fc`); raw results archived in `experiments/results/033_rag_verify/` ([analyze_033.py](analyze_033.py)).

- **Design:** 15 real verbatim `[x]` claims from prior runs across 8 papers (6.5 KB to 431 KB `P3045R9`). `rag_verify` supplied enclosing heading + ±800-char local window plus up to 6 non-overlapping remote hybrid RAG chunks queried with claim + contradiction terms; `direct_verify` supplied the full cleaned paper. Same quote-first `submit_verdict` tool (`holds` | `qualified` | `contradicted` | `misapplied`), 1 pass per claim x 2 arms x 2 models (60/60 completed, **0/60 retries**).

| Arm (15 claims) | Retries | Prompt tokens | Reasoning tokens | Med / max wall time | Holds / Qual / Contra / Misapp |
| --- | --- | --- | --- | --- | --- |
| `astra_rag` | **0/15** | **45,912** (11.9x fewer) | **87** | 26.9s / 101.1s | 7 / 2 / 0 / 6 |
| **`astra_direct`** | **0/15** | 546,450 | 125 | **2.7s / 4.7s** | 6 / 2 / 0 / 7 |
| `helium_rag` | **0/15** | **50,282** (11.9x fewer) | 6,383 | 27.7s / 102.2s | 10 / 1 / 0 / 4 |
| **`helium_direct`** | **0/15** | 596,662 | 7,689 | **3.1s / 5.9s** | 8 / 2 / 0 / 5 |

### Key findings from Experiment 033

- **Post-report verification DOES catch real errors the first pass let through:**
  - All 4 arms flagged `c01_p2826_scope_qual` (`qualified`, exact `if consteval`/`if constexpr` exception), `c10_p3433_alt_del` (`misapplied`, internal `product-type` `<del>` markup), and `c12_p3367_prob_bare` (`misapplied`, bare goal under `### Intention for wording changes`).
  - Astra (both arms) caught `c02_p3091_adopt_trap` (rejected R0 design advantages) and `c04_p3045_quant` (>90% GitHub stars != user reach); Helium `low` passed both as `holds`.
  - Helium `low` (both arms) caught `c15_p3421_adopt` as motivation-for-`consteval` rather than a cost of `consteval` (Astra flagged `qualified` on the `s0`/`s1`/`s2` example).
  - Zero outright `contradicted` verdicts (0/60) appeared in these 15 real claims; real defects were `qualified` and `misapplied`.
- **`direct_verify` beat `rag_verify` on both accuracy and speed:** Only `direct_verify` caught `c09_p3100_artifact` (`P3850` has no public URL in 284 KB `P3100R8`, flagged by *both* Astra `misapplied` and Helium `low` `qualified`, missed by `rag_verify` on both) and finished **10x faster** (2.7s median / 4.7s max vs 26.9s / 101.1s, because local CPU embedding of 431 KB took ~100s per call). `rag_verify`'s sole win was **11.9x fewer prompt tokens** (45.9K vs 546.5K).
- **Watch verifier subjectivity:** On `c13_p3367_field` and `c14_p2998_field`, Astra `direct_verify` rejected Helium's Clang implementation-effort notes as `"not testing prototype on code"`. Post-report verification should therefore **annotate** (`qualified` / `misapplied` with evidence quote) rather than silently delete `[x]` claims.

## Experiment 036 - 4-model frontier panel on `holdout-v4` (`Opus 5.6 low`, `GPT-5.5 low`)

Pre-registered in [LOG.md](LOG.md) Entry 036 (`3e86504`); raw results archived in `experiments/results/036_holdout_v4_panel/` ([analyze_036.py](analyze_036.py)). All 60 new SQLite journals verified exact served model and `completed` status (one Opus journal `opus_r3_P3421R0.sqlite` landed in `.papers/runs/036_holdout_v4/` due to a path typo and was verified separately).

- **Markdown-prose refactor (`3e86504`):** Moved all 13 criterion rule expositions out of Lua string tables into Markdown under `## Criteria` (`### Common`, `### Library`, `### Toolchain`) in [paperweight.md](paperweight.md) and [experiments/036-md.md](experiments/036-md.md), loaded verbatim via `prompt.section()` (removing `/` from two heading titles because `prompt.section()` splits on `/`; display labels unchanged).
- **Smoke checks passed:** `P3833R0` dual-clerk (`gpt-6.3-astra` + `claude-opus-5-6 (low)`) returned `3/10 confirmed (1 contested)`; `P2826R4` (`gpt-6.3-astra`, `verify_claims: true`) returned `5/10 [context-checked: 2 flagged]`.

| Model (`holdout-v4`, 9 unanimously scored) | Triage u (10) | Rep | Exact vec / score | Quote stab | Retries / acc | Pos rate | Agree vs Astra |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Astra (default)** | 9/10 | **89/90 (98.9%)** | **8/9 / 8/9** | 29/39 (74.4%) | **0/297 (0.0%)** | 118/270 (43.7%) | 90/90 |
| **Opus 5.6 (`low`)** | **10/10** | 86/90 (95.6%) | 5/9 / 5/9 | 25/39 (64.1%) | **0/297 (0.0%)** | 121/270 (44.8%) | **82/90 (91.1%)** |
| Helium (`low`) | 9/10 | 85/90 (94.4%) | 5/9 / 6/9 | **28/36 (77.8%)** | **0/297 (0.0%)** | 115/270 (42.6%) | 79/90 (87.8%) |
| GPT-5.5 (`low`) | 9/10 | 85/90 (94.4%) | 6/9 / 6/9 | 18/44 (40.9%) | 8/297 (2.7%) | 138/270 (51.1%) | **82/90 (91.1%)** |

*(Pairwise agreement: Helium vs Opus **85/90 = 94.4%**, Astra vs Opus 82/90, Astra vs GPT-5.5 82/90, GPT-5.5 vs Opus 82/90, GPT-5.5 vs Helium 81/90, Astra vs Helium 79/90.)*

### Key findings from Experiment 036

- **Claude Opus 5.6 (`low`) is the strongest second clerk:** It alone got **10/10 triage unanimity** (correctly classifying `P2645R0` *"argues that standardizing `path_view` in its current form would not only perpetuate past design flaws..."* as `not_proposal` 3/3 while all other three models split), hit **0/297 retries**, agreed **82/90 (91.1%)** with Astra and **85/90 (94.4%)** with Helium `low`, rejected `P3433R0` `<del>` diff markup (0/3), recovered `P2998R0` `scope_restraint` + `field_experience` (3/3), `P3367R0` `field_experience` (3/3), `P3425R0` `alternatives` (3/3) + `scope_restraint` (3/3), and `P3421R0` `adoption_cost` (3/3).
- **GPT-5.5 (`low`) is dominated:** Lowest quote stability (40.9%), only model with retries (8/297 = 2.7%), tied-lowest repeatability (85/90), and slipped a promise-only `problem` quote on `P3413R0`.
- **Astra remains the most repeatable primary clerk** (89/90 = 98.9%, 8/9 exact scorecards, 0/297 retries). Pairing **Astra (`default`) + Claude Opus 5.6 (`low`)** in `dual_clerk: true` mode (zero code edits needed) beats Astra + Helium `low` on triage, repeatability (95.6% vs 94.4%), `<del>` rejection, and `P3425R0`/`P3421R0` coverage.

## Experiment 038 - Opus 5.6 effort curve (`low`/`medium`/`high`) and full 52-doc parity sweep

Pre-registered in [LOG.md](LOG.md) Entry 038 (`8843550`); raw results archived in `experiments/results/038_opus_effort/` and `experiments/results/038_opus_med_parity/` ([analyze_038.py](analyze_038.py), 186 new completed doc runs, zero failures; all SQLite journals verified `anthropic/claude-opus-5-6` and `completed`, except `v3_r3_P2921R0` where the journal path matched the JSON output path and was overwritten after completion).

### Part A - Opus 5.6 effort curve (`holdout-v4`, 9 unanimously scored)

| Effort | Triage u (10) | Rep | Exact vec / score | Quote stab | Retries | Pos rate | Agree vs Astra |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `low` (Exp 036) | **10/10** | 86/90 (95.6%) | 5/9 / 5/9 | 25/39 (64.1%) | **0/297 (0.0%)** | 121/270 (44.8%) | **82/90 (91.1%)** |
| **`medium` (default)** | **10/10** | **88/90 (97.8%)** | **7/9 / 7/9** | **28/39 (71.8%)** | **0/297 (0.0%)** | 119/270 (44.1%) | **82/90 (91.1%)** |
| `high` | **10/10** | 84/90 (93.3%) | 4/9 / 4/9 | 23/37 (62.2%) | **0/297 (0.0%)** | 121/270 (44.8%) | **82/90 (91.1%)** |

Opus 5.6 peaked sharply at its native default **`medium`** (88/90 vs 86/90 `low` and 84/90 `high`), dropping again at `high`. Because [paperweight.md](paperweight.md) previously forced `effort = "low"` on the secondary clerk, it now leaves `secondary` at provider default unless `secondary_effort` is passed explicitly (for example `"low"` for `gemini/gemini-helium`).

### Part B - Full 52-doc `direct` benchmark (47 unanimously scored, 156 runs/model, 5.5 KB to 431 KB)

| Cohort | Model | Triage u | Rep | Exact vec / score | Quote stab | Retries / acc | Pos rate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `008_direct` (16) | **Astra** | **16/16** | **139/140 (99.3%)** | **13/14 / 13/14** | 61/86 (70.9%) | 3/468 (0.6%) | 260/420 (61.9%) |
| `008_direct` (16) | Opus `med` | **16/16** | 136/140 (97.1%) | 10/14 / 10/14 | **61/85 (71.8%)** | **0/468 (0.0%)** | 261/420 (62.1%) |
| `008_direct` (16) | Helium `low` | **16/16** | 136/140 (97.1%) | 11/14 / 11/14 | 48/84 (57.1%) | 2/468 (0.4%) | 258/420 (61.4%) |
| `011_direct` (4) | **Astra** | **4/4** | **40/40 (100.0%)** | **4/4 / 4/4** | 20/31 (64.5%) | **1/132 (0.8%)** | 93/120 (77.5%) |
| `011_direct` (4) | Opus `med` | **4/4** | 38/40 (95.0%) | 2/4 / 2/4 | **23/31 (74.2%)** | **1/132 (0.8%)** | 95/120 (79.2%) |
| `011_direct` (4) | Helium `low` | **4/4** | 37/40 (92.5%) | 2/4 / 2/4 | 17/31 (54.8%) | 2/132 (1.5%) | 99/120 (82.5%) |
| `joaquin-10` (10) | **Astra** | **10/10** | **99/100 (99.0%)** | **9/10 / 9/10** | **50/67 (74.6%)** | **1/330 (0.3%)** | 202/300 (67.3%) |
| `joaquin-10` (10) | Opus `med` | **10/10** | 95/100 (95.0%) | 6/10 / 6/10 | 49/67 (73.1%) | 3/330 (0.9%) | 209/300 (69.7%) |
| `joaquin-10` (10) | Helium `low` | 9/10 | 97/100 (97.0%) | 7/10 / 7/10 | 36/62 (58.1%) | 4/330 (1.2%) | 190/300 (63.3%) |
| `holdout-v3` (12) | Astra | **12/12** | 95/100 (95.0%) | 6/10 / 6/10 | 41/49 (83.7%) | **0/336 (0.0%)** | 153/300 (51.0%) |
| `holdout-v3` (12) | **Opus `med`** | **12/12** | **98/100 (98.0%)** | **8/10 / 8/10** | **41/48 (85.4%)** | **0/336 (0.0%)** | 148/300 (49.3%) |
| `holdout-v3` (12) | Helium `low` | **12/12** | 97/100 (97.0%) | 7/10 / 7/10 | 23/43 (53.5%) | 6/336 (1.8%) | 134/300 (44.7%) |
| `holdout-v4` (10) | **Astra** | 9/10 | **89/90 (98.9%)** | **8/9 / 8/9** | **29/39 (74.4%)** | **0/297 (0.0%)** | 118/270 (43.7%) |
| `holdout-v4` (10) | Opus `med` | **10/10** | 88/90 (97.8%) | 7/9 / 7/9 | 28/39 (71.8%) | **0/297 (0.0%)** | 119/270 (44.1%) |
| `holdout-v4` (10) | Helium `low` | 9/10 | 85/90 (94.4%) | 5/9 / 6/9 | 28/36 (77.8%) | **0/297 (0.0%)** | 115/270 (42.6%) |
| **POOLED (52 / 47)** | **Astra** | 51/52 | **462/470 (98.3%)** | **40/47 / 40/47** | 201/272 (73.9%) | 5/1,563 (0.3%) | 826/1,410 (58.6%) |
| **POOLED (52 / 47)** | **Opus `med`** | **52/52** | 455/470 (96.8%) | 33/47 / 33/47 | **202/270 (74.8%)** | **4/1,563 (0.3%)** | 832/1,410 (59.0%) |
| **POOLED (52 / 47)** | Helium `low` | 50/52 | 452/470 (96.2%) | 32/47 / 33/47 | 152/256 (59.4%) | 14/1,563 (0.9%) | 796/1,410 (56.5%) |

- **Unconfounded `008_direct` ref-label agreement:** Opus `med` **396/420 (94.3%, FP=12 FN=12)**, **48/48** triage, **0/468** retries (essentially tied with Astra's 397/420 = 94.5%; note Opus `med` used `036-md.md`'s synced wording while Astra used earlier `v2-ablation.md`).
- **Joaquín 10 human correlation (diagnostic):** Opus `med` **`r = 0.730` / `rho = 0.767`** (highest Pearson `r`), Astra `r = 0.675` / **`rho = 0.787`** (highest Spearman `rho`), Helium `low` `r = 0.586` / `rho = 0.566`.
- **Pooled cross-model agreement (470 pairs):** **Astra vs Opus `med` 443/470 (94.3%)**, Opus `med` vs Helium `low` 441/470 (93.8%), Astra vs Helium `low` 436/470 (92.8%).
- **Bottom line:** Across 52 documents, **`openai-responses/gpt-6.3-astra` (default)** + **`anthropic/claude-opus-5-6` (`medium` default)** is the clear champion `dual_clerk` pair (Astra leads repeatability 98.3% and exact scorecards 40/47; Opus `med` leads triage 52/52, quote stability 74.8%, retries 4/1,563, and Pearson `r = 0.730`).

## Diff-markup audit (`clean_paper()` - negative result)

Reproduced by [audit_diff_tags.py](audit_diff_tags.py) (zero model tokens spent; `LOG.md` Entry 040). Testing before editing `clean_paper()` overturned the assumption in Exps 031, 033, and 036 prose that `P3433R0`'s `<del>` tags represent deleted diff markup slipping into quotes:

- **Across all 52 benchmark papers:** 23/52 contain `<del>` or `<ins>`, 17/52 contain `<del>`, and 12/17 place every `<del>` strictly after the `Wording` heading (for example `P3100R8`: 72/0; `P2719R7`: 80/0; `P2998R0`: 21/0; `P3407R0`: 10/0; `P2287R6`: 10/0; `P0317R0`: 8/0).
- **All 5/17 papers with `<del>` before a `Wording` heading are `tomd` PDF conversions emitting false `<del>` tags** (`P3433R0`: 6/6 tokens like `::` and `(obj...)`; `P2946R0`: 6/6 syntax-colored code, section titles, and footnote `1`; `P0707R0`: 1/1 `static_assert` line; `P0709R0`: 2/2 string literals; `P2392R0`: 3/3 double-escaped `&lt;del&gt;...&lt;/del&gt;`). Out-of-benchmark `P3412R0` (`tomd`) similarly wraps 10 real code tokens in `<del>`.
- **Across all 5,839 archived positive quotes (excluding `033_rag_verify`):** **27/5,839** contain literal `<del>`/`<ins>` tags - 21 from `P3433R0` (`adoption_cost` 18/18, `alternatives` 3/18) and 6 from `P2946R0` (`future_evolution`) - and **0/5,839** quote real deleted wording-diff markup.
- **Exp 033 correction:** All 4/4 `c10_p3433_alt_del` verifier outputs rejected the passage as an internal `product-type` complication rather than `<del>` diff markup.
- **Decision:** Keep `clean_paper()` unchanged. Stripping `<del>...</del>` content would corrupt `tomd` papers (`std<del>::</del>make_obj_using_allocator` -> `stdmake_obj_using_allocator`), while unwrapping tags would merge deleted and inserted text inside real `Proposed Wording` diffs. False `<del>` emission belongs upstream in `tomd`.

## Next decision

Choose between: (1) testing the **Helium+RAG quote-verifier hypothesis** (DeepSeek proposes `true` quotes, Helium+RAG verifies only those positive hits to test whether pairing DS recall with Helium precision resolves the 7 diffs without V1 Entry 028's one-sided FP shift), (2) confirming the Experiment 018 wording on a **fresh untouched holdout** across both models (plus deciding whether a prior revision of the same paper counts for `alternatives`), or (3) syncing [paperweight.md](paperweight.md) and choosing the shipping architecture.

## Reproducing Experiments 008, 011, 013, 016, and 018

1. Restore `.papers/holdout-v2/` matching [holdout-v2-hashes.json](holdout-v2-hashes.json), `.papers/extreme-v2/` (plus `P2300R0`/`P2392R0` in `.papers/raw/`) matching [extreme-v2-hashes.json](extreme-v2-hashes.json), and `.papers/joaquin-10/` matching [joaquin-10-hashes.json](joaquin-10-hashes.json).
2. Run `python -X utf8 build_v2_eval.py` to verify criteria parity and rebuild Experiment 008 shards.
3. Run `python -X utf8 analyze_v2.py experiments/results/v2_direct experiments/results/v2_rag`, `python -X utf8 analyze_011.py`, `python -X utf8 analyze_013.py`, `python -X utf8 analyze_016.py`, and `python -X utf8 analyze_018.py` to recount all archived JSON outputs.
