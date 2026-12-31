# Blind Human Calibration Study: Instructions

## Purpose and Scope

This packet sets up an independent human calibration pass for a binary, quote-backed WG21 disclosure rubric (`RUBRIC-BLIND.md`). Automated runs can already be tested for repeatability without human labels, because repeatability only asks whether the same procedure returns the same answer twice; accuracy is a separate question that requires independent readers checking the underlying text before seeing any automated output. Participating in or coordinating this study registers willingness to measure an instrument, not endorsement of its rubric, its thresholds, or any conclusion drawn from its results.

Earlier evaluation work graded whole papers on a 0/1/2 scale with prose justifications, where three careful readers spanned nearly three points per paper on average and disagreed on most papers for the hardest criteria. This rubric replaces that single composite judgment with ten orthogonal binary coordinates (`yes`/`no`) over the same document, so a reviewer can record one disclosure as present and reject another without coupling the two decisions. Every positive mark rests on one contiguous verbatim passage rather than a summary essay, letting the paper's own text testify instead of an evaluator's paraphrase.

Checking a revised grader against an older grader can catch regressions, yet agreement with a prior version cannot establish that either version is correct. Wordings tuned while staring at a small set of familiar papers quietly overfit those papers' quirks and lose sight of what happens across the broader mailing. A fresh, blind human dataset supplies the missing denominator by establishing how closely independent readers themselves agree on these exact ten questions before any automated comparison is scored.

## Design of the Packet

The packet contains 16 WG21 documents drawn from recent and older mailings (spanning 5.5 KB to 77.5 KB), listed in a shuffled order in `manifest.csv` with no track tags, no difficulty hints, and no prior scores. It mixes ordinary, unremarkable submissions with short R0s, larger proposals, exploratory drafts, and non-proposals so that the sample cannot cherry-pick cases that flatter any evaluator. Any disagreement that looks unflattering to the rubric stays in the dataset beside the clean agreements, because dropping hard rows would turn a measurement into a demonstration.

Procedural neutrality governs the pass. Every document is evaluated against the exact same frozen text in `RUBRIC-BLIND.md`, applying the same threshold whether a paper comes from a first-time author, a veteran WG21 contributor, or a close colleague. Reviewers record any prior involvement, authorship overlap, or familiarity in the `prior_involvement` column of `triage-template.csv` so personal context stays separated from the recorded judgment rather than folded silently into the score.

The coordinator's and reviewers' commitment is deliberately narrow. Reviewers are not asked to evaluate technical merit, recommend committee votes, write narrative critiques, or redesign the rubric to resolve objections they notice. Completing one paper requires only a triage classification, up to ten binary marks with verbatim quotes, and optional one-line notes where a sentence sits on a boundary, keeping the workload small enough that an independent reader can finish cleanly without taking on the author's or designer's burden.

## Step-by-Step Protocol

### 1. Freeze the Snapshot and Protect Blinding

All 16 frozen Markdown snapshots live in `papers/` alongside their byte sizes, `wg21.link` URLs, and SHA-256 digests in `manifest.csv` and `manifest-hashes.json`. Pinning the exact bytes keeps comparisons reproducible across reviewers and machines, and checking any suspected formatting quirk against the canonical `wg21.link` document prevents a PDF-to-Markdown conversion artifact from being misread as a defect in the paper or the rubric. For example, automated PDF conversions occasionally wrap ordinary code tokens such as `::` in spurious HTML `<del>` tags; when that happens, reviewers note the artifact in `notes` and grade what the original document says. Reviewers should complete their own CSV copies independently before reading another reviewer's entries or discussing borderline papers, and no automated outputs should be consulted during the pass.

### 2. Copy the Templates and Triage Each Paper First

Each reviewer copies `triage-template.csv` and `checks-template.csv` to personal files named with a short reviewer handle (for example `triage-r1.csv` and `checks-r1.csv`). Before marking any of the ten checks, triage every document in `triage-template.csv` using the exact definitions in `RUBRIC-BLIND.md`: `not_proposal`, `early_design`, `library`, or `toolchain`, paired with track `none`, `library`, or `toolchain`, plus one contiguous 4-to-85-word verbatim `triage_quote`. Library-only additions, core-language or toolchain changes, exploratory drafts, and administrative documents obey different adoption constraints and caller costs, so keeping `library` and `toolchain` on separate tracks preserves distinctions that a single merged ranking would erase. For `not_proposal` rows, leave all ten rows for that paper marked `n/a` in `checks-<handle>.csv`; for `early_design` rows, complete all ten checks using the track matching `triage_track`.

### 3. Grade the Ten Binary Checks Independently

For every scored or `early_design` document, fill in all ten `criterion_id` rows in `checks-<handle>.csv` (`problem`, `quantitative_reach`, `alternatives`, `scope_restraint`, `adoption_cost`, `future_evolution`, `benchmarks`, `why_standard`, `checkable_artifact`, `field_experience`). For the final three IDs (`why_standard`, `checkable_artifact`, `field_experience`), apply the Library rule when `triage_track` is `library` and the Toolchain rule when `triage_track` is `toolchain`. The rubric distinguishes a bare claim that something is useful, widespread, or possible from a specific mechanism or checkable fact a reader can inspect: phrases such as "many users", "pure extension", or "can be added later" fail the rule unless the quote itself states the numeric figure, obstacle, reservation, or inspectable artifact required. Conversely, credit a weak or unconvincing argument whenever its verbatim quote explicitly satisfies every required clause and violates none of the exclusions, leaving judgments of persuasiveness strictly to readers.

### 4. Record Verbatim Quotes and Ambiguities

Mark `present` as `yes`, `no`, or `n/a`. For every `yes`, paste one contiguous verbatim passage of 4 to 85 words copied directly from the paper into `quote`; for every `no` or `n/a`, leave `quote` empty. Optionally record `confidence` (`high`, `medium`, or `low`) and set `ambiguity_flag` to `yes` when a sentence lands directly on a rule boundary (for example, a borderline exclusion, an earlier-revision comparison, or a citation that lacks a direct link). Preserving the exact boundary quote and flagging the hesitation gives the next revision a concrete, inspectable test case rather than flattening a real ambiguity into a clean boolean.

### 5. Validate Files and Report Disagreements Intact

Once two or more reviewers finish their files, the coordinator runs the offline checker from inside this folder:

```bash
python -X utf8 score_calibration.py --triage triage-r1.csv triage-r2.csv --checks checks-r1.csv checks-r2.csv
```

The script checks schema completeness, word counts, and normalized verbatim substring matches against `papers/`, then prints per-reviewer triage counts, pairwise agreement, exact multi-rater unanimity, and per-criterion disagreement breakdowns without touching any model or external service. Do not run consensus meetings to overwrite initial labels or vote disagreements away: a split between careful readers reveals exactly which degree of freedom the rubric leaves unconstrained, whereas a forced majority hides unstable premises behind a tidier number. Record any post-hoc discussion or revised interpretation separately in `rubric-feedback.md`, keeping the original blind CSVs frozen.

### 6. What This Dataset Can - and Cannot - Establish

A completed blind dataset establishes three narrow things: how consistently independent human readers apply each binary rule, where wording or track boundaries break down under real WG21 prose, and how closely an automated pass matches human readings on those specific disclosures (with quote overlap reported separately from binary agreement). It does not establish whether any proposal has technical merit, whether a facility belongs in the C++ standard rather than an independent library, or how a committee working group should vote. Keeping the evidence bound to what the protocol actually measures ensures a modest, durable result rather than an overclaimed score.

## Optional Feedback and Publication Terms

After finishing the blind CSVs, any reviewer who wishes may spend a few minutes filling in `rubric-feedback.md` - strictly optional, with zero expectation of exhaustive commentary. One concrete counterexample where a rule rewards the wrong passage, omits a real standardization trade-off, or forces an artificial binary choice is more useful than a broad critique, because it identifies the smallest premise the next revision would need to change. The bottom of `rubric-feedback.md` also asks each reviewer to record explicit publication terms (raw results retained, anonymized aggregate vs named attribution, and whether individual quotes or notes may appear in public writeups), ensuring that completing the study never grants implicit permission to speak on a reviewer's behalf.

## Deliverables to Return

- One completed `triage-<handle>.csv` per reviewer (16 rows, frozen before discussion)
- One completed `checks-<handle>.csv` per reviewer (160 rows, frozen before discussion)
- Output of `score_calibration.py` capturing validation errors, pairwise agreement, and raw disagreement counts
- Optional `rubric-feedback.md` (one per reviewer or one combined note) recording ambiguities, conversion artifacts, counterexamples, and publication consent
