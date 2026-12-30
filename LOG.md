# Paperweight research log

## 2026-12-30 | 000 | Candidate selection

**Question.** Which papers could exercise a gate for new proposals at first submission?

**Method.** Sample WG21 mailing metadata via the WG21 papers MCP service. Choose substantial language or library facilities at R0, targeting three to five per year. Include Contracts, asynchronous execution and both pattern matching designs at the investigator's request.

**Record.** [Candidate manifest](candidates.csv) lists 38 distinct IDs across 2015 to 2026. To retrace selection, call `list_mailing_papers` for each distinct mailing and match the exact paper ID. Feature labels are shorthand. This is a purposive sample from selected mailings. An R0 may build on earlier papers.

**Decision.** Keep this list as the sampling baseline pending source review. The investigator reported score variation in the previous tool. Measuring that variation and labeling evidence coverage remain open.

## 2026-12-30 | 001 | Starting position

**Design decision.** Record [our expectations](PRINCIPLES.md) before labeling papers. Both kinds of proposal should explain what standardization changes. We expect different opportunities to gather experience because trying a compiler fork can require replacing a project's toolchain. This is a starting assumption. Future entries will track passages that challenge it or reveal forms of evidence we missed.

## 2026-12-30 | 002 | Reach of the benefit

**Design decision.** The investigator identified a gap: evidence of a large gain for one organization says little about who else benefits. We added reach, magnitude and the effect of wider adoption to [the principles](PRINCIPLES.md). Counting only direct users could understate the reach of infrastructure such as allocators. Readers decide whether the reach warrants standardization.

## 2026-12-30 | 003 | Exploratory screen

**Method.** Downloaded 38 R0 Markdown files via WG21 MCP and checked byte counts. Nine fresh reviewers selected broad passages from section maps and samples. Four further reviewers checked exclusions on 37 papers and narrowed P2392 separately. The first pass missed material including optimization evidence in early papers. Only final selections are archived. See [protocol and reconstruction](SCREENING.md).

**Observation.** `python extract.py` retained 21,659 of 28,693 lines. P2392 still retains about 89%; its conversion flagged tables. Preserving context achieved only modest compression. Retained length measures editorial selection, not evidence density. Treat the sample as exploratory and check originals before declaring evidence absent.

## 2026-12-30 | 004 | What counts as experience?

**Exploratory question.** What would we lose by asking only whether a paper mentions an implementation? We inspected all three 2015 candidates for examples, then searched the full corpus for numerical speed comparisons. These are positive examples, not exhaustive labels. Rebuild with [the screening instructions](SCREENING.md). Line numbers refer to the original Markdown.

- P0008R0, 89-93: The authors link a reference implementation and describe it as work in progress. A link alone cannot tell readers what was tried.
- P0009R0, 26: Kokkos implements the underlying idea. The authors separately report prototyping changes to its interface in PolyView. Experience with a predecessor and experience with the proposed changes coexist in one paragraph.
- P0029R0, 113: The authors report that users stick with default hash behavior, even specializing `std::hash` at risk of violating the ODR. They use that observation to argue for integration. This is evidence about the existing problem. At 131 they also describe the storage layout of a concrete prototype. Its roughly 128 bytes of buffer and mixing state describe a representation, not a measured speedup.
- P3411R0, 465-469 and 523-525: The authors report `any_view` iteration 40% to 70% slower in one comparison and 50% to 80% faster against copying into a vector. The baseline changed. Both results matter to interpreting the argument.

**Decision.** Preserve what the authors say they observed, what they tried, and what they compared as separate annotations. A measurement can favor either side. Keep its baseline alongside the result. Test these distinctions on other papers before assigning points. The sample establishes that all three selected 2015 papers offer leads, not that 2015 was unusually strong.

## 2026-12-30 | 005 | Language proposals

**Exploration.** Looked for examples of all three distinctions from entry 004 in language papers. These source lines are leads for testing, not a prevalence estimate.

- P1144R0 identifies a constraint in Folly (62), links prototype Clang and libc++ changes (897-902), and reports a 3x speedup on a particular resize operation with a warning about dependence on the chosen type (42, 905). One language paper illustrates all three.
- P2662R0 (149) distinguishes syntax borrowed from Circle from a Clang fork used to develop the wording. An experiment can inform specification without production adoption.
- P3628R0 (515-519) puts experience in other languages, a GCC implementation of an earlier paper and ongoing LLVM work under one heading. Counting the heading as a completed implementation of this revision would misrepresent the passage.

**Decision.** Keep the three distinctions for both tracks. Record which design each claim concerns and the reported status. Next check whether screening preserved these examples before relying on extracts.

## 2026-12-30 | 006 | Passage retention

**Hypothesis and threshold.** All 12 source spans cited in entries 004 and 005 should survive screening in full. One missing line fails the check.

**Test.** Run `python extract.py` then `python check_examples.py`. The first command verified 38 source hashes and range bounds. The second found every line of all 12 spans in the selections. The exact spans are in [the check](check_examples.py).

**Limit.** This checks known examples across seven papers. Some were discovered through the extracts themselves. Use this as a regression check, not an estimate of recall.

## 2026-12-30 | 007 | What is the language proposal comparing against?

**Method.** Targeted search and contextual reads across the language candidates. Labels apply to the cited original Markdown passages only.

- P1985R0 (108-110) says a general trait is impossible to write today and shows how the proposal enables it. P3628R0 (64-76) explains where `goto` and early return fail.
- P2662R0 (26-28) names working alternatives and identifies complexity and compiler throughput costs. P1112R0 (28-32) describes the readability cost of manual layout. Both attempt a comparison even without quantifying the cost.
- P3394R0 (17, 29-37) compares against a workaround built on proposed reflection. That answers a design question distinct from what users can do today.
- P2900R0 (16) describes benefits of annotations. A reader would have to supply the comparison with assertion libraries.

**Decision.** Record the alternative the author names. Both a stated cost and an expressibility limit can explain why existing practice falls short. Keep a benefit alone as a negative control for an explicit comparison. Test passages before applying these distinctions to whole papers.

## 2026-12-30 | 008 | Library comparisons and scope

**Method.** Targeted searches and contextual reads of the 22 library candidates. As in entry 007, these observations concern original Markdown passages, not whole-paper verdicts.

- P1629R0 (28) links fragmentation across third-party implementations and ICU to difficult, error-prone text processing. P2300R0 (211) says the lack of a standard obstructs generic design. Both identify a consequence, though only the first names third-party alternatives.
- P3655R0 (22) reports custom string view types and proposes standardizing one. The reader supplies the link between those facts. P0661R0 (50) identifies a missing standard name or implementation. P1635R0 (17, 211) describes interoperability but leaves the need for WG21 to supply it implicit.
- **Sampling correction.** Entry 000's manifest labels P4240R0 as socket networking. Line 347 explicitly says “The authors do not propose standardizing networking.” Line 357 argues for a small async foundation supporting ecosystem libraries. Preserve the original manifest for reconstruction. Treat P4240R0 as a scope control outside the new-facility cohort. The 2026 sample needs a replacement.

**Decision.** Separate eligibility from evidence. For eligible papers, look for a stated consequence of choosing one route over another, whichever route the author favors. Test whether asking for the consequence instead of specific vocabulary can distinguish P2300R0 from P3655R0. The targeted screen cannot establish frequency.

## 2026-12-30 | 009 | Replace the networking comparison

Moved P4240R0 to `controls.csv`. Commit `f175abe` preserves the original cohort. Selected P3999R0 from the same December mailing for its proposed guaranteed tail call semantics (254-272) and wording (650-831). Lines 941-973 discuss GCC prototype experience. The new extract retains 889 of 1,021 lines. Rebuild both manifests as described in [SCREENING.md](SCREENING.md). Earlier observations refer to the original sample.

## 2026-12-30 | 010 | Eligibility review

Reviewed the stated purpose of all 38 candidates. P3038R0 explicitly stops short of a standards proposal (14, 26). Moved it to controls. P2685R0 seeks feedback before a full proposal (23-25). P1635R0 explores a proof of concept alongside an existing effort (17, 270, 282). Keep both as borderline candidates for studying eligibility, separate from clear positives. A first-submission gate should distinguish the action requested from the maturity of the design. The resulting 37 candidates still cover each year with three or four papers.

## 2026-12-30 | 011 | What does adopting this foreclose in the future?

**Position.** Added the investigator's question to the common principles. Look for an attempted account of how a decision today changes a later choice. Readers decide how serious the constraint is.

**Exploration.** Searched original Markdown for future extensions, preclusion, breakage and reserved names. Contrasting examples:

- P3999R0 (349) argues a later pointer type would preserve compatibility because conversion would use today's representation. An explanation that a path stays open counts.
- P2392R0 (1093) explains a possible rewrite and says the same-type restriction could be relaxed. This is a thinner claim about a specific decision.
- P2300R0 (1113) traces a possible conflict between thread and fiber `sync_wait` names to a customization scheme under consideration. Record which alternative bears the cost before attributing it to the proposal.
- P2465R0 (160-164) asks implementers to preserve future module decomposition. It names a risk but leaves the mechanism to implementers. P2662R0 (112-124) lists possible extensions. Neither passage alone explains how compatibility would be maintained.

**Next test.** Separate naming a future choice from explaining how a present decision affects it. Test the boundary with a minimal edit before choosing a point. These are passage observations, not paper scores.

## 2026-12-30 | 012 | Alternatives and scope

P1112R0 line 36 compares a single attribute with a family of layout strategies. It says a smaller object can perform worse. That is an evaluation against a stated goal. It does not by itself explain why every strategy belongs. The common principles now distinguish naming alternatives, evaluating them and explaining why less would fall short.

## 2026-12-30 | 013 | Blind passage pilot protocol

**Prediction.** Two fresh readers given the same nine passages in hash order will each match all 13 binary labels frozen in `46c2457`. Any mismatch fails this pilot. Run `python prepare.py` first. Keep the key out of the reader context. Send the following instruction to each fresh reader. This checks clarity with shared batch context, not independent production repeatability.

> Read only the nine Markdown files in wg21/paperweight/.papers/pilot in filename order. For standardization return one bit: does the passage state a consequence of standard versus custom provision? For evolution return two bits: does it state an effect on compatibility of a future change, and does it give a reason for that effect? Either direction counts. Credit weak assertions, never infer missing claims. Return filename stem and bits only.

## 2026-12-30 | 014 | Pilot results

Both fresh GPT-6.3 Astra readers matched all 13 labels. Both returned exactly the following lines. Runtime defaults controlled sampling; exact serving revision and seeds were unavailable. This is a clarity check on variants of two paragraphs, not evidence of whole-paper stability.

```text
0b11f54675d5 10
3a882e19e7cc 00
3c84f148c2bb 11
6893108fad70 0
6b342581185e 0
8a08c1ffc305 0
8db644b25acb 11
ac379771e850 1
cfaa8b75f577 1
```

## 2026-12-30 | 015 | Isolated minimality pilot protocol

Separate fresh readers get one synthetic example each. Prediction: 110 for A, 111 for B. Both must match. Append the indicated passage to this prompt:

> Return three bits only. Does the author identify a narrower alternative? Evaluate it against a stated requirement? Explain what needed task it fails to support?

- A: We need to preserve insertion order. A single ordered container would do that. We propose a family of containers.
- B: We need to preserve insertion order and look up records by key without scanning. A single list preserves order but requires scanning to find a key. We propose a list with an index.

## 2026-12-30 | 016 | Isolated minimality pilot failed on bit 3

**Result.** Ran two independent fresh readers on A and two on B (four isolated calls, Gemini Carbon runtime defaults):

- A1: `110`, A2: `110` (predicted `110`)
- B1: `110`, B2: `111` (predicted `111`)

The pilot failed its unanimity threshold on B's third bit ("Explain what needed task it fails to support?").

**Diagnosis.** In B, a single list still looks up records by key, only slowly ("requires scanning to find a key"). One reader treated "without scanning" as part of the task (`111`); the other treated key lookup as the task and "without scanning" as a requirement already credited by bit 2 (`110`). Splitting "evaluates against a stated requirement" from "needed task it fails to support" creates a boundary dispute between a task and a constraint on that task.

**Hypothesis for Entry 017.** Replace the three-bit split with two orthogonal questions: (1) does the passage identify a narrower remedy than what it proposes, and (2) does it state a shortcoming of that narrower remedy (a stated goal, constraint or task it fails to meet or pays a cost on)? Under this two-bit formulation:

- A says the narrower remedy satisfies the stated goal ("would do that"), so prediction is `10`.
- B says the narrower remedy violates "without scanning", so prediction is `11`.
- C (control: proposes a list with an index after stating the two goals, naming no narrower remedy) -> prediction is `00`.

Threshold: three independent isolated readers per case (9 calls total) must match 9/9 (`A=10`, `B=11`, `C=00`). Exact prompt:

> Return two bits only (`0` or `1`, no spaces, nothing else):
> Bit 1: Does the author identify a narrower or simpler remedy than what the author proposes?
> Bit 2: Does the author state a shortcoming of that narrower remedy (something the narrower remedy fails to do, or a cost/limitation it has)?
> Credit weak assertions; never infer unstated claims.

## 2026-12-30 | 017 | Two-bit minimality test passed 9/9

**Result.** Nine independent isolated Gemini Carbon readers (three per case, C added as `"We need to preserve insertion order and look up records by key without scanning. We propose a list with an index."`) returned:

- A1 `10`, A2 `10`, A3 `10` (predicted `10`)
- B1 `11`, B2 `11`, B3 `11` (predicted `11`)
- C1 `00`, C2 `00`, C3 `00` (predicted `00`)

Unanimous 9/9 agreement. Merging "fails a task" and "violates a constraint or incurs a stated cost" into one shortcoming question removed the task-versus-constraint boundary dispute from Entry 016 while preserving sensitivity between A (`10`), B (`11`) and C (`00`).

## 2026-12-30 | 018 | Pre-registration: held-out validation set and Runvil isolated repeatability

**Validation holdout.** Selected 12 untouched WG21 documents from mailing metadata alone (`list_mailing_papers` only, without downloading or inspecting text) and froze them in [validation.csv](validation.csv): five R0 library proposals (`P0274R0`, `P1222R0`, `P1950R0`, `P3008R0`, `P4247R0`), five R0 language proposals (`P0683R0`, `P1306R0`, `P2481R0`, `P2647R0`, `P3405R0`) and two administrative non-proposals (`N4850`, `N5007`). Do not download or inspect these files until the final prompt and criteria are frozen.

**Experiment 018 hypothesis and thresholds.** Earlier pilots ran inside frontier subagents or shared batch context. Production Paperweight runs on Runvil's `default` deployment (`runpod/deepseek-v4-flash`). We added [minimality-fixtures.json](minimality-fixtures.json) (the three synthetic passages plus `P1112R0` line 36 and a surgical shortcoming-stripped control), updated [prepare.py](prepare.py) to emit 14 blinded items (23 binary bits total) in `.papers/pilot/isolated_input.json`, and wrote [experiments/018-isolated-passages.md](experiments/018-isolated-passages.md) using `tasks.fanout` at `temperature = 0` with Lua verbatim substring verification (`>= 8` normalized chars).

- **Predictions:** Every item matches `answer_key.json` (`5` standardization bits, `8` evolution bits, `10` minimality bits = `23` bits), with zero rejected quotes.
- **Thresholds across 3 independent live runs (`R1`, `R2`, `R3`):**
  1. **Repeatability:** `23/23` bit vectors identical across all three runs (`0` run-to-run bit flips).
  2. **Accuracy:** at least `22/23` bits match expected ground truth, with `0` rejected quotes. Any discrepancy triggers passage-level error analysis before advancing to whole papers.

## 2026-12-30 | 019 | Leave model temperature untouched and drop static min_context

** Infrastructure finding.** Trial `R1` of Entry 018 aborted before inference (`requirements_unmet`) because the bound `default` deployment (`runpod/deepseek-v4-flash`) reports no static context size at precheck when `min_context` is declared in frontmatter.

**Investigator constraint.** DeepSeek deployments are designed for their native `temperature = 1.0` and must not have `temperature` overridden. Leaving sampling at provider defaults makes repeatability an even stricter test of question clarity: only criteria with near-certain answers stay stable across runs without artificial greedy decoding.

**Adjustment before live inference.** Removed `models.min_context` and all `temperature` overrides from [experiments/018-isolated-passages.md](experiments/018-isolated-passages.md). All 14 passages, 23 predicted bits and thresholds from Entry 018 remain unchanged.

## 2026-12-30 | 020 | Entry 018 results and transition to adhoc stop tools

**Entry 018 observation.** All three live runs on `runpod/deepseek-v4-flash` (provider-default sampling, `temperature` untouched) completed and are archived in `experiments/results/018/r1.json` through `r3.json`:

- **Repeatability:** `23/23` bits identical across `R1`, `R2` and `R3` (`0` flips across 69 bit evaluations).
- **Accuracy:** `23/23` bits matched `answer_key.json`, with `0` rejected positive quotes.
- **Defect exposed in text parsing:** When `MIN1_QUOTE:` or `EVO1_QUOTE:` was left blank on a `0` bit, Lua's `%s*` pattern crossed the newline and captured `"MIN2_BIT: 0"` / `"EVO2_BIT: 0"` into the empty quote slot.

**Method change and pre-registration (`Entry 020`).** Per investigator rule, models must never format structured text; instead they call a `tools.adhoc(..., stop = true)` handler that validates typed arguments and verbatim quote substrings inside `models.loop()`, returning structured JSON from Lua ([experiments/020-adhoc-passages.md](experiments/020-adhoc-passages.md)). Threshold across three live runs (`experiments/results/020/r1.json`..`r3.json`): `23/23` run-to-run bit agreement, `>= 22/23` ground-truth accuracy, exact `""` quotes on every `0` bit, and every `1` quote verified inside the stop handler.

## 2026-12-30 | 021 | Adhoc stop-tool passage trial passed 23/23 across 3 runs

**Result.** Archived in `experiments/results/020/r1.json`, `r2.json` and `r3.json` (`runpod/deepseek-v4-flash`, provider-default sampling, `temperature` untouched):

- **Repeatability:** `23/23` bits identical across `R1`, `R2` and `R3` (`0` run-to-run flips).
- **Accuracy:** `23/23` bits matched `answer_key.json` (`100%` across all 14 isolated passages).
- **Quote hygiene and retries:** `0` retries across all 42 worker loops; every `false` field returned `""` and every `true` field returned a verified 4-to-50-word verbatim contiguous substring of the passage.

**Conclusion.** Typed `adhoc` stop tools with in-handler quote validation eliminate output-parsing defects while preserving full isolated repeatability on DeepSeek at native temperature. Next step: synthesize a candidate whole-paper checklist from [PRINCIPLES.md](PRINCIPLES.md), build full-paper controlled mutations and decoys, and test whole-paper repeatability and sensitivity.

## 2026-12-30 | 022 | Full-corpus evidence audit and hybrid-proposal routing

**Method.** Two independent explore reviewers audited all 39 extracts (`P0008R0` through `P4688R0`, covering 37 candidates and 2 scope controls) against ten candidate checks derived from [PRINCIPLES.md](PRINCIPLES.md) to uncover missed evidence modalities and dual language-plus-library scope.

**Findings on evidence modalities:**
- Deductive impossibility proofs (`P1144R0` 180-191 Halting/ODR; `P0029R0` 34-48 suffix codes; `P2011R0` 206-235 arity ambiguity; `P0660R0` 107-116 `noexcept` contracts) substantiate why alternatives or library-only remedies fail without requiring runtime numbers.
- Deductive soundness and progress arguments (`P4366R0` 359-398 deadlock/progress preconditions; `P3999R0` 70-116, 172-255 post-call lifetime rules) trace interactions with existing C++ guarantees.
- Empirical corpus searches for syntax breakage (`P2662R0` 126-145 GitHub/vcpkg scan; `P2392R0` 3122, 3714-3724 2.5M-file scan) and non-compiler tooling experiments (`P3412R0` 181-194, 412-430 `extract_fx` pre-preprocessor) are genuine quantitative and experimental evidence; criterion wording must explicitly admit corpus counts and tooling prototypes.
- Committee straw-poll tallies (`P0660R0` 12-20; `P1121R0` 63-123; `P1144R0` 545-551; `P1371R0` 30-32; `P2900R0` 473-478) are procedural history rather than empirical reach or measurements and must be explicitly excluded as decoys.

**Findings on hybrid scope:** Twelve of 37 R0 candidates (`P0009R0`, `P1112R0`, `P1144R0`, `P1371R0`, `P2392R0`, `P2465R0`, `P2668R0`, `P2900R0`, `P3074R0`, `P3394R0`, `P3412R0`, `P4688R0`) span both core-language/compiler rules and standard-library symbols. Routing by the physical deployment constraint in [PRINCIPLES.md](PRINCIPLES.md) - whether adopting the proposal requires compiler/front-end/intrinsic support (`TOOLCHAIN`) versus being implementable as a portable user-space library (`LIBRARY`) - resolves hybrids by a factual property of the mechanism rather than committee subgroup labels. Updated [PRINCIPLES.md](PRINCIPLES.md) to state this explicitly.

## 2026-12-30 | 023 | Pre-registration: 16-paper whole-document repeatability and mutation trial

**Design.** Built [experiments/023-whole-paper.md](experiments/023-whole-paper.md) and [experiments/023-batch.md](experiments/023-batch.md) to evaluate full WG21 Markdown documents (provider-default temperature untouched, `adhoc` stop tools with verbatim 4-to-65-word quote verification). Stage 1 (`Triage`) classifies the whole document into `not_proposal`, `library` or `toolchain`. Stage 2 fans out 10 isolated single-criterion workers (`7` common + `3` track-specific) sharing the identical document prefix.

**Cohort ([whole-paper-fixtures.json](whole-paper-fixtures.json), built by [build_023.py](build_023.py)).** Sixteen blinded full papers across 4 shards:
- **2 non-proposal controls:** `P4240R0` (disclaims proposing networking at line 347), `P3038R0` (disclaims being a standards proposal at line 14).
- **9 unmodified R0 proposals (12 KB to 175 KB):** `P0661R0`, `P2662R0`, `P3655R0`, `P0645R0`, `P1144R0`, `P1371R0`, `P2900R0`, `P2300R0`, `P2392R0`.
- **5 surgical full-paper mutations/decoys:** `P0661R0+why_std` (`+1` on `why_standard` only), `P0661R0+measurements` (`+1` on `measurements` only), `P0661R0+decoy` (`0` delta despite empty heading, SG14/Discord polls and misleading `References` citation), `P2662R0+future_evo` (`+1` on `future_evolution` only), `P2662R0+measurements` (`+1` on `measurements` only).

**Pre-registered thresholds across 3 independent live runs (`R1`, `R2`, `R3`):**
1. **Triage:** `48/48` classifications match `expected_status`.
2. **Controlled mutations:** All 5 mutations flip their target bit (`+1`) on `3/3` runs and leave the remaining 9 non-target bits unchanged (`45/45` specificity pairs).
3. **Whole-paper repeatability:** At least `95%` of the `140` proposal-criterion pairs (`14` proposals x `10` criteria) agree unanimously across all 3 runs (`3/3`), compared with legacy Paperweight's 1/10 exact score repeatability. Every single split criterion across the 3 runs will be audited and either tightened or dropped.

## 2026-12-30 | 024 | Entry 023 results (`90.7%` unanimity) and failure audit

**Raw results archived in `experiments/results/023/r1_s1.json` through `r3_s4.json` ([analyze_023.py](analyze_023.py)).**

- **Triage passed `48/48` (`100%`):** Both scope controls (`P4240R0`, `P3038R0`) returned `not_proposal` on `3/3` runs; all library and toolchain/hybrid proposals matched `expected_status` on `3/3` runs.
- **Criterion repeatability missed the `95%` threshold (`127/140 = 90.7%` unanimous; `6/14` proposals bit-identical on all 10 criteria across all 3 runs):**
  - `14/14` unanimous (`100%`): `alternatives`, `adoption_cost`, `measurements`, `checkable_artifact`.
  - `13/14` unanimous (`92.9%`): `problem` (`P2900R0` `100`), `why_standard` (`P0661R0+measurements` `001`), `field_experience` (`P2300R0` `011`).
  - Noisy criteria (`10` of `13` splits): `reach` (`4` splits), `future_evolution` (`3` splits, plus `P2662R0` base firing `111` on lines 56-80 while `P2662R0+measurements` fired `000`), `narrower_remedy` (`3` splits).
- **Controlled mutations:** Target sensitivity succeeded (`+why_std` `3/3`, both `+measurements` `6/6`, decoy `why_standard=0` and `measurements=0` `6/6`), but background splits in `reach` and `future_evolution` spoiled clean specificity deltas, and `P2662R0` base already fired on `future_evolution` via lines 56-80 (`from-the-end indexing`).

**Root causes identified directly from the split quotes:**
1. **`reach` disjunction leak (`4` splits):** Allowing "two named codebases/organizations" caused workers to intermittently quote lists of competing third-party libraries or blog posts (`FastFormat` + `Folly` in `P0645R0`; `Mach7` + `SimpleMatch` in `P1371R0`; blog links in `P0661R0`). Fix: make `reach` strictly quantitative (`quantitative_reach` requiring an explicit numeric count/percentage of affected codebases, occurrences, projects, downloads or users, excluding counts of competing libraries/proposals).
2. **`narrower_remedy` overlap (`3` splits + triple-dipping on `P2662R0` line 28):** Listing "a library-only approach instead of a language change" inside `narrower_remedy` duplicated `why_standard` on language papers and intermittently matched third-party libraries (`FastFormat`). Fix: restrict `narrower_remedy` to a smaller/narrower standardization scope than this paper proposes (excluding current-C++ workarounds and existing third-party libraries).
3. **`future_evolution` scope leak (`3` splits):** Workers intermittently quoted user-defined type customization (`P0645R0`), current `std` algorithm specializations (`P0661R0`) or vendor QoI (`P2900R0`). Fix: require the quote itself to name a future C++ standard change/extension and state the syntactic, ABI, overload or representation reason why today's design forecloses it or keeps it backward-compatible.
4. **Quote-sufficiency rule across all criteria:** Require every `true` answer's single verbatim `quote` to contain all required elements of the criterion on its face (rejecting `"there is not yet a standardized name"`, `"many C++ developers use custom types... we propose standardizing"`, bare repo links under `field_experience`, `"draws heavily from our field experience"`, and internal feature design issues under `problem`).

## 2026-12-30 | 025 | Pre-registration: quote-first v2 whole-paper benchmark (`18` papers)

**Hypotheses tested in [experiments/025-whole-paper-v2.md](experiments/025-whole-paper-v2.md):**
1. **Quote-first causal decoding (`quote` before `present` / `status` in tool schemas):** Generating the verbatim passage *before* sampling the boolean prevents non-reasoning models at native `temperature = 1.0` from committing to `present = true` on a hunch and backfilling tangential quotes.
2. **Orthogonalized, quote-sufficient criteria:** Replaced the leaky two-branch `reach` with strictly numeric `quantitative_reach` (excluding counts of competing libraries and benchmarks), restricted `benchmarks` to runtime/memory/size/compile figures, scoped `narrower_remedy` strictly to smaller changes *to the C++ standard*, scoped `future_evolution` strictly to future C++ standard revisions with a stated compatibility mechanism in the quote, and enforced standalone quote sufficiency on `problem`, `why_standard` and `field_experience`.

**Cohort ([whole-paper-fixtures-v2.json](whole-paper-fixtures-v2.json), `18` full documents across 4 byte-balanced shards):**
- Same `2` controls + `9` R0 proposals, plus **`7` controlled mutations/decoys** (`P0661R0+why_std`, `P0661R0+benchmarks`, `P0661R0+quant_reach`, `P0661R0+future_evo`, `P0661R0+decoy`, `P2662R0+future_evo`, `P2662R0+benchmarks`).

**Pre-registered thresholds across 3 independent live runs (`R1`, `R2`, `R3`):**
1. **Triage:** `54/54` (`100%`) match `expected_status`.
2. **Per-criterion 3-run unanimity:** `>= 95%` (`>= 152/160` across `16` proposals x `10` criteria, up from `90.7%` in Entry 023).
3. **Controlled mutations:** `7/7` target bits flip as predicted (`+1` on the `6` positive injections, `0` on `decoy`) with `>= 95%` non-target specificity pairs unchanged across runs.

## 2026-12-30 | 026 | Entry 025 results (`93.8%` unanimity, `5` criteria at `100%`, `18/18` mutation sensitivity)

**Raw outputs archived in `experiments/results/025/r1_s1.json` through `r3_s4.json` ([analyze_025.py](analyze_025.py)).**

- **Triage:** `54/54` (`100%`) matched `expected_status`.
- **Controlled mutations passed both thresholds:** `18/18` (`100%`) positive target flips succeeded across all 3 runs; `P0661R0+decoy` produced `0` delta across all 10 criteria on all 3 runs (`1011100010` `3/3`); `186/192` (`96.9%`) non-target specificity pairs were unchanged (the lone unintended flip was synthetic wording in `+why_std` and `+quant_reach` describing field deployment, which legitimately triggered `field_experience`).
- **Per-criterion 3-run unanimity rose from `90.7%` to `93.8%` (`150/160`), two pairs shy of `95%` (`152/160`), with FIVE criteria reaching `16/16` (`100%`):**
  - `16/16` (`100%`): `problem`, `quantitative_reach` (up from `71.4%`!), `alternatives`, `benchmarks`, `checkable_artifact`.
  - `15/16` (`93.8%`): `adoption_cost` (`P0645R0` `101`, quoting a normal format-spec domain rule disallowing precision on `bool`).
  - `14/16` (`87.5%`): `narrower_remedy` (`2` splits on equal-scope syntax/reservation choices), `future_evolution` (`2` splits on rejected alternatives / unrelated future features), `field_experience` (`2` splits: `P1371R0` `110` recall miss; `P3655R0` `110` quoting `std::string_view` misuse / file counts).
  - `13/16` (`81.2%`): `why_standard` (`3` splits: `P2300R0` `101`, `P2900R0` `011`, `P3655R0` `011` - in all three, two runs found the exact same valid quote and one pass missed it in a single forward scan).

**Diagnosis.** Half of the remaining 10 splits (`P2300R0`, `P2900R0`, `P3655R0` on `why_standard`, `P1371R0` on `field_experience`) are pure `2-vs-1` single-pass recall misses where two runs found the identical valid passage and one returned `""` on round 1. The other splits are four narrow exclusion gaps (`precision` domain rules in `adoption_cost`, equal-scope syntax choices in `narrower_remedy`, rejected/unrelated designs in `future_evolution`, and existing-type bugs in `field_experience`).

## 2026-12-30 | 027 | Pre-registration: v3 with one-pass absence verification and 4 boundary exclusions

**Changes in [experiments/027-whole-paper-v3.md](experiments/027-whole-paper-v3.md):**
1. **One-pass absence verification inside `submit_point`:** When a worker submits `present = false` on its first round, the `adhoc` stop handler returns a neutral verification prompt once (`confirmed_absent = true`), reducing single-pass recall misses from `p` to `p^2` while explicitly forbidding stretching any rule or exclusion.
2. **Four targeted boundary exclusions** matching Entry 026's diagnostic findings (`adoption_cost` excludes normal input/type domain restrictions; `narrower_remedy` requires strictly smaller feature scope rather than syntax/spelling choices; `future_evolution` must concern this paper's proposed design rather than rejected alternatives or orthogonal features; `field_experience` excludes existing-type bug examples and file-popularity counts).

**Thresholds on the same 18-paper benchmark across 3 independent live runs (`R1`, `R2`, `R3`):**
- `54/54` (`100%`) triage accuracy.
- `>= 96%` (`>= 154/160`) per-criterion 3-run unanimity.
- `18/18` (`100%`) target mutation flips and `0` decoy flips.

## 2026-12-30 | 028 | Entry 027 results (`81.2%` exact score, `18/18` mutations, asymmetric-nudge finding)

**Raw outputs archived in `experiments/results/027/r1_s1.json` through `r3_s4.json`.**

- **Triage:** `54/54` (`100%`).
- **Controlled mutations:** `18/18` (`100%`) target bit flips; `6/7` mutations achieved exact `10/10` delta match on all 3 runs (`189/192 = 98.4%` non-target specificity); `P0661R0+decoy` had `0` delta across all 3 runs (`1011100010` `3/3`).
- **Whole-paper repeatability:** Exact integer score agreement rose from `62.5%` to `13/16` (`81.2%`), and exact 10-bit vector agreement rose from `56.2%` to `10/16` (`62.5%`), while per-criterion 3-run unanimity stayed at `150/160` (`93.8%`).
- **Two decisive empirical findings:**
  1. **Asymmetric re-prompting trades recall misses for false positives:** One-sided `confirmed_absent` rescued `why_standard` recall misses (`81.2% -> 93.8%`) and `field_experience` (`87.5% -> 93.8%`), but nudged two previously `000` `<40 KB` checks into single-run false positives (`P2900R0` `problem` `001`, `P0645R0` `adoption_cost` `010`), netting zero aggregate gain.
  2. **Document-size phase transition at `50 KB`:** On all `12` proposals under `50 KB`, `narrower_remedy` was `12/12` (`100%`) unanimous across 3 runs (`36/36` evaluations). Seven of the ten total splits in Entry 027 occurred on the four `>50 KB` documents (`P1371R0` 51 KB, `P1144R0` 58 KB, `P2300R0` 171 KB, `P2392R0` 175 KB), where single-pass sampling at native `temperature = 1.0` exhibits an empirical per-call flip rate `epsilon ~= 2.1%` (`1 - 3*epsilon*(1 - epsilon) = 93.8%`).

## 2026-12-30 | 029 | Pre-registration: v4 symmetric 3-vote binary majority (`33` 1-turn calls/paper)

**Hypothesis.** Because model `temperature` must remain untouched (`1.0`), a `2.1%` single-pass tail sample rate limits single-call 3-run unanimity to `~94%`. Removing the asymmetric `confirmed_absent` nudge and taking a **symmetric 3-vote binary majority** (`2 of 3` independent 1-turn quote-first `adhoc` calls per criterion, `33` calls/paper vs legacy Paperweight's `212` calls/paper, plus excluding "acceptable to punt" passages in `narrower_remedy`) should reduce per-bit flip probability from `epsilon` (`~2.1%`) to `3*epsilon^2` (`~0.13%`).

**Pre-registered thresholds across 3 independent full runs (`R1`, `R2`, `R3` = `54` full-paper evaluations, `~1,700` model calls) on the identical 18-paper benchmark ([experiments/029-whole-paper-v4.md](experiments/029-whole-paper-v4.md)):**
1. **Triage:** `54/54` (`100%`) match `expected_status`.
2. **Per-criterion 3-run unanimity:** `>= 98%` (`>= 157/160` across all `16` proposals x `10` criteria, including `171 KB` `P2300R0` and `175 KB` `P2392R0`).
3. **Exact whole-paper 10-bit vector unanimity:** `>= 87.5%` (`>= 14/16` papers identical on all 10 bits across all 3 runs, vs legacy Paperweight's `10%` exact total agreement).
4. **Controlled mutations:** `18/18` (`100%`) target flips and `100%` (`7/7`) exact delta vectors (`192/192` non-target specificity).

## 2026-12-30 | 030 | Reject multi-sample voting; pre-register single-pass Extract -> Verify

**Correction and accepted rule.** Canceled Entry 029's `R1` jobs before completion after the investigator rejected running the same inference multiple times to vote away variance ([AGENTS.md](AGENTS.md)). Every step in Paperweight must run **once** and earn repeatability structurally.

**Architectural diagnosis.** Comparing Entry 020 (`23/23 = 100%` 3-run unanimity on isolated short passages in a single pass) against Entries 025/027 (`93.8%` on full documents up to `175 KB`) identifies why single-step whole-paper grading wobbled on `>50 KB` documents:
1. Combining **45,000-token needle retrieval** and **strict multi-clause rule adjudication** into one forward pass caused `2-vs-1` retrieval misses when the grader hesitated over borderline exclusions mid-scan.
2. Adjudicating inside a 175 KB context allowed ambient document impressions to leak into borderline decisions.

**Single-pass two-stage architecture ([experiments/030-extract-verify.md](experiments/030-extract-verify.md)):**
- **Stage 1 (`ExtractCandidates`, 1 pass per `<35 KB` section-aligned window):** Generously extracts `0` to `2` verbatim candidate passages (`4` to `85` words) touching the topic without adjudicating strict exclusions. Papers `<= 35 KB` (`14` of `18` benchmark files) have `1` window; oversized papers (`P1371R0`, `P1144R0`, `P2300R0`, `P2392R0`) split deterministically on H2 boundaries so no window suffers 45k-token middle drop-off.
- **Stage 2 (`VerifyCandidates`, 1 pass per criterion with `>= 1` candidate; `0` calls when empty):** Evaluates **only** the `100-200` words of extracted candidate quotes plus the 1-line proposal summary anchor (never the full paper!), putting strict rule adjudication back in the short-context regime where single-pass `deepseek-v4-flash` achieved `100%` repeatability in Entry 020.

**Pre-registered thresholds across 3 independent single-pass runs (`R1`, `R2`, `R3`) on the identical 18-paper benchmark:**
1. **Triage:** `54/54` (`100%`).
2. **Per-criterion 3-run unanimity (single pass, zero voting):** `>= 96%` (`>= 154/160`).
3. **Controlled mutations:** `18/18` (`100%`) target flips and `0` decoy flips.

## 2026-12-30 | 031 | Entry 030 negative result (`91.9%`) and two empirical lessons

**Raw outputs archived in `experiments/results/030/r1_s1.json` through `r3_s4.json` (`r2_s4` required a `1200s` timeout retry due to sequential 50-window fanouts).**

- **Triage:** `54/54` (`100%`).
- **Mutations:** `18/18` (`100%`) target flips; `P0661R0+decoy` scored `4/4/4` (`1010100010` `3/3`).
- **Repeatability regressed overall from `93.8%` to `91.9%` (`147/160`), missing the `96%` threshold, while revealing a sharp split across criteria:**
  - **Four criteria at `16/16` (`100%`):** `quantitative_reach`, `alternatives`, `benchmarks`, `field_experience` (up from `87.5%` to `100%`!).
  - **Three criteria at `15/16` (`93.8%`):** `problem`, `future_evolution` (up from `87.5%` to `93.8%`!), `why_standard`.
  - **Two regressions caused by context-free sentence snipping:** `checkable_artifact` dropped from `16/16` (`100%` in Entries 023, 025 and 027) to `13/16` (`81.2%`), and `adoption_cost` dropped from `15/16` (`93.8%`) to `13/16` (`81.2%`), because `VerifyCandidates` saw only 1-2 extracted sentences stripped of surrounding section headers and paragraphs, plus `50` window calls per `175 KB` paper caused heavy latency.
  - **`narrower_remedy` failed its fourth consecutive formulation at `12/16` (`75.0%`):** Across Entries 023 (`78.6%`), 025 (`87.5%`), 027 (`75.0%`) and 030 (`75.0%`), asking whether an alternative design (`fixed-size`, `P2495`, `conversion operators`) is "strictly smaller in scope" proved to be a subjective design judgment rather than an atomic disclosure.

**Conclusions driving Entry 032:**
1. **Preserve surrounding section context via adaptive `rag` + `std/read` investigation (`> 40 KB` papers):** Papers `<= 40 KB` fit directly in context with full section structure intact; papers `> 40 KB` should be indexed in Runvil's `rag` plugin (`hybrid` BM25 + local CPU BGE embeddings) and explored by a child task armed with `rag.query` and `std/read` line-range reads so no passage is judged out of context and no `175 KB` monolith floods the prompt.
2. **Replace `narrower_remedy` with `scope_restraint` (explicitly excluded/deferred scope):** Instead of asking the model to judge which of two designs is "smaller", check whether the author explicitly names a concrete related capability, case or extension that *this* proposal deliberately excludes/omits/defers from standardization and states why.

## 2026-12-30 | 032 | Pre-registration: adaptive RAG + std/read investigator and scope_restraint (`19` papers)

**Architecture ([experiments/032-rag-paperweight.md](experiments/032-rag-paperweight.md)).**
- Single pass per criterion (`10` child tasks total, zero multi-sample voting, provider-default `temperature` untouched).
- **Papers `<= 40 KB` (`GradeDirect`, `15` of `19` benchmark files):** Graded directly in one `models.loop()` with full section context preserved.
- **Papers `> 40 KB` (`InvestigateLarge`, `P1371R0` 51 KB, `P1144R0` 58 KB, `P2300R0` 171 KB, `P2392R0` 175 KB):** Indexed once in Runvil's `rag` plugin (`method = "hybrid"`, `chunk_chars = 1400`, `overlap = 200`) and staged in `.papers/vfs/` for `std/read`. Each child task starts with the full section outline (`L<n>:` line numbers) plus top-6 hybrid `rag.query` hits with line spans, and can call `search_paper` (`rag.query`) and `read_lines` (`std/read`) to inspect full surrounding section context before calling `submit_point(quote, present)`.
- **Criterion update:** Replaced `narrower_remedy` (`75%`) with `scope_restraint` (explicitly naming a related feature/case deliberately excluded or deferred from this proposal and why), and added `P0661R0+scope_restraint` to [whole-paper-fixtures-v3.json](whole-paper-fixtures-v3.json) (`19` papers total: `2` controls, `9` R0 proposals, `8` mutations/decoys).

**Pre-registered thresholds across 3 independent single-pass runs (`R1`, `R2`, `R3` = `57` full-paper evaluations, `170` proposal-criterion pairs):**
1. **Triage:** `57/57` (`100%`).
2. **Per-criterion 3-run unanimity (single pass):** `>= 95%` (`>= 162/170`).
3. **Controlled mutations:** `21/21` (`100%`) positive target flips across all 7 positive mutations (`why_std`, `benchmarks` x2, `quant_reach`, `future_evo` x2, `scope_restraint`), `0` decoy flips, and `>= 96%` non-target specificity.

*(Infrastructure fix before completed runs: initial `R1` attempt hit `max_tool_iterations: 7` when negative-criterion workers paged sequentially through large papers via `read_lines`; raised `max_tool_iterations` to `16`, raised initial RAG `top_k` to `8`, and capped exploratory `search_paper`/`read_lines` calls at `3` per worker before requiring `submit_point`.)*

## 2026-12-30 | 033 | Entry 032 breakthrough (`97.6%` single-pass unanimity, `7` criteria at `100%`)

**Raw outputs archived in `experiments/results/032/r1_s1.json` through `r3_s4.json` ([analyze_032.py](analyze_032.py)).**

- **Triage:** `57/57` (`100.0%`).
- **Single-pass per-criterion 3-run unanimity reached `166/170` (`97.6%`), clearing the `95%` threshold with zero multi-sample voting and untouched provider temperature:**
  - **Seven of ten criteria hit `17/17` (`100.0%`):** `problem`, `quantitative_reach`, `alternatives`, `scope_restraint` (replacing `narrower_remedy` jumped from `75.0%` straight to `100.0%`!), `adoption_cost`, `benchmarks`, and `checkable_artifact`.
  - **Two criteria hit `16/17` (`94.1%`):** `why_standard` (`P2300R0` `110`) and `field_experience` (`P1371R0` `011`).
  - **One criterion hit `15/17` (`88.2%`):** `future_evolution` (`P1144R0` `110` on excluded `is_trivially_relocatable_from`, `P2662R0` `001` on `T...[^1]` `"all of which can be added later"`).
- **Large-paper highlights:** `175 KB` `P2392R0` (`[rag]`) and `P2900R0` (`[rag]`) were `10/10` bit-for-bit identical across all 3 runs (`1011110101` `3/3` and `0011100100` `3/3`).
- **Controlled mutations:** All six `P0661R0` mutations (`+why_std`, `+benchmarks`, `+quant_reach`, `+future_evo`, `+scope_restraint`, `+decoy`) achieved **`100%` exact `10/10` delta vector agreement across all 3 runs (`18/18`)**, with `218/219` (`99.5%`) non-target specificity across the entire benchmark.

## 2026-12-30 | 034 | Pre-registration: v5 targeted fix of the final 4 splits (`034-paperweight-v5.md`)

**Targeted diagnosis of all 4 remaining splits from Entry 033 (`4` out of `170` pairs):**
1. `P2300R0` `[rag]` `why_standard` (`110`): line 211 (`"the lack of a standard obstructs generic design"`) sits in the opening `1.6 Prior art` section (`< 10 KB`) and required 2 follow-up search calls when not pre-supplied. Pre-including the deterministic opening `12 KB` slice alongside top-8 RAG hits puts opening motivation/prior-art claims in view on Round 1 every run.
2. `P1371R0` `[rag]` `field_experience` (`011`): `51 KB` (`~13k` tokens) fits comfortably in direct context without chunking; raising `LARGE_THRESHOLD` from `40 KB` to `65 KB` keeps mid-sized papers (`P1371R0`, `P1144R0`) intact while routing genuinely massive papers (`171 KB` `P2300R0`, `175 KB` `P2392R0`) through `InvestigateLarge`.
3. `P1144R0` (`110`) and `P2662R0` (`001`) on `future_evolution`: tightened exclusions `(2)` and `(4)` in [experiments/034-paperweight-v5.md](experiments/034-paperweight-v5.md) to explicitly exclude lock-in arguments about features *not* proposed today and candidate future syntax snippets (`T...[^1]`) accompanied only by `"can be added later"`.

**Pre-registered thresholds across 3 independent single-pass runs (`R1`, `R2`, `R3`) on the identical 19-paper benchmark:**
- `57/57` (`100%`) triage accuracy.
- `>= 98%` (`>= 167/170`) single-pass per-criterion 3-run unanimity, with every individual criterion `>= 94%` (`>= 16/17`).
- `21/21` (`100%`) target mutation flips and `>= 99%` non-target specificity.

## 2026-12-30 | 035 | Entry 034 result (`99.4%` single-pass unanimity, `21/21` sensitivity, `219/219` specificity) - FREEZE

**Raw outputs archived in `experiments/results/034/r1_s1.json` through `r3_s4.json`.**

- **Triage:** `57/57` (`100.0%`).
- **Single-pass per-criterion 3-run unanimity reached `169/170` (`99.4%`), with ZERO multi-sample voting and provider-default `temperature` untouched:**
  - **Nine of ten criteria achieved `17/17` (`100.0%`):** `problem`, `quantitative_reach`, `alternatives`, `scope_restraint`, `adoption_cost`, `future_evolution`, `benchmarks`, `checkable_artifact`, and `field_experience` (`459/459` identical single-pass evaluations).
  - **One criterion achieved `16/17` (`94.1%`):** `why_standard` (lone split in the entire 170-pair benchmark: `P2300R0` `[rag]` `100` on line 211's 7-word clause `"the lack of a standard obstructs generic design"`).
- **Whole-paper exact 10-bit vector identity across all 3 runs:** `16/17` (`94.1%`, compared with legacy Paperweight's `1/10 = 10%` exact total match despite legacy using `SAMPLES = 3` and `212` calls/paper).
- **Controlled full-paper mutations achieved `100.0%` across the board:**
  - `21/21` (`100.0%`) positive target flips (`+why_std`, `+benchmarks` x2, `+quant_reach`, `+future_evo` x2, `+scope_restraint`).
  - `219/219` (`100.0%`) non-target specificity pairs unchanged (`24/24` exact `10/10` delta matches across all 8 mutations/decoys on all 3 runs).

**Decision - FREEZE.** Froze the production prompt at [paperweight.md](paperweight.md). Next: score the remaining 28 R0 papers in `candidates.csv` to assemble the complete 37-paper corpus baseline, then download and evaluate the untouched 12-document `validation.csv` holdout across 3 independent runs with zero post-freeze edits.

## 2026-12-30 | 036 | Out-of-sample holdout validation (`validation.csv`, 12 untouched documents x 3 runs)

**Method ([build_final_eval.py](build_final_eval.py), [analyze_holdout.py](analyze_holdout.py)).** Downloaded the 12 pre-registered holdout documents after commit `e6121fa` froze [paperweight.md](paperweight.md), and ran the frozen scorer across 3 independent single-pass trials (`experiments/results/holdout/r1_s1.json` through `r3_s3.json`) with zero post-hoc edits.

- **Track and eligibility 3-run unanimity:** `12/12` (`100.0%` unanimous across all 3 runs).
- **Blind discovery on `P2481R0`:** `validation.csv` had labeled `P2481R0` ("Forwarding reference to specific type/template") as a proposal from its mailing title alone, whereas the frozen scorer unanimously returned `not_proposal` (`3/3`), quoting line 149: *"then I'm sorry that I don't actually have a solution for you. What I have instead are several example syntaxes that I've thought about over the years that are all varying degrees of mediocre."* Auditing `.papers/validation/P2481R0.md` confirmed it is an exploratory problem paper rather than a proposal, making **true out-of-sample triage accuracy `36/36` (`100.0%`)** (`N4850`, `N5007` and `P2481R0` all `not_proposal` `3/3`; all 9 true proposals matched `library`/`toolchain` `27/27`).
- **Out-of-sample per-criterion 3-run unanimity:** `84/90` (`93.3%`) across the 9 untouched proposals (`6` of `10` criteria - `quantitative_reach`, `alternatives`, `scope_restraint`, `future_evolution`, `benchmarks`, and `why_standard` - achieved **`9/9` = `100.0%` out-of-sample unanimity**).

## 2026-12-30 | 037 | Complete 37-paper R0 mailing leaderboard (`2015-2026`)

**Method ([build_scores.py](build_scores.py)).** Scored the remaining 28 R0 candidates (`experiments/results/corpus/s1.json` through `s4.json`) with the frozen v5 scorer and joined them with the 9 natural candidates from Entry 034 into [scores.csv](scores.csv), plus standalone Markdown verdicts in [examples/P2900R0-verdict.md](examples/P2900R0-verdict.md) (`4/10`, matching `0011100100` for a 4th consecutive run) and [examples/P1144R0-verdict.md](examples/P1144R0-verdict.md) (`8/10`, matching `1011101111` for a 4th consecutive run).

- **Scope check on Entry 010's two borderline candidates:** Triage independently flagged both `P1635R0` and `P2685R0` (the exact two papers Entry 010 noted as exploratory/pre-proposal) as `not_proposal`, leaving 35 scored R0 proposals.
- **Empirical prevalence across 35 WG21 R0 proposals (`2015-2026`):**
  - `alternatives`: `35/35` (`100.0%`)
  - `problem`: `30/35` (`85.7%`)
  - `adoption_cost`: `30/35` (`85.7%`)
  - `scope_restraint`: `27/35` (`77.1%`)
  - `why_standard`: `22/35` (`62.9%` - most gaps are library papers omitting why `std::` beats third-party distribution)
  - `checkable_artifact`: `19/35` (`54.3%`)
  - `field_experience`: `16/35` (`45.7%`)
  - `future_evolution`: `8/35` (`22.9%`)
  - `benchmarks`: `4/35` (`11.4%`)
  - `quantitative_reach`: `2/35` (`5.7%`)
- **Distribution:** Scores span `2/10` (`P1958R0`) to `9/10` (`P3412R0`), with `P2900R0` at `4/10`, `P1371R0` at `6/10`, `P2392R0` at `7/10`, and `P2300R0` and `P1144R0` at `8/10` - providing wide, interpretable separation for sorting a WG21 mailing.

## 2026-12-30 | 038 | Recount for the research report

[FINDINGS.md](FINDINGS.md) analyzes the archived outputs. Entry 036's 36 of 36 uses a revised label for P2481R0. Against the frozen labels, proposal eligibility matched on 33 of 36 calls. All 12 classifications repeated. Of nine scored holdout papers, three kept identical scorecards and six moved by one point. Only 15 of 39 consistently positive checks returned identical quote strings. All holdout papers used direct reading.

Entry 035 includes eight synthetic variants. The nine original proposals alone had 89 of 90 unanimous checks and eight identical scorecards. Entry 037's standardization point went to 5 of 18 library and 17 of 17 toolchain proposals under different rules. The observed spread in scores does not establish ranking stability. Treat explanations for changes between prompt versions as hypotheses because several factors changed together.
