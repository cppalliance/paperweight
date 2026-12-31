# Paperweight V2 research log

## 2026-12-30 | 000 | Archive V1 and stage V2 rubric review

**Archive.** Tagged commit `23fad97` as `v1` and moved all tracked V1 files (except `.gitignore`) into [2026-12-30-v1/](2026-12-30-v1/README.md). Kept `.gitignore` and the gitignored `.papers/` raw cache at the repository root.

**Why restart at V2.** Review of [2026-12-30-v1/chat/skillgate-paperweight-markdown-documentation.md](2026-12-30-v1/chat/skillgate-paperweight-markdown-documentation.md) and [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) showed that V1 skipped PI sign-off on core rubric substitutions, bundled multiple prompt/architecture changes together between runs, shipped an uneven `why_standard` bar across tracks (17 of 17 toolchain vs 5 of 18 library), lacked papers over 65,000 bytes in the holdout, and lacked independent human labels on the original papers.

**High-confidence V1 findings carried forward:**
- Leave model `temperature` untouched at provider defaults (DeepSeek).
- Use typed `adhoc` stop tools with `quote` ordered before `present` and Lua verbatim substring checks instead of text-parsed structured output.
- Run one pass per check; never use multi-sample voting to hide variance.
- Subjective scope comparisons (`narrower_remedy`) repeatedly failed stability (75% to 87.5% across four rewrites).
- Context-free two-sentence snipping degraded `checkable_artifact` (100% down to 81.2%) because headers and surrounding context matter.
- Whole-paper exact-score agreement is far stricter than per-check agreement (V1 holdout: 84 of 90 checks vs 3 of 9 identical scorecards).
- Triage reliably separates non-proposals and exploratory papers from actionable proposals.
- `quantitative_reach`, `benchmarks`, and `future_evolution` are sparse in R0 papers and worth keeping as targets.

**V1 claims NOT carried forward as proven:**
- Do not treat V1's 169 of 170 calibration unanimity as production reliability (80 checks were synthetic edits of two papers used during tuning).
- Do not treat V1's `library` and `toolchain` `/10` totals as directly comparable.
- Do not treat V1's `scores.csv` as a safe ranking (6 of 9 unseen papers moved by one point).
- Do not treat the 65,000-byte RAG cutoff as optimal until ablated as a single variable.

**Current gate.** Drafted V2 [AGENTS.md](AGENTS.md), [PRINCIPLES.md](PRINCIPLES.md), [RUBRIC.md](RUBRIC.md), and [STATE.md](STATE.md). No V2 model runs may execute until the PI resolves the five open decisions in [RUBRIC.md](RUBRIC.md) and signs off on [PRINCIPLES.md](PRINCIPLES.md).

## 2026-12-30 | 001 | Lock four core V2 rubric decisions

**PI decisions recorded in [RUBRIC.md](RUBRIC.md) and [PRINCIPLES.md](PRINCIPLES.md):**
1. **`alternatives`:** Narrowed to external competing designs, prior WG21 proposals, or existing ecosystem approaches with an explicit tradeoff (dropping internal design/naming tweaks that saturated V1 at 35 of 35).
2. **`why_standard` parity:** Report `library` and `toolchain` proposals on separate track-scoped leaderboards; never merge both tracks into one ranking.
3. **`scope_restraint` vs minimality:** Kept `scope_restraint` and renamed it honestly as deliberate exclusions, dropping any claim that Paperweight scores minimality.
4. **Triage:** Added `early_design` as a fourth label for exploratory or feedback papers without proposed wording (such as P1635R0, P2685R0, and P2481R0), distinct from administrative `not_proposal` documents.

**Still awaiting PI sign-off before any V2 model run:** Four proposed edge-case defaults in [RUBRIC.md](RUBRIC.md) (`problem`, `adoption_cost`, `checkable_artifact`, `field_experience`), the beneficiary-reach wording in [PRINCIPLES.md](PRINCIPLES.md), the candidate rule in [AGENTS.md](AGENTS.md), and the fresh stratified V2 holdout manifest (including papers over 65,000 bytes) with pre-run human labels.

## 2026-12-30 | 002 | Approve PRINCIPLES.md wording and AGENTS.md gate rule

**PI approvals:**
- Accepted the direct-vs-indirect beneficiary wording in [PRINCIPLES.md](PRINCIPLES.md) (no edits needed).
- Accepted the candidate rule into [AGENTS.md](AGENTS.md): *"Pause before any model run until the investigator signs off on changes to `PRINCIPLES.md`, `RUBRIC.md`, or the holdout manifest."*
- Kept repository local until the V2 holdout manifest is ready.

**Held for prose review.** The investigator asked to review the four edge-case defaults in [RUBRIC.md](RUBRIC.md) (`problem`, `adoption_cost`, `checkable_artifact`, `field_experience`) against the exact V1 holdout split quotes before locking them.

## 2026-12-30 | 003 | Lock all four edge-case rulings and evaluate early_design papers

**PI rulings recorded in [RUBRIC.md](RUBRIC.md):**
1. **`problem`:** Require prose stating what goes wrong or falls short; a commented code listing alone (P3008R0 Listing 1) does not qualify.
2. **`adoption_cost`:** Credit explicit hazards, footguns, overload ambiguities, or rejected-input limitations of this paper's *proposed* design (P0683R0's surprising parse, P4247R0 Run 2's missing unsigned support); exclude costs of *rejected alternatives* (P4247R0 Run 3's rejected `std::abs` mirroring).
3. **`checkable_artifact`:** Follow in-paper `References` entries cited from the body as the proposal's implementation or prototype (P1950R0 `[Impl]`), rather than requiring URLs inline in body prose.
4. **`field_experience`:** Accept reported user requests/observations tied to a named shipping library (P1222R0 `boost::container::flat_set` - thin evidence exposed directly by the quote); reject pure mechanism claims with no deployment or user observation (P0274R0 `SmallVector` `malloc` claim).
5. **`early_design` handling:** Evaluate `early_design` papers instead of dropping them, keeping them off scored proposal leaderboards and reporting what to include in the next revision.

**Assistant pushback logged:** Recommending checklist-only reporting (`Paperweight: early design - checklist for R1`, zero generated advice prose) to preserve V1's anti-slop constraint, and keeping external companion/hyperlinked papers out of scope (following in-paper `References` only) unless the PI chooses to expand fetching.

## 2026-12-30 | 004 | Lock RUBRIC.md completely

**PI confirmations:**
- `early_design` rendering: **checklist-only** with no numeric score and no generated prose (`[x]` already present with quote, `[ ]` missing for R1).
- Reference scope: **in-paper `References` only** when cited from the body as the implementation or prototype; external linked papers and companion drafts are not fetched.

`AGENTS.md`, `PRINCIPLES.md`, and `RUBRIC.md` are now locked. Next gate: select a fresh stratified V2 holdout manifest blindly from metadata and byte sizes (ensuring `> 65 KB` papers appear in both `library` and `toolchain` tracks) for PI sign-off and pre-run human labeling.

## 2026-12-30 | 005 | Draft stratified V2 holdout manifest (metadata only)

**Method.** Selected 16 markdown-available documents in [holdout-v2.csv](holdout-v2.csv) using `user-wg21-papers` MCP `list_mailing_papers` and `get_paper_download_url` byte-size metadata only. No paper URL was fetched and no paper text was read. Excluded all 51 V1 IDs and their base P-numbers, PI-authored papers, and omnibus/`Mandating`/Annex sweeps.

- **Stratification:** 3 `library` `<= 65 KB` (`P0317R0`, `P1402R0`, `P3139R0`), 3 `library` `> 65 KB` (`P1031R0`, `P1935R0`, `P3153R0`), 3 `toolchain` `<= 65 KB` (`P2071R0`, `P2881R0`, `P2719R0`), 3 `toolchain` `> 65 KB` (`P0707R0`, `P3294R0`, `P3715R0`), 2 `early_design` (`P0773R0`, `P2687R0`), and 2 `not_proposal` (`N4781`, `N5010`).
- **Pending gate:** PI sign-off on [holdout-v2.csv](holdout-v2.csv) before downloading text, recording pre-run human labels, or running any V2 model evaluation.

## 2026-12-30 | 006 | Freeze V2 holdout downloads and draft blind reference labels

**Manifest approved and downloaded.** Downloaded all 16 Markdown files to gitignored `.papers/holdout-v2/`, verified exact byte-count parity with [holdout-v2.csv](holdout-v2.csv), and recorded SHA-256 hashes in [holdout-v2-hashes.json](holdout-v2-hashes.json). Pushed `master` (`d7370d4`) and tag `v1` (`23fad97`) to `origin`.

**Provisional blind reference labels ([holdout-v2-reference-labels.json](holdout-v2-reference-labels.json)).** Four independent blind reader subagents (parent model family, separate from Runvil `runpod/deepseek-v4-flash`) read all 16 full raw files without seeing `holdout-v2.csv` or `2026-12-30-v1/`. All **103** quoted passages verified verbatim (4 to 85 words, 0 failures) against the raw Markdown files.

- **Triage differences vs metadata guesses:** `P1935R0` (`library` -> `early_design`, `"This document starts the discussion..."`) and `P3715R0` (`toolchain` -> `early_design`, `"a full proposal for fixing the semantics is not yet provided"`). Both metadata guesses stay intact in [holdout-v2.csv](holdout-v2.csv).
- **Borderline flags for PI spot-check:** 3 triage flags (`P0773R0`, `P1935R0`, `P2687R0`) and 47 check flags across 140 checks.
- **Conversion artifact observed:** `P1031R0` contains PDF ligature control character `\u001c` inside `file` and `Specification`.
- **Status:** Provisional pending PI spot-check. Zero DeepSeek V2 model calls have run.

## 2026-12-30 | 007 | Lock reference labels, build V2 prompt and ablation harness

**Reference labels locked.** PI confirmed `P1935R0` and `P3715R0` as `early_design` (leaving original metadata guesses intact in [holdout-v2.csv](holdout-v2.csv)) and locked [holdout-v2-reference-labels.json](holdout-v2-reference-labels.json) as pre-run reference labels (drafted blindly by separate-model-family readers and approved via summary/borderline digest).

**V2 prompt and single-variable ablation harness built (zero DeepSeek runs yet):**
- [paperweight.md](paperweight.md): Implements locked [RUBRIC.md](RUBRIC.md) - four triage labels (`not_proposal`, `early_design`, `library`, `toolchain`), checklist-only `early_design` output with no score/prose, separate `library` and `toolchain` track labels, external-only `alternatives`, `scope_restraint` renamed honestly as deliberate exclusions, prose-required `problem`, proposed-design-only `adoption_cost`, cited in-paper `References` allowed for `checkable_artifact`, named-library user requests accepted for `field_experience`, and deterministic repair of PDF TeX ligature/dash control bytes observed in `P1031R0` (`\x15` -> `-`, `\x1b` -> `ff`, `\x1c` -> `fi`, `\x1d` -> `fl`, `\x1e` -> `ffi`, `\x1f` -> `ffl`).
- [experiments/v2-ablation.md](experiments/v2-ablation.md) and [experiments/v2-batch.md](experiments/v2-batch.md): Byte-for-byte identical criteria tables (verified by [build_v2_eval.py](build_v2_eval.py)) with explicit `context_mode` (`direct` vs `rag`) so Experiment 008 isolates ONLY reading mode on the exact same 16 blinded holdout documents.
- [analyze_v2.py](analyze_v2.py): Reports triage vs both original CSV guesses and locked reference labels, per-check repeatability, whole-paper exact-score and 10-bit vector identity, exact quote stability, track-scoped Spearman rank correlation, and reference-label agreement (`FP`/`FN`).

**Validation:** `runvil_check` passed cleanly on both `paperweight.md` and `experiments/v2-batch.md` (0 warnings). Awaiting PI greenlight to execute the pre-registered `direct` vs `rag` ablation (`3` single-pass runs per mode on the 16 holdout docs).

## 2026-12-30 | 008 | Pre-registration: direct-always vs rag-always ablation on V2 holdout

**Hypothesis and question.** Holding [experiments/v2-ablation.md](experiments/v2-ablation.md) wording, rules, model (`runpod/deepseek-v4-flash`), and provider-default `temperature` completely constant, compare two unconditional modes across all 16 blinded holdout documents (`7.8 KB` to `99.2 KB`):
- **`direct` (`experiments/results/v2_direct/`):** full paper text passed directly to Triage and every criterion worker, regardless of document size.
- **`rag` (`experiments/results/v2_rag/`):** hybrid RAG (`chunk_chars = 1400`, `overlap = 200`) + outline + opening `12 KB` + up to 3 `search_paper`/`read_lines` calls passed to every criterion worker, regardless of document size.

This directly tests both always-`direct` vs always-`rag` and whether performance diverges at the `65 KB` boundary (`10` small docs `<= 65 KB`, `6` large docs `> 65 KB`).

**Pre-registered metrics and decision rule across 3 independent single-pass runs per mode (`96` doc runs total):**
1. Triage accuracy against both original CSV guesses (`holdout-v2.csv`) and locked reference labels (`holdout-v2-reference-labels.json`), plus 3-run triage unanimity.
2. Per-check 3-run unanimity, whole-paper exact-score identity, exact 10-bit vector identity, and exact quote stability (3/3 positive checks).
3. Track-scoped Spearman rank correlation across runs (`library` and `toolchain` separately).
4. Agreement (`FP`/`FN`) against locked pre-run reference labels, broken out separately by `<= 65 KB` vs `> 65 KB`.
5. No prompt edits mid-experiment; record all failures, retries, and timeouts intact.

## 2026-12-30 | 009 | Archive legacy human ground data from Joaquín López Muñoz

Renamed `paperweight-ground-data.md` to [2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md) and added YAML frontmatter documenting its source Google Sheet snapshot (`2026-12-30`), receipt from Joaquín López Muñoz, reviewers (`Joaquín`, `Ion`, `Mungo`), November 2026 legacy runs (section 5.3), and derived agreement summaries (sections 4 and 6).

**Relevance to V2.** On the legacy 7-criterion `0/1/2` scale across 10 papers, human reviewers disagreed on `9/10` papers for `insufficiency` (`r = 0.48`), `8/10` for `audience` (`r = 0.50`), `7/10` for `coordination`, and `6/10` for `vehicle`, spanning `2.90` total points per paper on average (one reviewer vs the other two: `MAE 1.70`, `r = 0.84`). This independently supports V2's shift away from `0/1/2` whole-paper quality grading to atomic binary quote-verified disclosures. Note `P2719R7` is a later revision of V2 holdout paper `P2719R0`.

## 2026-12-30 | 010 | Experiment 008 results: direct beats rag on every metric (`0-100 KB`)

**Raw outputs archived in `experiments/results/v2_direct/` and `experiments/results/v2_rag/` (`96` single-pass doc runs, [analyze_v2.py](analyze_v2.py)).**

| Metric | `direct` always | `rag` always |
| --- | --- | --- |
| Triage vs locked reference | **46/48 (95.8%)** | 44/48 (91.7%) |
| Per-check 3-run unanimity | **133/140 (95.0%)** | 130/140 (92.9%) |
| Exact 10-bit / score identity | **8/14 (57.1%)** | 6/14 (42.9%) |
| Exact quote stability (pos) | **29/85 (34.1%)** | 25/83 (30.1%) |
| Ref-label agreement (FP / FN) | **389/420 (92.6%)** (18 / 13) | 380/420 (90.5%) (22 / 18) |
| Small `<= 65 KB` (8 docs) rep / ref | **75/80 (93.8%) / 221/240 (92.1%)** | 74/80 (92.5%) / 218/240 (90.8%) |
| Large `> 65 KB` (6 docs) rep / ref | **58/60 (96.7%) / 168/180 (93.3%)** | 56/60 (93.3%) / 162/180 (90.0%) |
| Spearman rank (`library`) | **0.89 - 0.97** | 0.73 - 0.95 |
| Spearman rank (`toolchain`) | **0.89 - 0.97** | 0.87 - 1.00 |

**Key findings:**
1. **`direct` strictly outperformed `rag` across both size buckets up to `99.2 KB` (`P0707R0`), overturning V1's untested assumption about a `65 KB` cutoff.** The largest drops under `rag` were `checkable_artifact` reference agreement (`38/42 -> 31/42`) and `field_experience` repeatability (`13/14 -> 10/14`).
2. **Four checks hit `14/14` (`100%`) repeatability AND `42/42` (`100%`) blind reference agreement in BOTH modes:** `problem`, `quantitative_reach`, `alternatives`, and `benchmarks`.
3. **Whole-paper stability rose sharply over V1 holdout:** exact score/vector identity climbed from `3/9` (`33.3%`) in V1 to **`8/14` (`57.1%`)** in V2 `direct`, and per-check repeatability climbed from `84/90` (`93.3%`) to **`133/140` (`95.0%`)** even with 6 large papers included.
4. **Scope limit:** Holdout max size was `99.2 KB`. Whether `rag` helps above `~120-175 KB` (e.g. `P2300R0`, `P2392R0`) remains untested in V2; keep `rag` as a fallback only at a higher threshold (or test `150 KB+` papers next).
5. **No post-hoc tuning performed on `paperweight.md`**, keeping the holdout clean.

## 2026-12-30 | 011 | Pre-registration: extreme-length (175-305 KB) 3-arm ablation

**Why.** Experiment 008 proved `direct` beats `rag` across `0-99.2 KB`, but left `150+ KB` untested. The PI also proposed using `rag` ahead of time to build a compact non-exhaustive evidence dossier injected alongside the full paper (zero extra model calls).

**Cohort ([extreme-v2-hashes.json](extreme-v2-hashes.json), 4 papers, 2 library + 2 toolchain):**
- `P2300R0` (`175,857` bytes, `std::execution`)
- `P2392R0` (`180,016` bytes, pattern matching `is`/`as`)
- `P0709R0` (`185,695` bytes, deterministic exceptions)
- `P3045R0` (`304,822` bytes, quantities and units library)

**Three arms ([experiments/011-extreme-ablation.md](experiments/011-extreme-ablation.md), criteria byte-matched to [paperweight.md](paperweight.md), untouched provider `temperature`, single pass per check):**
- `direct`: full paper alone.
- `rag`: hybrid RAG + outline + opening `12 KB` + up to 3 `search_paper`/`read_lines` calls (no full paper).
- `hybrid_dossier`: full paper **plus** pre-computed `rag.query(..., top_k = 5)` lead dossier compiled in Lua ahead of grading, labeled as non-exhaustive pointers.

**Measured across 3 independent single-pass runs per arm (`36` doc runs total):** triage unanimity, per-check 3-run unanimity (`40` paper-check pairs per arm), exact 10-bit / score identity (`4` papers per arm), quote stability on 3/3 positives, retry counts, and cross-arm agreement/diffs (inspecting every passage where arms disagree to check whether `hybrid_dossier` catches real evidence `direct` missed without inducing false positives).

## 2026-12-30 | 012 | Experiment 011 results: rag alone collapses at 176-305 KB; direct and hybrid_dossier dominate

**Raw outputs archived in `experiments/results/011/` ([analyze_011.py](analyze_011.py), `36` doc runs, all completed cleanly).**

- `direct`: triage unanimity `3/4` (`P2392R0` flipped once to `early_design`), per-check repeatability **`39/40` (`97.5%`)**, exact 10-bit **`3/4`**, exact score `3/4`, quote stability `8/31`, retries `7`.
- `hybrid_dossier`: triage unanimity **`4/4`**, per-check repeatability **`38/40` (`95.0%`)**, exact 10-bit **`3/4`**, exact score **`4/4`**, quote stability `8/31`, retries **`5`**.
- `rag` alone: triage unanimity **`4/4`**, per-check repeatability **`35/40` (`87.5%`)**, exact 10-bit **`0/4`**, exact score **`0/4`**, quote stability `9/27`, retries **`5`**.

**Diagnostic findings:**
- `rag` alone missed `future_evolution` on both `P0709R0` (`1/3`) and `P3045R0` (`0/3`, missing *"`'L'` is reserved for possible future localization use..."*).
- `hybrid_dossier` R3 surfaced a real borderline `quantitative_reach` passage in `P3045R0` (*"more than 90% of all the stars on GitHub in the field of physical units libraries for C++"*) that both `direct` and `rag` missed `3/3`, while dropping `future_evolution` on that same run.
- Recorded full Experiment 008 and 011 results in [FINDINGS.md](FINDINGS.md). Left [paperweight.md](paperweight.md) unchanged pending PI choice between pure `direct` (zero `rag`/`std` dependencies) and `hybrid_dossier` (requires `rag` pack).

## 2026-12-30 | 013 | Pre-registration: direct vs hybrid_dossier on Joaquín's 10 legacy papers

**Cohort ([joaquin-10-hashes.json](joaquin-10-hashes.json), `19 KB` to `431 KB`):** `P3045R9` (`431 KB`), `P3100R8` (`284 KB`), `P2719R7` (`100 KB`), `P1040R11` (`97 KB`), `P2728R14` (`85 KB`), `P0260R20` (`80 KB`), `P2806R5` (`65 KB`), `P3091R6` (`31 KB`), `P2287R6` (`23 KB`), and `P2826R4` (`19 KB`). Human ground-truth grades from `Joaquín`, `Ion`, and `Mungo` on the legacy 7-criterion `0/1/2` scale live in [2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md).

**Design.** Using [experiments/011-extreme-ablation.md](experiments/011-extreme-ablation.md) unmodified (same criteria, same `runpod/deepseek-v4-flash`, untouched provider `temperature`, single pass per check), run `3` independent trials of `direct` (`30` doc runs) and `3` independent trials of `hybrid_dossier` (`30` doc runs; full paper + zero-model-call pre-retrieved `rag.query(..., top_k = 5)` leads).

**Pre-registered metrics:**
1. Triage unanimity across all 10 papers (note these are mature R4-R20 proposals, not R0s).
2. Per-check 3-run unanimity (`100` paper-check pairs per arm), exact 10-bit vector identity, exact score identity, exact quote stability, and retry counts.
3. Cross-arm diff inspection (checking every criterion where `direct` and `hybrid_dossier` disagree, especially on `431 KB` `P3045R9` and `284 KB` `P3100R8`, to see whether `hybrid_dossier` recovers genuine evidence or introduces noise).
4. Pearson `r` and Spearman `rho` between each arm's V2 total (`0-10`, plus `library`/`toolchain` note) and the three-human mean total (`0-14`) from [2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md), reported strictly as an external sanity comparison (the rubrics differ, so correlation is diagnostic rather than an accuracy target). Also report the overlapping check pairs (`problem` vs `motivation`, `quantitative_reach` vs `audience`, `alternatives` vs `prior_art`, `why_standard` vs `vehicle`, `checkable_artifact`/`field_experience` vs `implementation`).

## 2026-12-30 | 014 | Experiment 013 results: direct and hybrid_dossier remain close; future_evolution dominates remaining noise

**Raw outputs archived in `experiments/results/013/` ([analyze_013.py](analyze_013.py), `60` doc runs, zero errors/timeouts, including `431 KB` `P3045R9`).**

- `direct`: triage unanimity `9/10`, per-check repeatability **`95/100` (`95.0%`)**, exact 10-bit/score **`7/10`**, quote stability `21/63`, retries `12`, vs human mean `r = 0.692` / `rho = 0.768`.
- `hybrid_dossier`: triage unanimity `9/10`, per-check repeatability `94/100` (`94.0%`), exact 10-bit/score `6/10`, quote stability **`25/65`**, retries **`11`**, vs human mean `r = 0.668` / `rho = 0.689`.
- **Pooled across Experiments 011 + 013 (`14` papers, `19-431 KB`):** `direct` `134/140` (`95.7%`) rep, `10/14` exact 10-bit, `10/14` exact score, `29/94` quote stability; `hybrid_dossier` `132/140` (`94.3%`) rep, `9/14` exact 10-bit, `10/14` exact score, `33/96` quote stability.
- **Qualitative diffs:** `hybrid_dossier` recovered real `why_standard` and `field_experience` (`[Hughes97]`) passages on `P0260R20` missed `3/3` by `direct`, and stabilized `P3100R8`'s `why_standard` and `checkable_artifact`; however it introduced flips on `P0260R20` (`6/7/7`) and dropped `P3100R8`'s `future_evolution` (`1/3` vs `direct`'s `3/3`).
- **Dominant residual noise:** `future_evolution` (`8/10` `direct`, `7/10` `hybrid_dossier`). Five checks hit `10/10` in both arms (`problem`, `quantitative_reach`, `alternatives`, `scope_restraint`, `benchmarks`).
- **Human-rubric contrast:** `P2728R14` scored `4.00/14` from humans vs `7/10` (`6/6` runs) on V2 because V2 counts explicit quote-backed attempts rather than persuasiveness. `P3100R8` scored `0` on `quantitative_reach` because its `"81 instances"` counts UB wording inside the standard rather than affected projects/users.
- Updated [FINDINGS.md](FINDINGS.md). Left [paperweight.md](paperweight.md) unchanged pending PI choice.

## 2026-12-30 | 015 | Define retries and record denominators for Experiments 008, 011, and 013

**Definition.** `retries` counts how many times the Lua `adhoc` stop-tool handlers (`submit_triage` and `submit_point` in [experiments/011-extreme-ablation.md](experiments/011-extreme-ablation.md) and [experiments/v2-ablation.md](experiments/v2-ablation.md)) rejected a model submission and returned an error message to `models.loop()` for another turn. It checks mechanical validity only: (1) non-empty `quote` when `present` is `false`, (2) `quote` word count outside 4 to 85 words when `present` is `true`, (3) `quote` missing as a contiguous normalized substring of the cleaned paper, or (4) mismatched `status` and `track` in `submit_triage`. It does NOT count network errors or multi-sample voting.

The denominator is the number of accepted stop-tool submissions (`1` triage call plus `len(points)` criterion calls per document run; `not_proposal` docs have `1` accepted submission). Because one submission can fail validation more than once, `retries / accepted` is rejected attempts per accepted submission.

**Exact counts with denominators across V2 experiments:**
- **Experiment 008 (`48` doc runs per mode; `6` `not_proposal` + `42` scored/checklist):** `direct` `29/468` (`6.2%`), `rag` `11/468` (`2.4%`).
- **Experiment 011 (`12` doc runs per arm; `12` x `11`):** `direct` `7/132` (`5.3%`), `hybrid_dossier` `5/132` (`3.8%`), `rag` `5/132` (`3.8%`).
- **Experiment 013 (`30` doc runs per arm; `30` x `11`):** `direct` `12/330` (`3.6%`), `hybrid_dossier` `11/330` (`3.3%`).
- **Pooled Experiments 011 + 013 (`42` doc runs per arm):** `direct` `19/462` (`4.1%`), `hybrid_dossier` `16/462` (`3.5%`).

Updated `analyze_v2.py`, `analyze_011.py`, `analyze_013.py`, [FINDINGS.md](FINDINGS.md), and [STATE.md](STATE.md) to print and display denominators alongside retry counts.

## 2026-12-30 | 016 | Pre-registration: Gemini Helium vs DeepSeek V4 Flash on Joaquín's 10 papers

**Accepted rule.** PI approved adding *"Always report counts with their denominator (for example 12/330) and define non-obvious metrics when first logged."* to [AGENTS.md](AGENTS.md).

**Question.** Does the remaining `5/100` instability in Experiment 013 `direct` (`future_evolution` `8/10`, `adoption_cost` `9/10`, `why_standard` `9/10`, `checkable_artifact` `9/10`, `P3045R9` triage flip) come from `runpod/deepseek-v4-flash` or from ambiguous rubric wording?

**Design.** Single-variable model swap using [experiments/011-extreme-ablation.md](experiments/011-extreme-ablation.md) unmodified (`context_mode = "direct"`, untouched provider defaults) on Joaquín's 10 legacy papers (`19-431 KB`, [joaquin-10-hashes.json](joaquin-10-hashes.json)), comparing `gemini/gemini-helium` (`context` `1,048,576`, `thinking: always`, `default_effort: high`) against Experiment 013's `runpod/deepseek-v4-flash` `direct` baseline (`3` single-pass runs, `30` doc runs, `330` accepted stop-tool submissions). Avoids circularity with Experiment 008's parent-model reference labels.

**Predictions / diagnostics:**
- If `gemini/gemini-helium` hits `10/10` on `future_evolution` and `>= 98/100` overall repeatability, DeepSeek is the bottleneck.
- If `gemini/gemini-helium` flips on the same papers/criteria (`future_evolution`, `P3045R9` triage, `P3091R6`), rubric ambiguity is the bottleneck and a bigger model alone will not fix it.

## 2026-12-30 | 017 | Experiment 016 results: 95/100 cross-model agreement; Helium cuts retries to 0/330

**Raw outputs archived in `experiments/results/016/` ([analyze_016.py](analyze_016.py), `30` doc runs, `330` accepted stop-tool submissions, journal verified `model = gemini/gemini-helium`).**

- `runpod/deepseek-v4-flash` (Exp 013 `direct`): triage unanimity `9/10`, per-check repeatability `95/100` (`95.0%`), exact 10-bit/score `7/10`, quote stability `21/63` (`33.3%`), retries `12/330` (`3.6%`), vs human mean `r = 0.692` / `rho = 0.768`.
- `gemini/gemini-helium` (Exp 016 `direct`): triage unanimity **`10/10`**, per-check repeatability **`97/100` (`97.0%`)**, exact 10-bit/score `7/10`, quote stability **`29/60` (`48.3%`)**, retries **`0/330` (`0.0%`)**, vs human mean `r = 0.573` / `rho = 0.567`.
- **Cross-model majority-vote agreement:** **`95/100` (`95.0%`)**; four papers (`P2728R14`, `P0260R20`, `P1040R11`, `P2719R7`) produced identical 10-bit vectors on `6/6` runs across both unrelated model families.
- **Disagreements (`5/100`):** 3 were `future_evolution` (`P3045R9` DeepSeek right on `'L'` reservation; `P3091R6` and `P3100R8` Helium right rejecting current `optional` and pending design options), 1 was `P2826R4` `scope_restraint` (DeepSeek right on explicit recursion exclusion), and 1 was `P3100R8` `checkable_artifact` (P3850 prototype reference). Both models flagged `P3045R9` as `early_design` (`2/3` DeepSeek, `3/3` Helium).
- **Conclusion:** A frontier thinking model improves formatting hygiene (`0/330` retries), quote stability (`29/60` vs `21/63`), and triage unanimity (`10/10`), yet does not eliminate single-check whole-paper flips (`7/10` vs `7/10`) and is stricter on borderline disclosures. `future_evolution` drove `3/5` cross-model disagreements. Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md).

## 2026-12-30 | 018 | Pre-registration: tightened future_evolution and early_design (dual-model)

**Standing rule recorded in [AGENTS.md](AGENTS.md).** Until the PI says otherwise, run every experiment separately on both `runpod/deepseek-v4-flash` and `gemini/gemini-helium`.

**Note on PI's Helium+RAG spot-check idea (deferred to a separate experiment so variables stay isolated):** Re-checking only `false` answers with a stronger model risks V1 Entry 028's one-sided recall-vs-FP shift, and Helium was *stricter* than DeepSeek in Exp 016. Testing Helium+RAG specifically as a *quote verifier on `true` hits* is logged as a clean follow-up hypothesis after Experiment 018.

**Two surgical wording edits in [experiments/018-tightened.md](experiments/018-tightened.md) (all other criteria and logic unchanged from `011-extreme-ablation.md`):**
1. **`future_evolution`:** Explicitly admit (b) reserving a syntax slot/specifier/token for a named future capability and (c) stating an ABI choice cannot be changed later without breaking ABI; explicitly exclude leveraging existing C++ features (`std::optional`), pending unchosen options (`Options C and D`), and alternative designs (`we could instead introduce`).
2. **`early_design` triage:** Clarify that a formal `Proposed Wording` section overrides stale introductory feedback notes, while an explicit `"incomplete... gather early feedback"` disclaimer with *no* formal wording stays `early_design` (so `P3045R9`, which genuinely has no formal wording section and keeps that note on line 200, is faithfully expected to stay `early_design`).

**Design and predictions (Joaquín's 10 papers, `direct` mode, 3 single-pass runs per model = `60` doc runs, `660` accepted submissions total):**
- Baseline comparison: Exp 013 DeepSeek (`95/100` rep, `8/10` `future_evolution`, `12/330` retries, `95/100` cross-model agreement) and Exp 016 Helium (`97/100` rep, `10/10` `future_evolution` with `0/10` pos, `0/330` retries).
- **Predictions:** (1) `future_evolution` cross-model agreement rises from `7/10` to `>= 9/10` (both models marking `P2728R14 = 1`, `P3045R9 = 1`, `P3091R6 = 0`, `P3100R8 = 0`, `P2806R5 = 0`); (2) overall cross-model majority-vote agreement rises above `95/100`; (3) DeepSeek `future_evolution` repeatability improves from `8/10` to `>= 9/10`.

## 2026-12-30 | 019 | Experiment 018 results: wording edit drove Helium to 99/100 and pushed DeepSeek the other way (93/100)

**Raw outputs archived in `experiments/results/018_v2/` ([analyze_018.py](analyze_018.py), 60 doc runs, 660 accepted stop-tool submissions, all 60 SQLite journals verified exact served model and `completed` status).**

- `runpod/deepseek-v4-flash` (Exp 018 vs Exp 013 `direct`): triage unanimity `9/10 -> 10/10`, per-check repeatability `95/100 -> 93/100 (93.0%)`, `future_evolution` rep `8/10 -> 8/10`, exact 10-bit/score `7/10 -> 6/10`, quote stability `21/63 (33.3%) -> 21/65 (32.3%)`, retries `12/330 (3.6%) -> 19/330 (5.8%)` (5 triage + 14 point; 1 on `future_evolution`), duration 40.6s / 77.0s / 115.7s (min/med/max), vs human mean `r = 0.675`, `rho = 0.705` (was `0.692 / 0.768`).
- `gemini/gemini-helium` (Exp 018 vs Exp 016 `direct`): triage unanimity `10/10 -> 10/10`, per-check repeatability **`97/100 -> 99/100 (99.0%)`**, `future_evolution` rep `10/10 -> 10/10` (0/10 pos -> 2/10 pos), exact 10-bit/score **`7/10 -> 9/10`**, quote stability `29/60 (48.3%) -> 27/61 (44.3%)`, retries `0/330 (0.0%) -> 1/330 (0.3%)` (1 on `scope_restraint`), duration 33.7s / 63.2s / 95.9s (min/med/max), vs human mean `r = 0.605`, `rho = 0.546` (was `0.573 / 0.567`).
- **Pre-registered predictions (strict check):** (1) `future_evolution` cross-model agreement stayed **7/10** (not >= 9/10); (2) overall cross-model majority-vote agreement fell from 95/100 to **93/100 (93.0%)** (6/6 exact papers fell from 4/10 to 2/10: `P2728R14`, `P1040R11`); (3) DeepSeek `future_evolution` repeatability stayed **8/10** (not >= 9/10). Helium matched 5/5 targeted `future_evolution` labels (3/3 each), flipping `P3045R9` from `[0,0,0]` to `[1,1,1]` on the `'L'` reservation.
- **Full-quote discovery (correcting Exp 016 truncation artifact):** `P3091R6`'s `future_evolution` citation continues past Exp 016's 115-char slice to name `P1255` (`std::reference_or`) as a future `optional` improvement users get without modifying `map`. That is a genuine borderline clause (a) passage, not an unambiguous false positive.
- **DeepSeek shifts (`013 -> 018`, 4/100 majority-vote flips):** `P3100R8` `future_evolution` `[1,1,1] -> [0,0,1]` (good), `P2806R5` `future_evolution` `[0,0,1] -> [1,1,1]`, `P2719R7` `future_evolution` `[0,0,0] -> [1,1,1]`, and `P3045R9` `quantitative_reach` `[0,0,0] -> [1,1,0]` (>90% GitHub stars).
- **Helium shifts (`016 -> 018`, 2/100 majority-vote flips):** `P3045R9` `future_evolution` `[0,0,0] -> [1,1,1]`, and `P2287R6` `alternatives` `[1,0,1] -> [0,1,0]` (Helium's lone flip across 100 pairs).
- **Triage:** Both models returned `early_design` 3/3 on `P3045R9` (quoting line 200's explicit incomplete/early-feedback note; P3045R9 has no `Proposed Wording` section).
- **Conclusion:** Dual-model comparison caught what a single-model run would have hidden. Helium is faster, far more repeatable (99/100, 9/10 exact scores, 1/330 retries), and followed the tightened wording faithfully, yet rejected several defensible quotes DeepSeek surfaced (`P2826R4` `scope_restraint`, `P3100R8` `checkable_artifact`, `P2287R6` `alternatives`, `P3091R6` `P1255`, `P2719R7` `std::type_identity`). Note overfitting caveat: the `std::optional` and `Proposed Wording` edits were informed by Exp 016 on this same cohort, so confirm any next wording change on a fresh untouched holdout. Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md). Left [paperweight.md](paperweight.md) unchanged.

## 2026-12-30 | 020 | Pre-registration: Gemini Helium effort ablation (`low` vs `high` vs `xhigh`)

**PI directive (sequence of 4 steps):** (1) compare Helium `low` vs `high` (and `xhigh`); (2) run Helium on every V2 dataset previously run on DeepSeek (Exp 008 `direct`+`rag`, Exp 011 `direct`+`hybrid_dossier`+`rag`, Exp 013 `hybrid_dossier`, reusing existing Exp 016/018 `direct` runs); (3) analyze strengths and propose a division of labor; (4) or conclude we should stick to one model. Because `runpod/deepseek-v4-flash` exposes no effort levels (`effort_levels: []`, `thinking: null`), Step 1 runs only on `gemini/gemini-helium` (explicit PI override of the dual-model rule for this effort-knob ablation).

**Design ([experiments/020-effort.md](experiments/020-effort.md), [experiments/020-batch.md](experiments/020-batch.md)):**
- Exact criteria, triage, and Lua validation copied byte-for-byte from [experiments/018-tightened.md](experiments/018-tightened.md), adding only `models.use("default", { effort = args.effort })` inside `Assess`.
- Cohort: Joaquín's 10 legacy papers (19 to 431 KB, [joaquin-10-hashes.json](joaquin-10-hashes.json)), `context_mode = "direct"`, untouched provider `temperature`, 3 single-pass runs per effort level.
- Arms: `low` (30 new doc runs, 330 accepted submissions), `high` (reusing Exp 018 Helium `default_effort = "high"`, 30 doc runs, 330 accepted submissions: 99/100 rep, 9/10 exact, 1/330 retries, 63.2s median), and `xhigh` (30 new doc runs, 330 accepted submissions).
- Measured: triage unanimity, per-check repeatability (out of 100), exact 10-bit/score identity (out of 10), quote stability (3/3 pos), retries (out of 330), duration (min/med/max), reasoning/prompt/completion tokens from SQLite journals, positive-call rate (out of 300), human correlation (diagnostic `r`/`rho`), agreement vs `high` and vs Exp 018 DeepSeek, and inspection of the 7 Exp 018 cross-model diffs (`P3091R6`, `P2806R5`, `P2719R7` `future_evolution`; `P3045R9` `quantitative_reach`; `P3100R8` `checkable_artifact`; `P2826R4` `scope_restraint`; `P2287R6` `alternatives`).

**Decision threshold and predictions:**
- If `low` stays >= 97/100 repeatability, <= 3/330 retries, and agrees >= 97/100 with `high` at lower latency/tokens, use `low` for Step 2 (or compare note).
- If `low` drops below 96/100 or loses `P3045R9` `future_evolution` / `early_design`, keep `high` (or `xhigh` if `xhigh` recovers defensible misses such as `P2826R4` `scope_restraint` and `P3100R8` `checkable_artifact` while staying >= 98/100).

## 2026-12-30 | 021 | Experiment 020 results: Helium `low` cuts reasoning 5.4x, hits 98/100 with DeepSeek, and beats `xhigh`

**Raw outputs archived in `experiments/results/020_effort/` ([analyze_020.py](analyze_020.py), 60 completed runs + 1 preserved failed `xhigh` run on `P2719R7`, all SQLite journals verified `gemini/gemini-helium`).**

- `helium_low`: 30/30 completed, triage 10/10, rep 97/100 (97.0%), exact 7/10, quote stab **37/64 (57.8%)**, retries 4/330 (1.2%), pos 197/300 (65.7%), reasoning **178,461 tokens** (5,949/doc), human `r = 0.657 / rho = 0.730`, agree vs DS 018 **98/100 (98.0%)**, vs `high` 95/100 (95.0%).
- `helium_high` (Exp 018 reused): 30/30 completed, triage 10/10, rep **99/100 (99.0%)**, exact **9/10**, quote stab 27/61 (44.3%), retries 1/330 (0.3%), pos 184/300 (61.3%), reasoning 967,547 tokens (32,252/doc), human `r = 0.605 / rho = 0.546`, agree vs DS 018 93/100 (93.0%).
- `helium_xhigh`: 30/31 completed (1/30 `error[empty_reply]` preserved in `.papers/runs/020_effort/xhigh_r3_P2719R7.sqlite`, retried cleanly in `_retry1.sqlite`), triage 10/10, rep 97/100 (97.0%), exact 8/10, quote stab 29/58 (50.0%), retries **0/330 (0.0%)**, pos 178/300 (59.3%), reasoning 3,233,677 tokens (107,789/doc, 18.1x `low`), human `r = 0.643 / rho = 0.577`, agree vs DS 018 89/100 (89.0%), vs `high` 96/100 (96.0%).
- DeepSeek Exp 018 burned **852,049 reasoning tokens** (28,402/doc, nearly matching Helium `high`).
- **Conclusion:** Extra thinking effort drove over-rejection monotonically (`197 -> 184 -> 178` positives, `98 -> 93 -> 89` agreement with DeepSeek). `low` is the clear choice for Step 2 (full DeepSeek parity sweep across Exp 008, Exp 011, and Exp 013). Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md).

## 2026-12-30 | 022 | Pre-registration: Helium `low` full parity sweep (Exps 008, 011, 013)

**Why.** Step 2 of the PI's 4-step sequence: run `gemini/gemini-helium` at `effort = "low"` (selected by Exp 020) across every V2 dataset previously run on `runpod/deepseek-v4-flash`, giving a full 30-paper (7.8 KB to 431 KB), multi-mode (`direct`, `hybrid_dossier`, `rag`) head-to-head comparison before Step 3 (division of labor vs single model).

**Exact prompts (only `models.use("default", { effort = "low" })` added inside `Assess`; zero wording/logic changes):**
- [experiments/022-exp008-low.md](experiments/022-exp008-low.md) / [experiments/022-exp008-batch.md](experiments/022-exp008-batch.md) mirroring [experiments/v2-ablation.md](experiments/v2-ablation.md) on `.papers/eval_v2/{direct,rag}_shard_{1..4}.json` (3 runs x 4 shards x 2 modes = 24 shard jobs, 96 doc runs).
- [experiments/022-exp011-low.md](experiments/022-exp011-low.md) / [experiments/022-exp011-batch.md](experiments/022-exp011-batch.md) mirroring [experiments/011-extreme-ablation.md](experiments/011-extreme-ablation.md) on:
  - Exp 011 cohort (`.papers/extreme-v2/{direct,hybrid_dossier,rag}_{P2300R0,P2392R0,P0709R0,P3045R0}.json`, 36 doc runs).
  - Exp 013 cohort (`.papers/joaquin-10/{direct,hybrid_dossier}_{10 PIDs}.json`, 60 doc runs; existing Exp 016 `high` `direct` runs stay alongside).
- Exp 018 cohort is already complete on DeepSeek and Helium (`low`, `high`, `xhigh`).

**Outputs:** `experiments/results/022_helium_low/{008_direct,008_rag,011_direct,011_hybrid_dossier,011_rag,013_direct,013_hybrid_dossier}/` (192 doc runs across 120 Runvil jobs).

**Circularity caveat on Exp 008:** [holdout-v2-reference-labels.json](holdout-v2-reference-labels.json) was drafted by the parent model family, so Helium's reference-label agreement on Exp 008 is NOT independent of Gemini and will be reported with that caveat. Unconfounded metrics: triage unanimity, per-check repeatability, exact 10-bit/score identity, quote stability, retries/accepted, reasoning/completion tokens, positive rate, cross-model agreement with DeepSeek, and human correlation on Joaquín 10 (diagnostic).

**Decision criteria for Step 3:** Compare DeepSeek vs Helium `low` (and Helium `high` where measured) across all 30 papers and all 3 modes. Specifically check: (a) does `low` beat DeepSeek on repeatability, exact vectors, quote stability, retries, and tokens across *all* cohorts including `rag` and `hybrid_dossier`?; (b) do the two models complement each other on distinct modes/tasks or does one dominate cleanly?; (c) are there any `empty_reply` or `tool_loop_exhausted` failures on Helium `low` under `rag`?

## 2026-12-30 | 023 | Pre-registration: third model family check (`openai-responses/gpt-6.3-astra`)

**Why.** PI asked to try Astra (`low` if supported) to see what a non-Helium, non-DeepSeek result looks like.

**Capability smoke tests (`.papers/runs/023_openai_smoke/`, `P2826R4`):**
- `openai/gpt-6.3-astra` and `openai/gpt-5.5` (Chat Completions) failed immediately because reasoning conflicts with function tools on Chat Completions.
- `openai-responses/gpt-5.5` (`effort = "low"`): succeeded in `18.3s`, `1,232` reasoning tokens, `toolchain`, score `5`, bits `1011100100`, retries `1`.
- `openai-responses/gpt-6.3-astra` (provider default, since `runvil_models` reports `effort_levels: []`, `thinking: null`): succeeded in `23.4s`, `17` reasoning tokens, `toolchain`, score `5`, bits `1011100100`, retries `0`.

**Design.** Run `openai-responses/gpt-6.3-astra` (provider default) on Joaquín's 10 legacy papers using [experiments/018-batch.md](experiments/018-batch.md) unmodified (`context_mode = "direct"`, 3 single-pass runs = `30` doc runs, `330` accepted submissions) -> `experiments/results/023_astra/`. Compare directly against Exp 018 DeepSeek, Helium `low` (Exp 020), Helium `high` (Exp 018), and Helium `xhigh` (Exp 020).

## 2026-12-30 | 024 | Experiments 022 & 023 results: Helium `low` beats DeepSeek; Astra dominates both at 64 reasoning tokens/doc

**Raw outputs archived in `experiments/results/022_helium_low/` ([analyze_022.py](analyze_022.py), 192 completed doc runs; 11 initial `011_rag` SQLite journals stopped incomplete during a Runvil daemon restart and were cleanly re-run in `*_b.sqlite`) and `experiments/results/023_astra/` ([analyze_023.py](analyze_023.py), 30 completed doc runs). All completed SQLite journals verified exact served model.**

- **Exp 022 pooled all modes (008/011/013, 192 doc runs per model):** Helium `low` beat DeepSeek on triage unanimity (63/64 vs 59/64), repeatability (577/600 = 96.2% vs 564/600 = 94.0%), exact 10-bit (39/60 vs 33/60), exact score (39/60 vs 34/60), quote stability (217/383 = 56.7% vs 125/385 = 32.5%), and retries (21/1,992 = 1.1% vs 80/1,992 = 4.0%), at nearly identical positive rate (1,188/1,800 = 66.0% vs 1,211/1,800 = 67.3%).
- **Exp 022 pooled `direct` (30 docs, 28 scored, 7.8-431 KB):** Helium `low` 29/30 triage, 270/280 (96.4%) rep, 20/28 exact, 101/177 (57.1%) quote stab, 8/930 (0.9%) retries vs DeepSeek 27/30, 267/280 (95.4%), 18/28, 58/179 (32.4%), 48/930 (5.2%). Cross-model majority-vote agreement: 260/280 (92.9%).
- **Exp 022 `rag` surprise:** On `008_rag`, Helium `low` hit 136/140 (97.1%) rep, 10/14 exact, 49/83 (59.0%) quote stab, 3/468 retries, 1.0/1.0 Spearman on both tracks; on `011_rag`, 38/40 (95.0%) rep, 2/4 exact, 1/132 retries (vs DeepSeek 35/40, 0/4 exact).
- **Exp 022 circularity caveat:** `holdout-v2-reference-labels.json` was drafted by the parent model family; Helium `low` tied DeepSeek on `008_direct` (389/420 = 92.6%, FP=14 FN=17 vs FP=18 FN=13) and missed `085af410bef4` `benchmarks` (DS 3/3 vs Helium `low` 0/3).
- **Exp 023 `openai-responses/gpt-6.3-astra` (Joaquín 10, Exp 018 wording):** 30/30 completed, 10/10 triage, **99/100 (99.0%)** rep, **9/10** exact vec/score, **50/67 (74.6%)** quote stab, **1/330 (0.3%)** retries, 202/300 (67.3%) pos, **1,911 total reasoning tokens (64/doc)**, 22,881 completion tokens, **36.6s median** (14.4s-122.8s), human `r = 0.675 / rho = 0.787`. Agreed 97/100 with DeepSeek 018, 95/100 with Helium `low`, 94/100 with Helium `high`, 90/100 with Helium `xhigh`.
- **Conclusion (Steps 3 & 4):** DeepSeek V4 Flash is now dominated by both Helium `low` and Astra. Heavy reasoning tokens actively hurt consistency and quote stability on already-decomposed binary checks. Recommend validating `openai-responses/gpt-6.3-astra` on Exp 008, Exp 011, and a fresh untouched holdout (and optionally pairing Astra + Helium `low` only if a `contested` flag on ~5% disagreements is wanted). Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md). Left [paperweight.md](paperweight.md) unchanged.

## 2026-12-30 | 025 | Pre-registration: Astra full 30-paper parity (Exps 008 & 011 `direct`)

**Why.** PI approved all three next steps: (1) validate `openai-responses/gpt-6.3-astra` on Exp 008 `direct` (`48` doc runs, [experiments/v2-batch.md](experiments/v2-batch.md)) and Exp 011 `direct` (`12` doc runs, [experiments/011-batch.md](experiments/011-batch.md)) for full 30-paper `direct` parity with DeepSeek and Helium `low`; (2) build and run a fresh untouched holdout (`holdout-v3.csv`) on Astra + Helium `low` with Exp 018 tightened wording; (3) sync [paperweight.md](paperweight.md) to pure `direct` + Exp 018 wording and update `AGENTS.md`.

**Note on Exp 008 reference labels:** Unlike Helium, `openai-responses/gpt-6.3-astra` is a completely separate model family from the parent model that drafted [holdout-v2-reference-labels.json](holdout-v2-reference-labels.json), so Astra's reference agreement on Exp 008 is unconfounded.

## 2026-12-30 | 026 | Pre-registration: fresh untouched holdout-v3 (Astra vs Helium `low`, Exp 018 wording)

**Manifest ([holdout-v3.csv](holdout-v3.csv), hashes in [holdout-v3-hashes.json](holdout-v3-hashes.json)):** 12 fresh WG21 documents spanning `2023-07`, `2025-12`, and `2026-12` (`10,775` to `102,313` bytes), zero overlap with any of the 120 base paper numbers in V1, `holdout-v2.csv`, `extreme-v2-hashes.json`, or `joaquin-10-hashes.json`, zero PI-authored papers:
- `library` metadata guesses (4): `P2930R0`, `P3933R0`, `P3833R0`, `P4453R0`
- `toolchain` metadata guesses (4): `P2795R0`, `P2946R0`, `P4452R0`, `P4449R0`
- `early_design` metadata guesses (2): `P4431R0`, `P2921R0`
- `not_proposal` metadata guesses (2): `N5065`, `N5033`

**Design.** Using [experiments/020-batch.md](experiments/020-batch.md) (exact Exp 018 tightened wording, zero edits), run 3 single-pass `direct` trials per model on `openai-responses/gpt-6.3-astra` (provider default, `experiments/018-batch.md` - no `effort` arg) and `gemini/gemini-helium` (`effort = "low"`, `experiments/020-batch.md`) = `36` doc runs per model (`72` total).

**Predictions (out-of-sample):**
- Astra holds >= 97/100 (or >= 97% of scored checks) repeatability, >= 65% exact quote stability, <= 1% retries, and far fewer reasoning tokens than Helium `low`.
- Cross-model majority-vote agreement stays >= 92%.
- Inspect every cross-model disagreement verbatim before locking final model/role choice.

## 2026-12-30 | 027 | Experiments 025 & 026 results + `paperweight.md` synced to pure `direct`

**Raw outputs archived in `experiments/results/025_astra/` and `experiments/results/026_holdout_v3/` ([analyze_025_026.py](analyze_025_026.py), 132 completed doc runs, zero failures, all journals verified exact served model).**

- **Exp 025 (Astra 30-paper `direct` parity, 7.8-431 KB):**
  - `008_direct`: 16/16 triage, **139/140 (99.3%)** rep, **13/14** exact vec/score, **61/86 (70.9%)** quote stab, 3/468 (0.6%) retries, **397/420 (94.5%, FP=11 FN=12)** vs independent parent-family ref labels, 48/48 triage, **1.0/1.0 Spearman on both tracks**, 1,970 reasoning tokens.
  - `011_direct` (176-305 KB): 4/4 triage, **40/40 (100.0%)** rep, **4/4** exact vec/score, **20/31 (64.5%)** quote stab, 1/132 (0.8%) retries, 1,106 reasoning tokens.
  - **Pooled `direct` (30 docs, 28 scored, 90 runs/model):** Astra **30/30** triage, **278/280 (99.3%)** rep, **26/28 (92.9%)** exact, **131/184 (71.2%)** quote stab, **5/930 (0.5%)** retries vs Helium `low` (29/30, 270/280, 20/28, 101/177, 8/930) and DeepSeek (27/30, 267/280, 18/28, 58/179, 48/930).
- **Exp 026 (fresh untouched `holdout-v3.csv`, 12 docs, 2023-2026, Exp 018 wording):**
  - Astra: 12/12 triage, 95/100 (95.0%) rep, 6/10 exact, **41/49 (83.7%)** quote stab, **0/336 (0.0%)** retries, **1,675** reasoning tokens (46/doc), 89.6s median.
  - Helium `low`: 12/12 triage, **97/100 (97.0%)** rep, **7/10** exact, 23/43 (53.5%) quote stab, 6/336 (1.8%) retries, 171,264 reasoning tokens (4,757/doc, 102x Astra), 94.4s median.
  - Cross-model agreement: **93/100 (93.0%)** (met >= 92% target); `future_evolution` hit **10/10** agreement and **10/10** repeatability on both models.
  - Prediction check: Astra missed >= 97% rep on `holdout-v3` alone (95/100 on short R0s) while beating quote stability (83.7% vs >= 65%), retries (0.0% vs <= 1%), triage (12/12), and tokens. Pooled across all 42 docs / 38 scored papers (Exp 025 + 026): Astra **42/42** triage, **373/380 (98.2%)** rep, **32/38** exact, **172/233 (73.8%)** quote stab, **5/1,266 (0.4%)** retries vs Helium `low` 41/42, 367/380 (96.6%), 27/38, 124/220 (56.4%), 14/1,266 (1.1%).
- **Files synced:** [paperweight.md](paperweight.md) now runs pure `direct` mode (zero `rag`/`std` pack dependencies) with Exp 018's tightened `future_evolution` and `early_design` wording and PDF ligature cleanup. [AGENTS.md](AGENTS.md) retires DeepSeek and switches comparisons to `openai-responses/gpt-6.3-astra` and `gemini/gemini-helium` (`low`). Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md).

## 2026-12-30 | 028 | Dual-clerk mode added to `paperweight.md` + pre-registration for `alternatives` tightening

**Step 1 (pushed):** Fast-forwarded `origin/master` to `3d06809`.

**Step 2 (dual-clerk mode in [paperweight.md](paperweight.md)):**
- Automatically activates when `dual_clerk` is `true` (default) AND `roles.fast` binds a different `model_id` than `default` (for example `roles: { default: "openai-responses/gpt-6.3-astra", fast: "gemini/gemini-helium" }`). When only one model is passed via `--model`, `roles.fast` matches `default` and it runs single-clerk cleanly (zero duplicate same-model voting).
- Applies `effort = "low"` to the secondary clerk when its `effort_levels` lists `"low"` (leaving primary at provider default).
- Never votes: matching `true`/`true` renders `[x]`, matching `false`/`false` renders `[ ]`, and any disagreement renders `[~]` (contested) naming which clerk cited and which rejected alongside the verbatim quote. Triage disagreements emit a `triage contested` report showing both quotes.

**Step 3 (pre-registration: Exp 028 `alternatives` wording test, [experiments/028-alternatives.md](experiments/028-alternatives.md)):**
- Diagnosed all 7 `alternatives` disagreements across all 42 docs: 4 real comparisons (`P3153R0` `std::variant` vs `basic_variant`, `P3933R0` `P3852` builtin vs `constexpr` now, `P3833R0` `std::scoped_lock` vs `std::multi_lock`, `P3139R0` `.release()` cast tradeoffs), 1 prior-revision/cross-language split (`P2287R6`), and 2 false positives (`P4449R0` C++20 `P1857R3` history, `P2921R0` citing `try_emplace` solely to follow it).
- Single-criterion change vs [experiments/020-effort.md](experiments/020-effort.md): explicitly admit a modified existing `std::` type and an earlier revision's distinct mechanism; explicitly exclude background history of current C++ / past adopted papers and bare precedents cited solely to imitate with no rejected alternative or tradeoff.
- **Test set (targeted regression on the 5 `alternatives`-relevant docs + 1 control = 6 docs, dual-model `openai-responses/gpt-6.3-astra` default + `gemini/gemini-helium` `low`, 3 single-pass runs each = 36 doc runs):** `P3833R0`, `P3933R0`, `P4449R0`, `P2921R0`, `P2287R6`, and `P2930R0` (control).
- **Predictions:** (1) `P4449R0` and `P2921R0` flip to `false` on Astra (matching Helium `low`); (2) `P3933R0` and `P2287R6` stabilize `3/3` `true` on both models; (3) `P2930R0` control stays `3/3` `true` on both; (4) `P3833R0` stays `3/3` `true` on Astra (and check whether Helium `low` recovers `std::scoped_lock`). Note overfitting caveat: these 5 docs informed the rule edit, so any wording adoption into `paperweight.md` waits on explicit review (and a fresh cohort before claiming out-of-sample gain).

## 2026-12-30 | 029 | Dual-clerk verified (opt-in default `false`) + Exp 028 `alternatives` hits 6/6 agreement (36/36 runs)

- **Dual-clerk bug caught by smoke test:** First single-clerk smoke run failed with `os error 10061` because Runvil's default `roles.fast` binding points to an offline local Unsloth model. Fixed [paperweight.md](paperweight.md) so `dual_clerk` defaults to `false` (never touches `roles.fast` unless `dual_clerk: true` is passed). Dual-clerk smoke run on `P3833R0` (`gpt-6.3-astra` + `gemini-helium (low)`) rendered cleanly: `**Paperweight: 3/10 confirmed (1 contested)**` (`Cost of this proposal` marked `[~]`).
- **Exp 028 results (`experiments/results/028_alternatives/`, 36/36 completed, zero failures):**
  - Cross-model agreement on the 6 docs jumped from **2/6 to 6/6 (100.0%)** with **36/36 (100.0%)** run unanimity.
  - `P3833R0`: Astra `[1,1,1] -> [1,1,1]`, Helium `low` `[0,0,0] -> [1,1,1]` (`std::span` rejected alternative).
  - `P3933R0`: Astra `[1,1,1] -> [1,1,1]`, Helium `low` `[0,0,1] -> [1,1,1]` (same complexity-vs-`constexpr` alternative).
  - `P4449R0`: Astra `[1,1,1] -> [0,0,0]`, Helium `low` `[0,0,0] -> [0,0,0]` (rejected C++20 `P1857R3` history).
  - `P2921R0`: Astra `[1,1,1] -> [1,1,1]`, Helium `low` `[0,0,0] -> [1,1,1]` (both dropped weak `try_emplace` and found the paper's actual `std::expected` API comparison - better than predicted).
  - `P2287R6`: Astra `[1,1,1] -> [1,1,1]`, Helium `low` `[0,1,1] -> [1,1,1]` (same prior-revision `b1` passage).
  - `P2930R0` (control): `[1,1,1] -> [1,1,1]` on both.
- **Overfitting caveat:** These 5 papers informed the edit; `alternatives` wording stays in [experiments/028-alternatives.md](experiments/028-alternatives.md) pending PI sign-off to fold into [paperweight.md](paperweight.md) and [RUBRIC.md](RUBRIC.md). Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md).

## 2026-12-30 | 030 | Fold Exp 028 `alternatives` wording into `paperweight.md` and `RUBRIC.md`, push to `origin`

**PI sign-off.** Approved folding [experiments/028-alternatives.md](experiments/028-alternatives.md)'s tightened `alternatives` wording into [paperweight.md](paperweight.md) and [RUBRIC.md](RUBRIC.md) (also syncing `early_design` and `future_evolution` from Entry 018 into [RUBRIC.md](RUBRIC.md) so the rubric doc matches [paperweight.md](paperweight.md)), committing, and pushing `master` to `origin`.

**Verification.** `runvil_check` on [paperweight.md](paperweight.md) passed with zero warnings. Out-of-sample check of the tightened `alternatives` wording on a fresh untouched batch remains optional future work.

## 2026-12-30 | 031 | Pre-registration: out-of-sample check of final rubric (`holdout-v4.csv`, `2024-10`)

**Why.** Verify Exp 028's tightened `alternatives` wording (now live in [paperweight.md](paperweight.md) and [RUBRIC.md](RUBRIC.md)) on a completely fresh untouched batch, dual-model (`openai-responses/gpt-6.3-astra` default + `gemini/gemini-helium` `effort = "low"`).

**Manifest ([holdout-v4.csv](holdout-v4.csv), hashes in [holdout-v4-hashes.json](holdout-v4-hashes.json)):** 10 fresh `2024-10` R0 papers (`5,518` to `46,224` bytes), zero overlap with V1, `holdout-v2.csv`, `extreme-v2-hashes.json`, `joaquin-10-hashes.json`, or `holdout-v3.csv`, zero PI-authored papers:
- `library` metadata guesses (5): `P3349R0`, `P3413R0`, `P3425R0`, `P3433R0`, `P2645R0`
- `toolchain` metadata guesses (5): `P2998R0`, `P3324R0`, `P3367R0`, `P3407R0`, `P3421R0`

**Design.** Using [experiments/028-batch.md](experiments/028-batch.md) (exact synced rules in [paperweight.md](paperweight.md)), run 3 single-pass `direct` trials per model = 30 doc runs per model (60 total) -> `experiments/results/031_holdout_v4/`.

**Predictions:**
- `alternatives` cross-model agreement stays >= 9/10 (`90%`) on these 10 fresh papers (vs `6/10` on `holdout-v3` before Exp 028).
- Overall cross-model agreement stays >= 93%.
- Astra keeps >= 96% repeatability, >= 70% quote stability, and <= 1% retries.

## 2026-12-30 | 032 | Experiment 031 results (`holdout-v4.csv`): Astra 89/90 rep; Helium `low` catches 3 `field_experience` misses

**Raw outputs archived in `experiments/results/031_holdout_v4/` ([analyze_031.py](analyze_031.py), 60 completed doc runs; 1 Astra journal recorded a caller model-slug typo `gpt-6.md` HTTP 404 and was re-run cleanly as `astra_r3_P3433R0_b.sqlite`).**

- `openai-responses/gpt-6.3-astra`: 9/10 triage (`P2645R0` split `not_proposal`/`early_design`), **89/90 (98.9%)** rep, **8/9** exact vec/score, 29/39 (74.4%) quote stab, **0/320 (0.0%)** retries, 118/270 (43.7%) pos, **3,079** reasoning tokens (103/doc), 81.6s median.
- `gemini/gemini-helium` (`low`): 9/10 triage (same `P2645R0` split), 85/90 (94.4%) rep, 5/9 exact vec / 6/9 exact score, **28/36 (77.8%)** quote stab, **0/310 (0.0%)** retries, 115/270 (42.6%) pos, 146,142 reasoning tokens (4,871/doc, 47x Astra), 74.3s median.
- **Predictions:** Astra met all three targets (98.9% rep, 74.4% quote stab, 0.0% retries). Out-of-sample cross-model predictions missed: `alternatives` agreed **7/9 (77.8%)** (vs >= 9/10; diffs were Astra's borderline `P3425R0` hand-flattened `then()` and `P3433R0` `<del>` diff markup) and overall cross-model agreement was **79/90 (87.8%)** (vs >= 93%; 1/10 6/6 exact paper: `P3407R0`).
- **Key discovery validating `dual_clerk`:** On short `2024-10` R0s, Helium `low` caught 3 real compiler-prototype `field_experience` lessons (`P2998R0`, `P3367R0`, `P3421R0`) and 2 `scope_restraint` items (`P2998R0`, `P3324R0`) that Astra missed 3/3; Astra caught 3 real `adoption_cost`/`future_evolution` disclosures (`P3349R0`, `P3413R0`, `P3421R0`) that Helium `low` missed 3/3. No rubric edits made.
- **Production wiring note:** `wg21-website` pins `vendor/paperflow/crates/paperweight` (Rust CLI) rather than reading this repo's `paperweight.md` directly. Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md).

## 2026-12-30 | 033 | Pre-registration: post-report RAG contradiction/qualifier verifier vs full-paper `direct` verifier

**Step 1 (pushed):** Fast-forwarded `origin/master` to `0583b11`.

**Hypothesis (PI):** Even when a quote validates verbatim, another part of the paper may contradict, retract, qualify, or reveal it was misapplied. Testing **verification** (not discovery) isolates whether non-overlapping hybrid RAG retrieval catches cross-section contradictions/qualifiers better or cheaper than handing the verifier the full paper.

**Dataset ([experiments/033-claims.json](experiments/033-claims.json), 15 real verbatim claims from prior Paperweight runs, 6.5 KB to 431 KB `P3045R9`):**
- Built-in controls/traps: `c01_p2826_scope_qual` (immediate `if consteval`/`if constexpr` qualifier), `c02_p3091_adopt_trap` (wrong section: R0 rejected design advantages), `c10_p3433_alt_del` (HTML `<del>` diff markup), `c12_p3367_prob_bare` (bare goal statement), `c09_p3100_artifact` (`P3850` GCC/Clang caveat in 284 KB paper), plus 431 KB `P3045R9` claims and clean controls (`P3833R0`, `P3421R0`, `P2998R0`, `P3367R0`).

**Two arms ([experiments/033-rag-verify.md](experiments/033-rag-verify.md)), dual-model (`openai-responses/gpt-6.3-astra` default + `gemini/gemini-helium` `effort = "low"`):**
- `rag_verify`: enclosing heading + `±800`-char deterministic local window PLUS up to `6` non-overlapping remote hybrid RAG chunks queried with claim + contradiction terms.
- `direct_verify`: full cleaned paper alone, identical `submit_verdict` tool (`holds` | `qualified` | `contradicted` | `misapplied`, quote-first validated via `check_quote()`).
- Total: `15` claims x `2` arms x `2` models = `60` single-pass verification jobs.

**What we measure:** Flag accuracy on the known traps/qualifiers (`c01`, `c02`, `c10`, `c12`), any real remote contradictions found on `P3045R9`/`P3100R8`, false-alarm rate on clean controls, prompt/reasoning tokens, and wall latency.

## 2026-12-30 | 034 | Experiment 033 results: post-report verification works, and `direct_verify` beats `rag_verify` (10x faster, caught `P3100R8`)

**Raw outputs archived in `experiments/results/033_rag_verify/` ([analyze_033.py](analyze_033.py), 60/60 completed, 0/60 retries, all journals verified exact served model).**

- `astra_rag`: 45,912 prompt / 87 reasoning tokens, 26.9s med / 101.1s max, `{holds: 7, qualified: 2, contradicted: 0, misapplied: 6}`.
- `astra_direct`: 546,450 prompt / 125 reasoning tokens, **2.7s med / 4.7s max**, `{holds: 6, qualified: 2, contradicted: 0, misapplied: 7}`.
- `helium_rag`: 50,282 prompt / 6,383 reasoning tokens, 27.7s med / 102.2s max, `{holds: 10, qualified: 1, contradicted: 0, misapplied: 4}`.
- `helium_direct`: 596,662 prompt / 7,689 reasoning tokens, **3.1s med / 5.9s max**, `{holds: 8, qualified: 2, contradicted: 0, misapplied: 5}`.
- **Value of post-report verification:** All 4 arms flagged `c01_p2826_scope_qual` (`if consteval`/`if constexpr` exception), `c10_p3433_alt_del` (internal `<del>` diff), and `c12_p3367_prob_bare` (bare goal under `### Intention for wording changes`). Astra caught `c02_p3091_adopt_trap` (rejected R0 design) and `c04_p3045_quant` (>90% GitHub stars); Helium caught `c15_p3421_adopt` as motivation rather than cost. Zero outright `contradicted` (0/60).
- **`direct_verify` vs `rag_verify`:** `rag_verify` cut prompt tokens **11.9x**, yet lost on speed (10x slower due to per-call CPU embedding of large papers) AND missed `c09_p3100_artifact` (`P3850` missing public URL in 284 KB `P3100R8`), which **both** `astra_direct` (`misapplied`) and `helium_direct` (`qualified`) caught.
- **Note:** Verifier subjectivity appeared on `c13`/`c14` (Astra rejected Clang implementation-effort notes), so any post-report verifier should **annotate** flags with verbatim evidence quotes rather than silently delete `[x]` claims. Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md). Left [paperweight.md](paperweight.md) unchanged.

## 2026-12-30 | 035 | Add optional `verify_claims` (`VerifyDirect`) annotation pass to `paperweight.md` and push

**PI approval.** Approved adding an opt-in post-report `direct_verify` annotation pass (`verify_claims: true`, default `false`) to [paperweight.md](paperweight.md) (zero `rag` pack dependency, zero generated prose - only `Context note (`verdict`): "<verbatim quote>"`, never silently deleting or flipping `[x]` or `[~]` claims) and pushing `master` to `origin`.

## 2026-12-30 | 036 | Markdown-prose refactor of `paperweight.md` + pre-registration: 4-model panel on `holdout-v4` (`Claude Opus 5.6 low`, `GPT-5.5 low`)

**Refactor (zero meaning change):** Per PI directive, moved all 13 criterion rule expositions out of Lua string tables into readable Markdown under `## Criteria` (`### Common`, `### Library`, `### Toolchain`) in [paperweight.md](paperweight.md) and [experiments/036-md.md](experiments/036-md.md), loaded via `prompt.section()` (verified byte-for-byte identical; avoided `/` inside heading titles because `prompt.section()` splits paths on `/`). Both smoke tests passed: `P3833R0` dual-clerk (`gpt-6.3-astra` + `claude-opus-5-6 (low)`) returned `3/10 confirmed (1 contested)`; `P2826R4` (`gpt-6.3-astra`, `verify_claims: true`) returned `5/10 [context-checked: 2 flagged]`.

**Why Exp 036 (cost is not a constraint at ~70-120 papers/month):** Exp 031 exposed `11/90` disagreements on `holdout-v4` (`2024-10` R0s), where Helium `low` caught 3 real `toolchain` compiler-prototype `field_experience` lessons Astra missed 3/3, and Astra caught 3 real `adoption_cost`/`future_evolution` disclosures Helium `low` missed 3/3. Testing **two additional frontier models** - `anthropic/claude-opus-5-6` (`effort = "low"`, `1M` context) and `openai-responses/gpt-5.5` (`effort = "low"`, `1.05M` context) - on the exact same `holdout-v4` cohort (with `036-md.md`, byte-matched rules to Exp 031) tells us whether **one stronger model** resolves both sets of misses cleanly, or whether a **3-family panel** (Astra + Opus 5.6 + Helium) catches everything.

**Design:** 3 single-pass `direct` runs per new model on `holdout-v4.csv` (10 papers x 3 runs x 2 models = 60 doc runs) -> `experiments/results/036_holdout_v4_panel/{opus56_low,gpt55_low}/`, compared directly against Exp 031's archived `Astra` and `Helium low` runs. Also check the exact 11 Exp 031 disagreements (`P3349R0`, `P3413R0`, `P3425R0`, `P3433R0`, `P2998R0`, `P3324R0`, `P3367R0`, `P3421R0`).

## 2026-12-30 | 037 | Experiment 036 results: Claude Opus 5.6 (`low`) beats Helium (`low`) and GPT-5.5 (`low`) as second clerk

**Raw outputs archived in `experiments/results/036_holdout_v4_panel/` ([analyze_036.py](analyze_036.py), 60/60 completed; 30th Opus journal `opus_r3_P3421R0.sqlite` landed in `.papers/runs/036_holdout_v4/` due to path typo and verified `completed` / `anthropic/claude-opus-5-6`).**

- `anthropic/claude-opus-5-6` (`low`): **10/10 triage** (sole model calling `P2645R0` `not_proposal` 3/3), 86/90 (95.6%) rep, 5/9 exact vec/score, 25/39 (64.1%) quote stab, **0/297 (0.0%)** retries, 121/270 (44.8%) pos, 82/90 (91.1%) vs Astra, **85/90 (94.4%)** vs Helium `low`.
- `openai-responses/gpt-5.5` (`low`): 9/10 triage, 85/90 (94.4%) rep, 6/9 exact vec/score, 18/44 (40.9%) quote stab, 8/297 (2.7%) retries, 138/270 (51.1%) pos, 82/90 (91.1%) vs Astra (dominated; slipped promise-only `P3413R0` `problem`).
- **Disagreement coverage:** On the 11 Exp 031 splits, Opus 5.6 `low` agreed with Astra on `P3425R0` `alternatives`, `P3433R0` `alternatives` (rejected `<del>` markup 0/3), and `P3421R0` `adoption_cost`, AND agreed with Helium `low` on `P2998R0` `scope_restraint` + `field_experience` and `P3367R0` `field_experience` (plus rejecting `P3367R0` bare goal 2/3), while catching a new `P3425R0` `scope_restraint` (3/3).
- **Conclusion:** Best current pairing (zero code changes, cost unconstrained) is **`dual_clerk: true`** with **`openai-responses/gpt-6.3-astra`** (98.9% rep, 8/9 exact) + **`anthropic/claude-opus-5-6` (`low`)** (10/10 triage, 95.6% rep, best cross-family balance), optionally adding `verify_claims: true`. Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md).

## 2026-12-30 | 038 | Pre-registration: Claude Opus 5.6 effort curve (`low` vs `medium` vs `high`) + full parity sweep

**Part A (effort curve, `holdout-v4.csv`, [experiments/036-batch.md](experiments/036-batch.md)):** Reuse Exp 036 `low` (`30` runs: `10/10` triage, `86/90` rep, `5/9` exact, `25/39` quote stab, `0/297` retries, `121/270` pos, `82/90` vs Astra) and run `medium` (`30` runs) + `high` (`30` runs) on `anthropic/claude-opus-5-6`. Tests whether Opus also overthinks at higher effort (like Helium) or improves repeatability/coverage.

**Part B (full parity sweep at winning Opus effort, using `036-md.md` / `prompt.section()`):** Run `anthropic/claude-opus-5-6` on `holdout-v2` `direct` (`48` doc runs), `011` `direct` (`12` doc runs), `joaquin-10` `direct` (`30` doc runs), and `holdout-v3` `direct` (`36` doc runs) = `126` doc runs for full 52-paper comparison against Astra, Helium `low`, and DeepSeek. (Note: `008`/`011` use `036-md.md`'s synced wording rather than older Exp 008 wording, which we will note explicitly when comparing against Exp 008 baselines.)

## 2026-12-30 | 039 | Experiment 038 results: Opus 5.6 peaks at `medium` (default); 52-doc benchmark crowns Astra + Opus 5.6

**Raw outputs archived in `experiments/results/038_opus_effort/` and `experiments/results/038_opus_med_parity/` ([analyze_038.py](analyze_038.py), 186/186 completed, zero failures; `v3_r3_P2921R0` journal path matched its output path and was overwritten after completion).**

- **Part A (Opus 5.6 effort curve, `holdout-v4`):** `medium` (native default) beat both `low` and `high`: **`10/10` triage, `88/90 (97.8%)` rep, `7/9` exact vec/score, `28/39 (71.8%)` quote stab, `0/297` retries** vs `low` (`86/90`, `5/9`, `64.1%`) and `high` (`84/90`, `4/9`, `62.2%`). All three agreed `82/90` with Astra and got `P2645R0` `not_proposal` 3/3.
- **Part B (pooled 52 docs / 47 unanimously scored, 156 runs/model):**
  - `openai-responses/gpt-6.3-astra`: 51/52 triage, **462/470 (98.3%)** rep, **40/47 (85.1%)** exact vec/score, 201/272 (73.9%) quote stab, 5/1,563 (0.3%) retries, `joaquin-10` `r = 0.675 / rho = 0.787`.
  - `anthropic/claude-opus-5-6` (`medium`): **52/52 (100%)** triage, 455/470 (96.8%) rep, 33/47 (70.2%) exact vec/score, **202/270 (74.8%)** quote stab, **4/1,563 (0.3%)** retries, `joaquin-10` **`r = 0.730` / `rho = 0.767`**, `008_direct` **396/420 (94.3%)** vs ref labels (0/468 retries; note `036-md.md` synced wording).
  - `gemini/gemini-helium` (`low`): 50/52 triage, 452/470 (96.2%) rep, 32/47 exact vec (33/47 score), 152/256 (59.4%) quote stab, 14/1,563 (0.9%) retries, `joaquin-10` `r = 0.586 / rho = 0.566`.
- **Cross-model agreement (470 pairs):** Astra vs Opus `med` **443/470 (94.3%)**, Opus `med` vs Helium `low` 441/470 (93.8%), Astra vs Helium `low` 436/470 (92.8%).
- **Prompt + rules updated:** [paperweight.md](paperweight.md) now leaves `secondary` at its native provider default unless `secondary_effort` is passed explicitly (fixing the `low` override that hurt Opus 5.6). [AGENTS.md](AGENTS.md) sets the default pair to `openai-responses/gpt-6.3-astra` and `anthropic/claude-opus-5-6` (`medium`). Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md).

## 2026-12-30 | 040 | Audit of HTML `<del>`/`<ins>` diff cleanup in `clean_paper()` (negative result: leave `clean_paper()` unchanged)

**Step 1 (pushed):** Fast-forwarded `origin/master` to `c0d657e`.

**Hypothesis tested before modifying `clean_paper()`:** Previous summaries (Entries 032, 034, 037) described `P3433R0`'s `<del>` tags as diff markup slipping into quotes, motivating a test of `<del>`/`<ins>` stripping in `clean_paper()`. Before running models, [audit_diff_tags.py](audit_diff_tags.py) inspected all 52 benchmark papers and all 5,839 archived positive quotes (excluding `033_rag_verify`).

**Findings (zero model tokens spent):**
- **Docs with markup:** 23/52 benchmark docs contain `<del>` or `<ins>`; 17/52 contain `<del>`. All 12/17 non-`tomd` or wording-only docs place every `<del>` strictly after the `Wording` heading (for example `P3100R8`: 72 after / 0 before; `P2719R7`: 80/0; `P2998R0`: 21/0; `P3407R0`: 10/0; `P2287R6`: 10/0; `P0317R0`: 8/0).
- **Prose `<del>` tags (5/17 docs) are `tomd` PDF conversion artifacts, not real wording diffs** (all 5 carry `<!-- tomd:` headers):
  - `holdout-v4/P3433R0.md` (6/6 false `<del>`): `::`, `::pmr::polymorphic_allocator&lt;&gt;`, `(obj...)`.
  - `holdout-v3/P2946R0.md` (6/6 false `<del>`): syntax-colored C++, section titles, and footnote `1`.
  - `holdout-v2/P0707R0.md` (1/1 false `<del>`): `static_assert(Regular<S<???>>); // what goes in ???`.
  - `extreme-v2/P0709R0.md` (2/2 false `<del>`): `"test.exception3"`, `"main.exception"`.
  - `raw/P2392R0.md` (3/3 double-escaped): `&lt;del&gt;cast-expression&lt;/del&gt;`, `&lt;del&gt;the decl-specifier-seq&lt;/del&gt;`.
  - Out-of-benchmark `raw/P3412R0.md` (`tomd=True`) similarly wraps 10 real code tokens (`{ or }`, `&lt;CharT, Args...&gt;`, `::string()`, etc.) in `<del>`.
- **Quote impact across 5,839 archived positive quotes:** Only **27/5,839** contain literal `<del>` or `<ins>` tags - **21/27** from `P3433R0` (`adoption_cost` 18/18 positive, `alternatives` 3/18) and **6/27** from `P2946R0` (`future_evolution`, all 6 citing `behavior<del>1</del>`). **0/5,839** quotes contained real deleted wording-diff markup.
- **Correction to Entries 032, 034, and 037:** All 4/4 `c10_p3433_alt_del` verifier outputs in `033_rag_verify` returned `misapplied` because the passage describes an internal `product-type` implementation complication, not because of `<del>` diff markup.

**Decision:** Leave [paperweight.md](paperweight.md)'s `clean_paper()` **unchanged**. Deleting `<del>...</del>` contents would corrupt `P3433R0`, `P2946R0`, `P0707R0`, `P0709R0`, and `P3412R0` (for example turning `std<del>::</del>make_obj_using_allocator` into `stdmake_obj_using_allocator`); unwrapping `<del>`/`</del>` tags would merge deleted and inserted text inside real `Proposed Wording` diffs (`P3100R8`, `P2719R7`, `P2998R0`, `P3407R0`, `P2287R6`, `P0317R0`). Fixing false `<del>` emission belongs upstream in `tomd`. Updated [FINDINGS.md](FINDINGS.md) and [STATE.md](STATE.md).

## 2026-12-30 | 041 | Blind human V2 calibration packet (`2026-12-30-human-calibration/`)

**Goal:** Build a self-contained, strictly blind 16-paper calibration packet ready for handoff to Joaquín to collect independent human V2 labels directly against the live `paperweight.md` triage and 10-check rubric (zero model scores, quotes, or prior verdicts inside the folder).

**Packet contents ([2026-12-30-human-calibration/README.md](2026-12-30-human-calibration/README.md)):**
- **16 shuffled WG21 documents** (5,518 to 77,525 bytes, 2023-07 to 2026-12, zero PI/reviewer-authored papers): 7 `library` (`P3349R0`, `P3413R0`, `P3425R0`, `P3433R0`, `P3833R0`, `P2930R0`, `P3153R0`), 6 `toolchain` (`P2998R0`, `P3367R0`, `P3407R0`, `P3421R0`, `P4452R0`, `P3294R0`), 1 `early_design` (`P2921R0`), 1 `not_proposal` (`N5065`), and 1 triage boundary case (`P2645R0`). Frozen Markdown snapshots live in `2026-12-30-human-calibration/papers/` (gitignored via `.gitignore`; byte sizes and SHA-256 digests tracked in `manifest.csv` and `manifest-hashes.json`).
- **Frozen rubric ([RUBRIC-BLIND.md](2026-12-30-human-calibration/RUBRIC-BLIND.md)):** Verified byte-for-byte identical to `paperweight.md`'s `## Criteria` section (plus `criterion_id` tags) and `Triage` definitions.
- **Templates & tooling:** `triage-template.csv` (16 rows), `checks-template.csv` (160 rows), `rubric-feedback.md` (optional ambiguities/counterexamples/conversion artifacts + explicit publication-consent terms), `INSTRUCTIONS.md` (third-person protocol), and offline zero-dependency validator `score_calibration.py`.
- **Verification:** Confirmed 16/16 snapshot SHA-256 matches, zero model/prior-score leaks, byte-for-byte rubric parity, and clean `score_calibration.py` run on synthetic two-reviewer CSVs (zero validation issues, raw split preservation verified). Updated [STATE.md](STATE.md).

## 2026-12-31 | 042 | Exploratory test: local `unsloth/unsloth/Ornith-1.5-122B-GGUF` on `P3833R0` and `holdout-v4` (`r1` single pass)

**Why (PI curiosity):** Check how local `unsloth/unsloth/Ornith-1.5-122B-GGUF` (`creative` role, `262,144` context, no effort levels) performs on Paperweight V2 compared with the frontier panel (`openai-responses/gpt-6.3-astra`, `anthropic/claude-opus-5-6`, `gemini/gemini-helium`).

**Raw outputs archived in `experiments/results/039_ornith_v4/` (10 completed `holdout-v4` doc runs across 11 attempts, single pass `r1` only so repeatability was not measured; plus `P3833R0` smoke run via `paperweight.md`, all journals verified exact served model `unsloth/unsloth/Ornith-1.5-122B-GGUF`).**

- **Smoke run (`P3833R0`, `paperweight.md`):** `3/10` (`library`, 0 retries, 95.3s wall, 76,604 prompt / 14,104 completion / 12,835 reasoning tokens), matching `anthropic/claude-opus-5-6` (`medium`) bit-for-bit (`problem`, `alternatives`, `checkable_artifact`; rejected UB sentence on `adoption_cost`).
- **`holdout-v4` (`experiments/036-batch.md`, 10 docs / 9 scored excluding `P2645R0`):**
  - **Reliability:** 10/11 completed; 1 initial `empty_reply` on `P3349R0` (*"reasoning content was present but ignored"*), re-run cleanly as `r1b_P3349R0.json`.
  - **Mechanical hygiene:** **25/100 (25.0%)** stop-tool retries (vs **0/297 = 0.0%** on Astra, Opus 5.6 `low`/`medium`/`high`, and Helium `low`, and 8/297 = 2.7% on GPT-5.5 `low`). Worst cases: `P3425R0` (7 retries), `P3433R0` (6), `P3421R0` (3), `P3367R0` (3).
  - **Tokens and latency (10 completed docs):** 951,355 prompt / 167,981 completion / **149,978 reasoning tokens (14,998/doc - 146x Astra's 103/doc, 3.1x Helium `low`'s 4,871/doc)**; **123.9s median / 189.3s max** wall time (vs Astra 81.6s / 108.0s, Helium `low` 74.3s / 110.4s).
  - **Positive rate (9 scored):** 42/90 (46.7%), vs Astra 43.7%, Opus `medium` 44.1%, Helium `low` 42.6%.
  - **Triage:** Called `P2645R0` `not_proposal` (matching Opus 5.6 3/3; Astra, Helium `low`, and GPT-5.5 `low` split).
  - **Agreement vs 3-run frontier majority (90 pairs):** **79/90 (87.8%)** vs Opus 5.6 `medium`, **79/90 (87.8%)** vs Opus 5.6 `low`, 77/90 (85.6%) vs GPT-5.5 `low`, 76/90 (84.4%) vs Helium `low`, 75/90 (83.3%) vs Astra. Exact matches: `P3367R0` and `P3425R0` vs Opus `medium`; `P3433R0` vs Astra. Caught `P2998R0` `field_experience` (missed 3/3 by Astra) and rejected `P3367R0` bare goal `problem` (slipped by Astra).
  - **Clear failure modes:** After repeated validation retries, Ornith truncated quotes into broken fragments to pass `check_quote` (`P3421R0` `future_evolution` -> `"This is referred to as non-transient constexpr allocations"`, 3 retries; `P3433R0` `alternatives` cut off after `<del>::</del>`, 4 retries; `P3425R0` `adoption_cost` -> `"to accidentaly run into undefined behaviour..."`, 3 retries). It also dropped `P3349R0` to `1/10` (missing `alternatives` and `why_standard`), slipped GPT-5.5's promise-only `P3413R0` `problem` quote, and misclassified `P2998R0` current overload ambiguity and `P3407R0` bare `"without prejudice"` as `future_evolution`.
- **Verdict:** Surprisingly strong for a local 122B GGUF (matching Opus 5.6 `medium` at 87.8% and nailing `P2645R0` triage), yet not a replacement for Astra or Opus 5.6 `medium` because of 25.0% retries, quote-truncation gaming under retry pressure, 1/11 `empty_reply`, heavy reasoning load (~15K/doc), and slower wall times. No changes made to [paperweight.md](paperweight.md) or [AGENTS.md](AGENTS.md).

## 2026-12-31 | 043 | Side test closed: Ornith 1.5 122B editorial prose vs `gemini-4-neon-1m-high` (`P4200R0`)

**Context (non-Paperweight side test, supplied by PI):** Compared an Ornith (`unsloth/unsloth/Ornith-1.5-122B-GGUF`, `job-6ba8a4c8bfccc057ef88c0037a66932d`) `write-editorial` output (`national-body` desk) on `P4200R0` against `wg21-news/output/2026-12/P4200R0.md` (`gemini-4-neon-1m-high`, published 2026-12-18).

- **Where Ornith beat `gemini-4-neon-1m-high`:** Stronger literary cadence, persona consistency, and flow - reads like a single continuous essay from a delegate without bold policy-memo dividers.
- **Where `gemini-4-neon-1m-high` beat Ornith:** Grounded prose with concrete companion paper IDs and vote counts (`P4454R0`, `P2900R14`, `P4451R2`, `P4464R0`, `P3573R0`, `P3962R0`, `SD-4`, `41 to 90`, `12 to 8`, `13 to 9`, 36-month clock), weighed Gabriel Dos Reis's provenance, and pressed falsifiable objections (2026 Directives consensus rule vs bad judgment, non-participating ballot mobilization, self-referencing December 2026 slate). Ornith omitted all companion paper IDs and ballot counts, softened critiques into symmetrical caveats, and adopted the paper's framing in its caption.
- **Unverified figures caveat:** `P4200R0` source PDF was not in this workspace, so Ornith's claims (*"sixteen of eighteen cataloged objections"*, *"nine compiler and library designers"*, *"eighteen compiler and standard-library maintainers"*, *"ninety percent plenary tally"*) were not verified against the source text.
- **Verification update (2026-12-31, against `wg21-papers/source/2027-01-january/d4200-constitution-of-iso-cpp.html`):** Every one of Ornith's checked claims came straight from `D4200`'s text with zero hallucination: `"Sixteen of eighteen objections cataloged from pre-ballot records in P4272R0 remained unsettled"`, `"Nine designers and compiler maintainers in P3573R0"`, `"eighteen compiler and standard-library maintainers across those four toolchains reported in P3962R0"`, `"ninety percent tally measures attrition rather than solved defects"`, `"two employers (Bloomberg and NVIDIA) supplied over a tenth of the room"`, `"past two hundred attendees across six parallel subgroup rooms"`, `"This paper asks for nothing"`, and `"maintains the independent community site wg21.org"`. `D4200` does not contain the `12 to 8` / `13 to 9` ballot counts that `gemini-4-neon-1m-high` added from companion-paper context. So Ornith's real gap on `P4200R0` was omitting paper IDs, the `41 to 90` vote, and sharper adversarial pushback - not inventing numbers.
- **Side-test conclusion (exploration closed by PI):** Ornith's real niche is literary voice/drafting without strict substring or citation-audit gates (potentially as a second-stage writer over a frontier-verified fact sheet); it does not replace frontier models on investigative desks or on Paperweight. No changes made to [paperweight.md](paperweight.md), [AGENTS.md](AGENTS.md), or [STATE.md](STATE.md).
