# Paperweight V2 Rubric

Status: **core decisions locked; edge-case defaults and holdout manifest awaiting final PI sign-off**. No V2 model evaluation may run until this file, [PRINCIPLES.md](PRINCIPLES.md), and the fresh V2 holdout manifest are finalized.

Every point is binary, single-pass, and backed by one verbatim contiguous quote verified in Lua via a quote-first `adhoc` stop tool (`quote` before `present`). Readers judge adequacy and merit.

## Locked track and triage policy

- **Four triage labels:**
  - `not_proposal` - administrative documents, minutes, agendas, editor's reports, status surveys, and papers that explicitly disclaim proposing standardization (for example P4240R0, P3038R0).
  - `early_design` - exploratory or problem papers seeking feedback without proposed wording or a concrete solution (for example P1635R0, P2685R0, P2481R0). Excluded from scored leaderboards until a concrete proposal exists.
  - `library` - proposals implementable in standard C++ without new core-language syntax, semantics, or compiler intrinsics.
  - `toolchain` - proposals requiring core-language syntax, semantics, preprocessor, or compiler-intrinsic changes (including hybrid language-plus-library proposals).
- **Separate leaderboards:** `library` and `toolchain` proposals are reported on separate track-scoped lists and never merged into one combined ranking.

## Ten binary checks (7 common + 3 track-specific)

### Common checks

- `problem` (Concrete problem): Current-C++ limitation, hazard, boilerplate burden, or expressibility gap before this proposal exists. *Proposed default (confirm):* a code listing with comments illustrating the bug alone does NOT qualify; prose must state what goes wrong or falls short.
- `quantitative_reach` (Quantified reach): Explicit numeric figure quantifying affected projects, repositories, files, call sites, organizations, downloads, or users. Excludes counts of competing libraries, benchmarks, zero-collision syntax scans, and committee/social polls.
- `alternatives` (External competing alternatives - **locked**): Names at least one **external** competing design, prior WG21 proposal, or existing ecosystem approach (excluding internal parameter, spelling, or naming tweaks within the proposal) and states a concrete difference, tradeoff, limitation, or reason for preferring one over the other. Bare citations or bibliography entries are `false`.
- `scope_restraint` (Deliberate exclusions - **locked**): Names a concrete related feature, capability, operation, or use case that this proposal deliberately omits or defers from standardization right now, and states a reason why. Does NOT claim to measure minimality of what remains. Excludes temporary prototype bugs, rejecting alternatives for proposed capabilities, unmandated stdlib clauses, and bare future-work lists.
- `adoption_cost` (Cost of this proposal): Concrete engineering cost, overhead, ambiguity, breaking case, unimplemented prototype case, or measured effort of adopting this paper's own design. *Proposed default (confirm):* preserving backward compatibility of an existing parse is NOT an adoption cost unless the passage also states a hazard or burden imposed on users or implementers; explicit overload ambiguity or silent behavioral divergence IS a cost.
- `future_evolution` (Future standard evolution): Specific future C++ standard change plus the technical reason today's design forecloses it or preserves compatibility. Excludes current-standard customization points, QoI freedom, rejected/excluded features, unrelated future features, and bare "can be added later" assertions.
- `benchmarks` (Measured performance or build cost): Explicit numeric empirical measurement of runtime, memory, binary size, compile time, or implementation hours. Excludes Big-O notation, reach counts, syntax collision scans, sample constants, and polls.

### Library track (`library`)

- `why_standard` (Why `std::` over ecosystem): Concrete problem caused by leaving the facility outside `std::` or a capability only `std::` provides (cross-library vocabulary interoperability, fragmentation across incompatible third-party types, required use in other `std::` signatures, platform/OS/compiler hooks unavailable portably, or a stated dependency barrier). Bare "no standard name yet" statements are `false`.
- `checkable_artifact` (Checkable implementation): Inspectable C++ library, repository, gist, Compiler Explorer URL, or specifically named public C++ precursor library. *Proposed default (confirm):* a `References` / bibliography entry holding a repository URL counts ONLY when the body text cites it as a reference implementation or prototype of this proposal.
- `field_experience` (Reported usage experience): Concrete deployment, user behavior, operational problem, or design lesson observed from real use of a specific named C++ implementation or precursor library. *Proposed default (confirm):* performance claims describing how a container works without naming a deployment or user observation do NOT qualify; explicit user requests observed against a named shipping library (for example `boost::container::flat_set`) DO qualify.

### Language and toolchain track (`toolchain`)

- `why_standard` (Why language/compiler change): Why existing C++ language constructs, preprocessor macros, and user-space library techniques fall short (an expressibility/verification/ODR/UB obstacle or concrete workaround cost). Tracked separately from the library track.
- `checkable_artifact` (Checkable compiler/tooling prototype): Inspectable C++ compiler fork, branch, patch, Compiler Explorer link, experimental C++ compiler, or standalone C++ preprocessor/analysis tool. Same bibliography-URL default as above.
- `field_experience` (Empirical lessons from practice): Concrete empirical finding, limitation discovered, or design lesson observed from testing a C++ prototype, a shipping C/C++ vendor extension, or an analogous feature in C or another language.

## Holdout, labeling, and ablation protocol (must lock before V2 runs)

- **Fresh untouched holdout:** Build a new blind manifest outside V1's spent `candidates.csv` and `validation.csv`. Deliberately stratify by size so both `<= 65 KB` and `> 65 KB` papers appear in both `library` and `toolchain` tracks.
- **Pre-run human labels:** Record independent human passage labels (at least one reader other than the model) on the original papers *before* viewing model output. Any post-run dispute is recorded alongside the frozen label, never silently substituted into blind accuracy.
- **One-variable-at-a-time ablations:** Isolate (a) direct full context vs `rag` + `std/read`, and (b) context-size cutoff, holding prompt text and model constant.
- **Primary metrics:** Report per-check repeatability, whole-paper exact-score agreement, track-scoped ranking correlation across runs, and agreement against pre-run human labels (with displayed quote stability reported separately).
