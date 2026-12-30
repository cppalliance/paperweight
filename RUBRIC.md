# Paperweight V2 Rubric

Status: **LOCKED by PI (Entries 001-004, updated Entries 018 and 030)**. Holdout manifests committed in `holdout-v2.csv` and `holdout-v3.csv`.

Every point is binary, single-pass, and backed by one verbatim contiguous quote verified in Lua via a quote-first `adhoc` stop tool (`quote` before `present`). Readers judge adequacy and merit.

## Locked track and triage policy

- **Four triage labels:**
  - `not_proposal` - administrative documents, minutes, agendas, editor's reports, status surveys, and papers that explicitly disclaim proposing standardization (for example P4240R0, P3038R0).
  - `early_design` - exploratory or problem papers that explicitly state they are incomplete, starting a discussion, exploring a solution space, or gathering early feedback AND have no formal `Proposed Wording` section (a formal `Proposed Wording` section overrides older introductory feedback notes). **Evaluated** instead of skipped, kept off the scored proposal leaderboards, and rendered as a checklist-only report with no numeric score and no generated prose (`[x]` already present with quote, `[ ]` missing for R1).
  - `library` - proposals implementable in standard C++ without new core-language syntax, semantics, or compiler intrinsics.
  - `toolchain` - proposals requiring core-language syntax, semantics, preprocessor, or compiler-intrinsic changes (including hybrid language-plus-library proposals).
- **Separate leaderboards:** `library` and `toolchain` proposals are reported on separate track-scoped lists and never merged into one combined ranking.

## Ten binary checks (7 common + 3 track-specific)

### Common checks

- `problem` (Concrete problem - **locked**): Current-C++ limitation, hazard, boilerplate burden, or expressibility gap before this proposal exists. **Requires prose** stating what goes wrong or falls short; a commented code listing alone (such as P3008R0 Listing 1) does NOT qualify.
- `quantitative_reach` (Quantified reach - **locked**): Explicit numeric figure quantifying affected projects, repositories, files, call sites, organizations, downloads, or users. Excludes counts of competing libraries, benchmarks, zero-collision syntax scans, and committee/social polls.
- `alternatives` (External competing alternatives - **locked, updated Entry 030**): Compares the proposed design against at least one concrete alternative approach for the same problem - an external competing design, another WG21 proposal, an existing `std::` or ecosystem library/language facility, a modified existing `std::` type (vs adding a new type), or an earlier revision's distinct mechanism - and states a concrete difference, tradeoff, limitation, or reason for preferring one over the other. Excludes background history explaining current C++ or past adopted papers without comparing a competing alternative, bare precedents cited solely to imitate (`follow the example of X`) with no rejected alternative or tradeoff, internal naming/parameter/spelling tweaks, and bare citations or bibliography entries.
- `scope_restraint` (Deliberate exclusions - **locked**): Names a concrete related feature, capability, operation, or use case that this proposal deliberately omits or defers from standardization right now, and states a reason why. Does NOT claim to measure minimality of what remains. Excludes temporary prototype bugs, rejecting alternatives for proposed capabilities, unmandated stdlib clauses, and bare future-work lists.
- `adoption_cost` (Cost of this proposal - **locked**): Explicit engineering cost, hazard, footgun, overhead, overload ambiguity, breaking case, rejected-input limitation, unimplemented prototype case, or measured effort of adopting **this paper's own proposed design** (so counterintuitive parse rules preserved by the proposal, like P0683R0, and omitted overload support, like P4247R0 Run 2, DO qualify). Criticisms or hazards of a *rejected alternative* (like P4247R0 Run 3's rejected `std::abs` mirroring) do NOT qualify.
- `future_evolution` (Future standard evolution - **locked, updated Entry 018**): Explicitly describes how adopting this paper's proposed design affects a future change or compatibility constraint - either (a) syntactic, semantic, ABI, overload, or rewrite/desugaring reason why today's design forecloses, constrains, or preserves compatibility for a future standard change, (b) reserving a syntax slot, token, specifier, or character for a named future capability, or (c) warning an implementation/ABI choice cannot change later without breaking ABI. Excludes leveraging existing C++ features (such as `std::optional` or customization points), pending unchosen options or alternative designs, rejected/excluded features, unrelated future features, and bare "can be added later" assertions.
- `benchmarks` (Measured performance or build cost - **locked**): Explicit numeric empirical measurement of runtime, memory, binary size, compile time, or implementation hours. Excludes Big-O notation, reach counts, syntax collision scans, sample constants, and polls.

### Library track (`library`)

- `why_standard` (Why `std::` over ecosystem - **locked**): Concrete problem caused by leaving the facility outside `std::` or a capability only `std::` provides (cross-library vocabulary interoperability, fragmentation across incompatible third-party types, required use in other `std::` signatures, platform/OS/compiler hooks unavailable portably, or a stated dependency barrier). Bare "no standard name yet" statements are `false`.
- `checkable_artifact` (Checkable implementation - **locked**): Inspectable C++ library, repository, gist, Compiler Explorer URL, or specifically named public C++ precursor library. **Follows in-paper `References` entries** when the body text cites that entry as the proposal's implementation or prototype (for example P1950R0's `[Impl]` entry). External linked papers and companion drafts are NOT fetched.
- `field_experience` (Reported usage experience - **locked**): Concrete deployment, user behavior, user requests, operational problem, or design lesson observed from real use of a specific named C++ implementation or precursor library. Performance claims describing how a container works without naming a deployment or user observation (like P0274R0's inline-buffer `malloc` claim) do NOT qualify; explicit user requests observed against a named shipping library (like P1222R0's `boost::container::flat_set`) DO qualify, and the displayed quote lets readers judge how thin the evidence is.

### Language and toolchain track (`toolchain`)

- `why_standard` (Why language/compiler change - **locked**): Why existing C++ language constructs, preprocessor macros, and user-space library techniques fall short (an expressibility/verification/ODR/UB obstacle or concrete workaround cost). Tracked separately from the library track.
- `checkable_artifact` (Checkable compiler/tooling prototype - **locked**): Inspectable C++ compiler fork, branch, patch, Compiler Explorer link, experimental C++ compiler, or standalone C++ preprocessor/analysis tool. Follows in-paper `References` entries cited from the body as the prototype or implementation.
- `field_experience` (Empirical lessons from practice - **locked**): Concrete empirical finding, limitation discovered, or design lesson observed from testing a C++ prototype, a shipping C/C++ vendor extension, or an analogous feature in C or another language.

## Holdout, labeling, and ablation protocol (must lock before V2 runs)

- **Fresh untouched holdout:** Build a new blind manifest outside V1's spent `candidates.csv` and `validation.csv`. Deliberately stratify by size so both `<= 65 KB` and `> 65 KB` papers appear in both `library` and `toolchain` tracks.
- **Pre-run human labels:** Record independent human passage labels (at least one reader other than the model) on the original papers *before* viewing model output. Any post-run dispute is recorded alongside the frozen label, never silently substituted into blind accuracy.
- **One-variable-at-a-time ablations:** Isolate (a) direct full context vs `rag` + `std/read`, and (b) context-size cutoff, holding prompt text and model constant.
- **Primary metrics:** Report per-check repeatability, whole-paper exact-score agreement, track-scoped ranking correlation across runs, and agreement against pre-run human labels (with displayed quote stability reported separately).
