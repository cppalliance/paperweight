# Paperweight V2 Rubric (draft for sign-off)

Status: **draft - locked pending principal investigator decisions**. No V2 model evaluation may run until every open decision below is settled and signed off.

Every point is binary, single-pass, and backed by one verbatim contiguous quote verified in Lua via a quote-first `adhoc` stop tool (`quote` before `present`). Readers judge adequacy and merit.

## Carry-forward checks (from V1)

These checks had clear scope and strong stability in V1, with notes on the six V1 holdout disagreements (see [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md)) that still need explicit policy decisions before locking:

- `problem` (Concrete problem): Current-C++ limitation, hazard, boilerplate burden, or expressibility gap before this proposal exists. V1 note: on holdout P3008R0, one run quoted a code listing alone. Decide whether a commented code example without prose qualifies.
- `quantitative_reach` (Quantified reach): Explicit numeric figure quantifying affected projects, repositories, files, call sites, organizations, downloads, or users. Excludes counts of competing libraries, benchmarks, zero-collision syntax scans, and committee/social polls. Rare in V1 (2 of 35).
- `adoption_cost` (Cost of this proposal): Concrete engineering cost, overhead, ambiguity, breaking case, unimplemented prototype case, or measured effort of adopting this paper's own design. V1 note: holdout P0683R0 split on preserving an existing parse, and P4247R0 split on overload tradeoffs.
- `future_evolution` (Future standard evolution): Specific future C++ standard change plus the technical reason today's design forecloses it or preserves compatibility. Sparse in V1 (8 of 35).
- `benchmarks` (Measured performance or build cost): Explicit numeric empirical measurement of runtime, memory, binary size, compile time, or implementation hours. Sparse in V1 (4 of 35).
- `checkable_artifact` (Checkable implementation / prototype): Inspectable C++ library, repository, URL, compiler fork, Compiler Explorer link, or standalone C++ tool. V1 note: holdout P1950R0 split on a reference implementation listed in the bibliography. Decide whether a bibliography URL linked from body text counts.
- `field_experience` (Reported usage experience / lessons from practice): Concrete deployment, user behavior, operational issue, or design lesson observed from real use of a named C++ implementation or precursor (library track), or from a prototype/vendor extension/other language (toolchain track). V1 note: holdout P0274R0 split on a mechanism claim without deployment facts, and P1222R0 split on reported user API requests.

## Open decisions requiring PI sign-off

### 1. `alternatives` (V1 hit 35 of 35 - zero discrimination)

In V1, any internal design choice counted as a competing alternative, so every single scored R0 paper earned the point. Options:

- Narrow to **external competing designs, prior WG21 proposals, or existing ecosystem approaches** with an explicit comparison (excluding internal parameter/naming tweaks).
- Keep the broad V1 definition as a baseline sanity check, knowing it rarely separates papers.
- Replace it with a sharper question, such as whether the author states the requirements used to evaluate alternatives (connecting back to [PRINCIPLES.md](PRINCIPLES.md)).

### 2. `why_standard` track parity (V1 hit 17 of 17 toolchain vs 5 of 18 library)

In V1, `library` required explaining why `std::` beats independent third-party distribution, while `toolchain` credited any stated limitation or cost of existing C++ workarounds. Those are not equivalent bars, yet both fed the same `/10` total. Options:

- Report **track-scoped scores** separately (never ranking library and toolchain papers on one combined leaderboard).
- Tighten `toolchain` so it asks why portable library/tooling changes cannot solve the problem without modifying the ISO C++ standard (removing generic ergonomics complaints), then verify parity on the new blind set.
- Keep separate questions and label each track's point distinctly inside the checklist.

### 3. `scope_restraint` vs minimality

In V1, `narrower_remedy` ("why a smaller standard change would not suffice") failed four formulations at 75% to 87.5%. Replacing it with `scope_restraint` ("names something deliberately omitted/deferred and why") reached 100% repeatability in V1, but it measures **stated exclusions**, not whether the proposed remedy is minimal. Options:

- Keep `scope_restraint` and rename it honestly in `PRINCIPLES.md` and outputs as deliberate exclusions (dropping the claim that Paperweight checks minimality).
- Test a different objective minimality proxy in a controlled pilot before deciding.
- Drop the slot and use a nine-point rubric (or fill the slot with a separate high-value question from [PRINCIPLES.md](PRINCIPLES.md), such as benefit-reach justification or non-goal disclosure).

### 4. Triage boundary for exploratory papers

V1 caught P4240R0, P3038R0, P1635R0, P2685R0, N4850, N5007, and P2481R0 as `not_proposal`. Confirm whether early-design feedback papers without proposed wording should stay out of the scored mailing gate or receive a separate label (for example `early_design`).

### 5. Holdout and human-labeling protocol (must lock before V2 runs)

Before any V2 model evaluation:

- Build a **fresh untouched holdout** (V1's `validation.csv` is now spent and becomes a regression set only) that deliberately includes **large papers above 65,000 bytes** so both direct and `rag` paths are tested out-of-sample.
- Collect **human passage labels** (at least one independent reader besides the model) on original papers *before* looking at model outputs, so V2 measures human agreement as well as repeatability.
- Require **one-variable-at-a-time ablations** (for example direct full context vs `rag` vs context cutoff) so we know what actually causes any stability gain.
- Track **whole-paper exact-score agreement and ranking stability**, not just per-check unanimity.
