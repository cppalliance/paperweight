# Paperweight V2 Rubric (Frozen Reviewer Copy)

This document freezes the exact triage definitions and ten binary criterion rules evaluated in this study (7 common checks + 3 track-specific checks). Criterion text is copied verbatim from the active specification so human judgments and automated runs test the exact same wording.

Every check is binary (`yes` / `no`). A `yes` answer requires **one contiguous verbatim quote** of 4 to 85 words copied directly from the document that, standing on its own, satisfies every required element and violates none of the exclusions. A `no` answer leaves the quote cell empty.

Do not judge whether an author's argument is persuasive, technically correct, or sufficient to justify standardization. Record only whether the paper explicitly supplies the disclosure asked for by the rule.

## Triage definitions

Classify each document before grading the ten checks:

1. Copy a verbatim supporting quote (4 to 85 contiguous words from the document showing either its explicit non-proposal or early-design role, or what C++ change it proposes). Check both the opening and the closing sections carefully.
2. Assign `triage_status`:
   - `not_proposal`: Administrative documents (meeting minutes, agendas, editor's reports, status surveys) and papers that explicitly state they **do not propose standardizing** the facility or **stop short of being a standards proposal** without sketching a design direction.
   - `early_design`: Exploratory, position, or problem-direction papers that explicitly state they are incomplete, starting a discussion, exploring a solution space, gathering early feedback, or not yet providing a full proposal AND have no formal `Proposed Wording` section. (If a mature paper contains a formal `Proposed Wording` section, classify it as `library` or `toolchain` even if an older introductory note mentions gathering feedback.)
   - `library`: Concrete proposal with design/specification for adding or changing only C++ standard-library headers, types, functions, or modules implementable in standard C++ without new core-language rules or compiler magic.
   - `toolchain`: Concrete proposal requiring core-language syntax, grammar, type-system, lifetime, preprocessor, or compiler-intrinsic changes that portable user-space C++ library code cannot implement alone (including hybrid language-plus-library proposals).
3. Assign `triage_track`:
   - `none` when `triage_status` is `not_proposal` (leave all ten checks `n/a`).
   - `library` when `triage_status` is `library`, or when `triage_status` is `early_design` and the explored direction is standard-library-only.
   - `toolchain` when `triage_status` is `toolchain`, or when `triage_status` is `early_design` and the explored direction requires core-language, compiler, or tooling changes.

## Procedure before marking any check

1. Scan the entire document (opening, motivation, design sections, appendices, conclusion, and References when verifying a cited implementation URL) for ONE contiguous verbatim passage (4 to 85 words) that, standing on its own, satisfies every required element and violates none of the exclusions in the rule.
2. Ignore Acknowledgements, Changelogs / Revision History, WG21 straw-poll tallies, and social-media/Discord polls. Ignore bare bibliography titles except where the rule explicitly allows an in-paper `References` entry cited from the body as an implementation or prototype.
3. Credit weak or flawed arguments if the quote explicitly states every required element, and never infer unstated claims. If no single 4-to-85-word contiguous quote satisfies every required element and exclusion on its face, mark `no` and leave `quote` empty.
4. For `not_proposal`, mark `n/a` for all ten checks. For `early_design`, complete all ten checks using the track matching `triage_track`.

## Criteria

### Common

#### Concrete problem (`problem`)

Does the paper state in PROSE a concrete programming problem, limitation, bug hazard, boilerplate burden, or inability to express something in CURRENT C++ WITHOUT this proposal? The single `quote` must state in prose what goes wrong or falls short in current C++ before this proposal exists. Exclude: (1) commented code listings alone with no prose stating the failure, (2) design tradeoffs internal to specifying the proposed feature itself, and (3) promises of what users will gain without stating a specific current-C++ problem.

#### Quantified reach (`quantitative_reach`)

Does the paper provide an explicit NUMERIC figure (digits or numeric counts/percentages, not words like 'many', 'popular', or 'billions') quantifying how many projects, repositories, files, call sites, bug duplicates, organizations, downloads, or users encounter the problem or use an equivalent facility in the wild? The single `quote` itself must contain that numeric reach figure. Exclude: (1) counts of competing libraries or proposals ('three popular libraries', 'five prior papers'), (2) runtime/compile-time/memory/size benchmark numbers, (3) syntax-breakage scans reporting zero collisions or rare edge-case token hits ('3 hits in 2.5 million files' checking parser breakage), and (4) WG21 straw-poll tallies, social-media/Discord polls, or numbers inside bibliography titles.

#### External competing alternatives (`alternatives`)

Does the paper compare its proposed design against at least one concrete ALTERNATIVE approach for the same problem - an external competing design, another WG21 proposal, an existing `std::` or ecosystem library/language facility, a modified existing `std::` type (vs adding a new type), or an earlier revision's distinct mechanism - AND state a concrete difference, tradeoff, limitation, or reason for preferring one over the other? The single `quote` must contain both the alternative and the stated tradeoff or reason. Exclude: (1) background history merely explaining how current C++ or a past adopted paper works without comparing a competing alternative, (2) citing a precedent solely to imitate it ('follow the example of X') with no rejected alternative or tradeoff, (3) internal naming, parameter, or spelling tweaks inside this proposal's own design, and (4) bare citations or bibliography entries without a stated comparison.

#### Deliberate exclusions (`scope_restraint`)

Does the paper explicitly identify a concrete related feature, capability, operation, or use case that THIS proposal DELIBERATELY OMITS, EXCLUDES, OR DEFERS from standardization right now, AND state a reason why it is left out (such as avoiding complexity, lacking usage experience, avoiding premature lock-in, avoiding overhead, or keeping the initial proposal minimal)? The single `quote` itself must state both what related capability is excluded/not proposed and why. Exclude: (1) rejecting an alternative syntax or design for a capability the paper DOES propose (that belongs to `alternatives`), (2) temporary bugs in a prototype that the authors plan to fix, (3) merely stating that the paper leaves existing standard library clauses unmandated or skips writing motivation/history, and (4) bare 'Future work' bullet lists that give no reason for excluding those items today.

#### Cost of this proposal (`adoption_cost`)

Does the paper explicitly acknowledge a genuine engineering cost, hazard, footgun, overhead, overload ambiguity, breaking case, rejected-input limitation, unimplemented prototype case, or measured implementation effort paid to adopt or use THIS PAPER'S OWN proposed design (including counterintuitive parse rules preserved for backward compatibility and omitted overload support on the proposed API)? Exclude: (1) criticisms, hazards, or tradeoffs of a REJECTED alternative design only, (2) positive claims that the design minimizes allocations or avoids virtual calls, and (3) unquantified claims that the proposal is 'zero-overhead', 'simple', or 'a pure extension'.

#### Future standard evolution (`future_evolution`)

Does the paper explicitly describe how adopting THIS PAPER'S proposed design affects a FUTURE change or compatibility constraint - EITHER (a) explaining the syntactic, semantic, ABI, overload, or rewrite/desugaring reason why adopting today's design forecloses, constrains, or keeps adding/relaxing a future C++ standard change compatible, OR (b) explicitly reserving a syntax slot, token, specifier, or character for a named future standard capability, OR (c) warning that an implementation/ABI choice made by this proposal cannot be changed later without breaking ABI? Exclude: (1) leveraging EXISTING C++ features available today (such as `std::optional` or user customization points), (2) choosing among pending unchosen design options for THIS proposal or stating an alternative design ('we could instead introduce...'), (3) explaining why a REJECTED or EXCLUDED feature is left out today (that belongs to `scope_restraint`), (4) noting an unrelated future feature could be used alongside this one, and (5) bare 'Future work' lists or asserting 'can be added later' without naming a reservation, ABI constraint, or compatibility mechanism.

#### Measured performance or build cost (`benchmarks`)

Does the paper report explicit NUMERIC empirical measurements (with digits) of execution time, throughput, latency, speedup ratio/percentage, memory footprint, binary/code/table size, or compilation time/implementation hours from running code or a compiler (favorable or unfavorable)? The single `quote` must contain the numeric measurement. Exclude: (1) Big-O notation ('O(1)', 'O(N)'), (2) repository/file/download/bug-duplicate reach counts or source-code collision counts, (3) prose without digits ('does not appear'), (4) arbitrary constants in sample code, and (5) WG21/social-media polls or numbers appearing only inside bibliography titles.

### Library

#### Why std:: over ecosystem (`why_standard` - library)

Does the paper explicitly state a concrete problem caused by leaving this facility outside `std::` or a concrete capability that ONLY `std::` inclusion provides (specifically: cross-library vocabulary interoperability or generic design obstructed by lack of a standard interface, ecosystem fragmentation across incompatible third-party types, inability of existing/proposed `std::` facilities to use a non-`std` type in their own standard specification/signatures, platform/OS/compiler hooks or vendor conformance fixes unavailable to portable libraries, or a stated dependency/policy barrier against third-party libraries)? The single `quote` itself must state that concrete obstacle or capability. Merely observing that custom implementations exist and saying 'there is not yet a standardized name or implementation' or 'we propose standardizing this utility' is `false`.

#### Checkable implementation (`checkable_artifact` - library)

Does the paper identify an existing C++ implementation or prototype of the proposed facility (or a direct C++ precursor library it adapts) with a concrete reference a reader can inspect (a repository/gist/Compiler Explorer URL, or a specifically named public C++ library)? In-paper `References` entries DO qualify ONLY when the body text cites that entry as the proposal's implementation or prototype (quote the `References` line holding the URL or the body reference naming it). Saying an implementation is planned or WIP without an inspectable link or named public C++ library, or mentioning an unnamed 'reference library implementation' with no URL or public name, is `false`. Do NOT fetch external links.

#### Reported usage experience (`field_experience` - library)

Does the paper report a concrete deployment, user behavior, user requests, operational problem, bug report, or design lesson observed from real-world usage of a SPECIFIC named C++ implementation or precursor library of this facility? The single `quote` itself must name or directly refer to that specific C++ library/implementation AND state WHAT happened, what users requested, or what lesson was learned. Exclude: (1) pure mechanism/performance claims describing how a container works without naming a deployment or user observation, (2) examples of bugs in existing `std` types before the proposed type existed (that is `problem`), (3) bare GitHub code-search file counts, and (4) bare repository links or bare assertions such as 'draws heavily from our field experience with X' or 'is very popular among game studios'.

### Toolchain

#### Why language or compiler change (`why_standard` - toolchain)

Does the paper explicitly state why existing C++ language constructs, preprocessor macros (including macro-based assertions), and user-space library techniques fall short (either something portable user-space library/macro code cannot express, verify, or guarantee without ODR/UB/visibility problems, or a concrete cost - such as compile-time throughput, code complexity, syntactic overhead, or broken overload resolution - imposed by library/macro workarounds)? The single `quote` itself must state that limitation or cost. Merely explaining how the proposed syntax works is `false`.

#### Checkable compiler or tooling prototype (`checkable_artifact` - toolchain)

Does the paper identify an existing prototype of the proposed feature (or a direct C++ precursor implementation it adapts) in an inspectable C++ compiler fork, branch, patch, Compiler Explorer link, experimental C++ compiler (such as Circle), or standalone C++ preprocessor/analysis/lookup tool with a URL or named public artifact? In-paper `References` entries DO qualify ONLY when the body text cites that entry as the proposal's prototype or implementation. Saying a compiler implementation is 'WIP' without a link/branch, linking only a demonstration of *current* C++ error behavior, or pointing only to other programming languages (Rust, Swift, Java, C), is `false`. Do NOT fetch external links.

#### Empirical lessons from practice (`field_experience` - toolchain)

Does the paper report a concrete empirical finding, limitation discovered, or design lesson observed from testing its C++ compiler/tooling prototype on code, from a shipping C/C++ vendor extension or precursor C++ library, or from how a specific analogous feature behaved in practice in C or another language? The single `quote` itself must state WHAT was observed, discovered, or learned (not merely a bare link to a prototype branch and not bare assertions like 'tons of other languages have this; it works').
