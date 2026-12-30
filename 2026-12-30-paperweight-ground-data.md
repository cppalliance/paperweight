---
title: "Paperweight ground data (Papergate legacy 7-criterion human grades)"
date: 2026-12-30
received_from: "Joaquín López Muñoz"
received_by: "Vinnie Falco"
reviewers:
  - "Joaquín"
  - "Ion"
  - "Mungo"
source: "https://docs.google.com/spreadsheets/d/1DqSSq1XcKoqNp7V5Z0rSevJDDrbhKoh3vPw7lIKvw1o/edit"
source_snapshot: 2026-12-30
provenance: "Provided by Joaquín López Muñoz to Vinnie Falco on 2026-12-30 from prior Papergate/Paperweight research. Transcribed from the 'Papergate ground truth' Google Sheet snapshot of 2026-12-30, plus three recorded November 2026 runs of the legacy Paperweight tool (section 5.3) and derived agreement/evaluation summaries (sections 4 and 6). Covers seven legacy 0/1/2 whole-paper criteria across ten papers, distinct from V2's ten binary quote-verified disclosures."
---

# Paperweight ground data

Reference data for anyone, human or agent, working to improve Paperweight's grading. It holds the human ground truth for ten WG21 papers, how much the human reviewers agree with each other, and the scores earlier and current versions of the tool achieve against them, so that a change can be measured rather than judged by eye.

- **Source:** the "Papergate ground truth" Google Sheet, https://docs.google.com/spreadsheets/d/1DqSSq1XcKoqNp7V5Z0rSevJDDrbhKoh3vPw7lIKvw1o/edit (snapshot of 2026-12-30). Papergate is Paperweight's former name.
- **What is not in the sheet:** section 5.3, current Paperweight's results, comes from three recorded runs made in November 2026. Section 4's "one reviewer vs the other two" columns and section 6 are derived here. Everything else is transcribed from the sheet.

## Contents

1. [The task the reviewers were given](#1-the-task-the-reviewers-were-given)
2. [The ten papers](#2-the-ten-papers)
3. [Reviewer grades](#3-reviewer-grades)
4. [How much the reviewers agree](#4-how-much-the-reviewers-agree)
5. [Automated results to compare against](#5-automated-results-to-compare-against)
6. [How to evaluate a change](#6-how-to-evaluate-a-change)
7. [Appendix: Papergate v4 and v1 narrative outputs](#appendix-papergate-v4-and-v1-narrative-outputs)

## 1. The task the reviewers were given

Verbatim from the sheet's Instructions tab. These criterion texts are the frozen wording: the human grades below were given against exactly this text.

> You are reviewing several WG21 proposal papers to assess one aspect (and only this aspect), namely whether the paper justifies the need for the proposal to be standardized, as opposed to, for instance, living as a separate library or, in the case of language proposals, rely on library-based alternatives, etc.
>
> You are not supposed to assess the instrinsic quality of the proposal, only if the paper does the homework in terms of justifying is standardization merits.
>
> There are seven criteria you're asked to assess:

| key | criterion | text |
|---|---|---|
| `motivation` | Motivation (why it matters) | Describes the reason, motivation or justification for the proposal: what problem exists today and why it is worth solving. This is about the problem, not the solution: text that only explains how the proposed feature works does not count. |
| `audience` | Audience (who is affected) | Quantifies the usage or the size of the affected audience: counts, percentages, survey results, named codebases, download or telemetry figures, poll outcomes. Qualitative claims that something is 'common', 'widespread' or 'frequently requested', with no figure attached, do not count. |
| `prior_art` | Prior art (prior art and alternatives) | Identifies specific design alternatives, competing proposals, existing library facilities or prior art by name, and says how the proposal relates to them. Naming an existing implementation, a framework that solved the same problem, or another committee proposal that this design follows or diverges from all count here. This is about enumerating and comparing the alternatives; arguing that they are inadequate belongs to a different criterion. |
| `vehicle` | Vehicle (why the standard) | Explains why the C++ standard specifically is the right vehicle: why this must be in the language or the standard library rather than left to a third-party library, a compiler extension or a quality-of-implementation matter. Arguing that the feature is useful is not the same as arguing that it must be standardized. |
| `coordination` | Coordination (coordination and interoperability) | Identifies a concrete coordination problem that standardization would solve, or an interoperability opportunity it would enable: named parties who must agree, an ABI or vocabulary-type boundary across which independently written code must interoperate, or incompatible ecosystem conventions that a single blessed spelling would unify. Merely relating this design to another proposal, or noting that it follows another facility's conventions, does NOT count here - that is prior art. There must be a party who must agree or a boundary that must match. |
| `insufficiency` | Insufficiency (why a library will not do) | Shows why solutions outside the standard are insufficient, with specific technical reasons: something a user-space library provably cannot express, cannot do portably, or can only do at unacceptable cost. Mere preference, ergonomics or verbosity complaints, unsupported by a technical obstacle, do not count. |
| `implementation` | Implementation (implementation experience) | Describes implementation, field or deployment experience of this proposal or a close precursor: an existing implementation, a compiler branch, a shipped library, use in production code, measured results from that use. A promise or plan to implement does not count. |

Rating scale, per criterion, for the paper as a whole:

- **0:** the criterion is not addressed at all in this text.
- **1:** the criterion is addressed only by assertion: the claim is made but nothing supports it.
- **2:** the criterion is addressed with specifics: figures, names, comparisons, technical reasons or reported experience that a reader could check.

A paper's total is the sum of its seven grades, 0 to 14.

## 2. The ten papers

| paper | link |
|---|---|
| P3045R9 | https://wg21.link/p3045r9 |
| P2728R14 | https://wg21.link/p2728r14 |
| P0260R20 | https://wg21.link/p0260r20 |
| P1040R11 | https://wg21.link/p1040r11 |
| P3091R6 | https://wg21.link/p3091r6 |
| P2806R5 | https://wg21.link/p2806r5 |
| P3100R8 | https://wg21.link/p3100r8 |
| P2826R4 | https://wg21.link/p2826r4 |
| P2287R6 | https://wg21.link/p2287r6 |
| P2719R7 | https://wg21.link/p2719r7 |

## 3. Reviewer grades

Three reviewers (Joaquín, Ion, Mungo) graded each paper independently, as whole papers, with integer grades. "mean" is their arithmetic mean, the reference every automated result below is compared against.

**motivation**

| paper | Joaquín | Ion | Mungo | mean |
|---|---|---|---|---|
| p3045r9 | 2 | 2 | 2 | 2.00 |
| p2728r14 | 0 | 1 | 1 | 0.67 |
| p0260r20 | 0 | 1 | 1 | 0.67 |
| p1040r11 | 2 | 2 | 2 | 2.00 |
| p3091r6 | 2 | 2 | 2 | 2.00 |
| p2806r5 | 2 | 2 | 2 | 2.00 |
| p3100r8 | 2 | 2 | 2 | 2.00 |
| p2826r4 | 2 | 2 | 1 | 1.67 |
| p2287r6 | 2 | 2 | 2 | 2.00 |
| p2719r7 | 2 | 2 | 2 | 2.00 |

**audience**

| paper | Joaquín | Ion | Mungo | mean |
|---|---|---|---|---|
| p3045r9 | 1 | 2 | 2 | 1.67 |
| p2728r14 | 0 | 0 | 0 | 0.00 |
| p0260r20 | 0 | 1 | 1 | 0.67 |
| p1040r11 | 2 | 2 | 1 | 1.67 |
| p3091r6 | 1 | 1 | 0 | 0.67 |
| p2806r5 | 1 | 0 | 0 | 0.33 |
| p3100r8 | 1 | 2 | 1 | 1.33 |
| p2826r4 | 0 | 1 | 0 | 0.33 |
| p2287r6 | 0 | 0 | 0 | 0.00 |
| p2719r7 | 0 | 0 | 2 | 0.67 |

**prior_art**

| paper | Joaquín | Ion | Mungo | mean |
|---|---|---|---|---|
| p3045r9 | 1 | 2 | 1 | 1.33 |
| p2728r14 | 1 | 1 | 1 | 1.00 |
| p0260r20 | 2 | 2 | 2 | 2.00 |
| p1040r11 | 2 | 2 | 2 | 2.00 |
| p3091r6 | 1 | 1 | 2 | 1.33 |
| p2806r5 | 2 | 2 | 2 | 2.00 |
| p3100r8 | 2 | 2 | 2 | 2.00 |
| p2826r4 | 2 | 1 | 1 | 1.33 |
| p2287r6 | 2 | 1 | 1 | 1.33 |
| p2719r7 | 2 | 2 | 1 | 1.67 |

**vehicle**

| paper | Joaquín | Ion | Mungo | mean |
|---|---|---|---|---|
| p3045r9 | 2 | 2 | 1 | 1.67 |
| p2728r14 | 0 | 1 | 0 | 0.33 |
| p0260r20 | 0 | 0 | 0 | 0.00 |
| p1040r11 | 2 | 2 | 2 | 2.00 |
| p3091r6 | 0 | 1 | 0 | 0.33 |
| p2806r5 | 1 | 1 | 1 | 1.00 |
| p3100r8 | 2 | 2 | 1 | 1.67 |
| p2826r4 | 0 | 0 | 0 | 0.00 |
| p2287r6 | 1 | 0 | 0 | 0.33 |
| p2719r7 | 0 | 2 | 0 | 0.67 |

**coordination**

| paper | Joaquín | Ion | Mungo | mean |
|---|---|---|---|---|
| p3045r9 | 2 | 2 | 2 | 2.00 |
| p2728r14 | 0 | 0 | 0 | 0.00 |
| p0260r20 | 0 | 1 | 1 | 0.67 |
| p1040r11 | 0 | 2 | 2 | 1.33 |
| p3091r6 | 0 | 0 | 0 | 0.00 |
| p2806r5 | 0 | 0 | 1 | 0.33 |
| p3100r8 | 1 | 2 | 2 | 1.67 |
| p2826r4 | 0 | 0 | 1 | 0.33 |
| p2287r6 | 0 | 1 | 0 | 0.33 |
| p2719r7 | 2 | 2 | 1 | 1.67 |

**insufficiency**

| paper | Joaquín | Ion | Mungo | mean |
|---|---|---|---|---|
| p3045r9 | 0 | 0 | 1 | 0.33 |
| p2728r14 | 0 | 0 | 0 | 0.00 |
| p0260r20 | 0 | 1 | 0 | 0.33 |
| p1040r11 | 1 | 2 | 2 | 1.67 |
| p3091r6 | 0 | 1 | 0 | 0.33 |
| p2806r5 | 1 | 2 | 2 | 1.67 |
| p3100r8 | 1 | 2 | 0 | 1.00 |
| p2826r4 | 0 | 2 | 2 | 1.33 |
| p2287r6 | 1 | 0 | 1 | 0.67 |
| p2719r7 | 0 | 0 | 1 | 0.33 |

**implementation**

| paper | Joaquín | Ion | Mungo | mean |
|---|---|---|---|---|
| p3045r9 | 2 | 2 | 2 | 2.00 |
| p2728r14 | 2 | 2 | 2 | 2.00 |
| p0260r20 | 1 | 2 | 2 | 1.67 |
| p1040r11 | 2 | 2 | 2 | 2.00 |
| p3091r6 | 2 | 2 | 2 | 2.00 |
| p2806r5 | 2 | 2 | 2 | 2.00 |
| p3100r8 | 0 | 2 | 0 | 0.67 |
| p2826r4 | 0 | 1 | 1 | 0.67 |
| p2287r6 | 2 | 2 | 2 | 2.00 |
| p2719r7 | 0 | 1 | 0 | 0.33 |

**Total (sum of the seven criteria, 0 to 14)**

| paper | Joaquín | Ion | Mungo | mean |
|---|---|---|---|---|
| p3045r9 | 10 | 12 | 11 | 11.00 |
| p2728r14 | 3 | 5 | 4 | 4.00 |
| p0260r20 | 3 | 8 | 7 | 6.00 |
| p1040r11 | 11 | 14 | 13 | 12.67 |
| p3091r6 | 6 | 8 | 6 | 6.67 |
| p2806r5 | 9 | 9 | 10 | 9.33 |
| p3100r8 | 9 | 14 | 8 | 10.33 |
| p2826r4 | 4 | 7 | 6 | 5.67 |
| p2287r6 | 8 | 6 | 6 | 6.67 |
| p2719r7 | 6 | 9 | 7 | 7.33 |

The same data in long form, one row per paper and criterion, for loading into a script:

```csv
paper,criterion,Joaquín,Ion,Mungo,mean
p3045r9,motivation,2,2,2,2.0000
p3045r9,audience,1,2,2,1.6667
p3045r9,prior_art,1,2,1,1.3333
p3045r9,vehicle,2,2,1,1.6667
p3045r9,coordination,2,2,2,2.0000
p3045r9,insufficiency,0,0,1,0.3333
p3045r9,implementation,2,2,2,2.0000
p2728r14,motivation,0,1,1,0.6667
p2728r14,audience,0,0,0,0.0000
p2728r14,prior_art,1,1,1,1.0000
p2728r14,vehicle,0,1,0,0.3333
p2728r14,coordination,0,0,0,0.0000
p2728r14,insufficiency,0,0,0,0.0000
p2728r14,implementation,2,2,2,2.0000
p0260r20,motivation,0,1,1,0.6667
p0260r20,audience,0,1,1,0.6667
p0260r20,prior_art,2,2,2,2.0000
p0260r20,vehicle,0,0,0,0.0000
p0260r20,coordination,0,1,1,0.6667
p0260r20,insufficiency,0,1,0,0.3333
p0260r20,implementation,1,2,2,1.6667
p1040r11,motivation,2,2,2,2.0000
p1040r11,audience,2,2,1,1.6667
p1040r11,prior_art,2,2,2,2.0000
p1040r11,vehicle,2,2,2,2.0000
p1040r11,coordination,0,2,2,1.3333
p1040r11,insufficiency,1,2,2,1.6667
p1040r11,implementation,2,2,2,2.0000
p3091r6,motivation,2,2,2,2.0000
p3091r6,audience,1,1,0,0.6667
p3091r6,prior_art,1,1,2,1.3333
p3091r6,vehicle,0,1,0,0.3333
p3091r6,coordination,0,0,0,0.0000
p3091r6,insufficiency,0,1,0,0.3333
p3091r6,implementation,2,2,2,2.0000
p2806r5,motivation,2,2,2,2.0000
p2806r5,audience,1,0,0,0.3333
p2806r5,prior_art,2,2,2,2.0000
p2806r5,vehicle,1,1,1,1.0000
p2806r5,coordination,0,0,1,0.3333
p2806r5,insufficiency,1,2,2,1.6667
p2806r5,implementation,2,2,2,2.0000
p3100r8,motivation,2,2,2,2.0000
p3100r8,audience,1,2,1,1.3333
p3100r8,prior_art,2,2,2,2.0000
p3100r8,vehicle,2,2,1,1.6667
p3100r8,coordination,1,2,2,1.6667
p3100r8,insufficiency,1,2,0,1.0000
p3100r8,implementation,0,2,0,0.6667
p2826r4,motivation,2,2,1,1.6667
p2826r4,audience,0,1,0,0.3333
p2826r4,prior_art,2,1,1,1.3333
p2826r4,vehicle,0,0,0,0.0000
p2826r4,coordination,0,0,1,0.3333
p2826r4,insufficiency,0,2,2,1.3333
p2826r4,implementation,0,1,1,0.6667
p2287r6,motivation,2,2,2,2.0000
p2287r6,audience,0,0,0,0.0000
p2287r6,prior_art,2,1,1,1.3333
p2287r6,vehicle,1,0,0,0.3333
p2287r6,coordination,0,1,0,0.3333
p2287r6,insufficiency,1,0,1,0.6667
p2287r6,implementation,2,2,2,2.0000
p2719r7,motivation,2,2,2,2.0000
p2719r7,audience,0,0,2,0.6667
p2719r7,prior_art,2,2,1,1.6667
p2719r7,vehicle,0,2,0,0.6667
p2719r7,coordination,2,2,1,1.6667
p2719r7,insufficiency,0,0,1,0.3333
p2719r7,implementation,0,1,0,0.3333
```

## 4. How much the reviewers agree

Three people applying the same text disagree a lot on some criteria. This bounds what any grader can achieve: a tool cannot be expected to agree with the reviewers' mean much better than a single reviewer agrees with the other two.

| criterion | mean grade | SD within paper | reviewers who disagree | one reviewer vs the other two: MAE | r |
|---|---|---|---|---|---|
| motivation | 1.70 | 0.14 | 3/10 | 0.20 | 0.89 |
| audience | 0.73 | 0.42 | 8/10 | 0.60 | 0.50 |
| prior_art | 1.60 | 0.24 | 5/10 | 0.33 | 0.41 |
| vehicle | 0.80 | 0.33 | 6/10 | 0.47 | 0.75 |
| coordination | 0.83 | 0.38 | 7/10 | 0.53 | 0.71 |
| insufficiency | 0.77 | 0.51 | 9/10 | 0.70 | 0.48 |
| implementation | 1.53 | 0.24 | 4/10 | 0.33 | 0.83 |
| **total** | 7.97 | | | 1.70 | 0.84 |

Pairwise, on totals: Joaquín vs Ion: mean |difference| 2.70, r 0.76; Joaquín vs Mungo: mean |difference| 1.50, r 0.83; Ion vs Mungo: mean |difference| 1.60, r 0.81.

Column notes:

- **SD within paper:** the mean, over papers, of the standard deviation of the three reviewers' grades for that criterion. This is the sheet's "human SD within paper": how hard the criterion is for people to agree on.
- **reviewers who disagree:** papers on which the three grades are not all equal.
- **one reviewer vs the other two:** each reviewer's grades compared with the mean of the other two, averaged over the three reviewers. This is a rough human-level target. A tool compared with the mean of all three has a slight advantage, because a three-person mean is less noisy than a two-person one.

The sheet also notes that the reviewers' totals for a paper span 2.90 points on average (highest minus lowest reviewer).

What this means in practice:

- **motivation, implementation:** reviewers mostly agree. Errors here are tool errors.
- **audience, insufficiency:** reviewers disagree on 8 and 9 of the 10 papers, and a single reviewer correlates only about 0.5 with the others. Expect noisy results whatever the wording.
- **motivation, prior_art:** almost every paper gets 1.5 to 2 from the reviewers. With so little spread, correlation (r) is unstable and nearly meaningless; judge these two by bias and MAE.

## 5. Automated results to compare against

Papergate v4 and current Paperweight grade per section and then combine sections into a fractional paper grade; v1 gave only whole-number totals. Bias is tool minus reviewers' mean; MAE is the mean absolute error; r is the Pearson correlation across the ten papers.

### 5.1 Papergate v4 (run of 2026-09-20, in the sheet)

How v4 graded, from the sheet's notes:

- Section-based splitting; bookkeeping sections (revision history and similar) skipped by the grader.
- Within a section: the mean of 3 independent grader samples.
- Across sections: the mean of the two best sections ("top2"), except implementation, which takes the maximum, being existence-asserting rather than cumulative.
- The total is the sum of the seven criterion grades. The published verdict rounds the total to the nearest whole point and labels it (Adequate, Strong, Excellent, ...).

Grades:

| paper | motivation | audience | prior_art | vehicle | coordination | insufficiency | implementation | total | reviewers' total |
|---|---|---|---|---|---|---|---|---|---|
| p3045r9 | 2.00 | 1.50 | 2.00 | 2.00 | 2.00 | 1.00 | 2.00 | 12.50 | 11.00 |
| p2728r14 | 1.00 | 0.67 | 1.50 | 0.50 | 0.00 | 0.17 | 2.00 | 5.84 | 4.00 |
| p0260r20 | 2.00 | 0.00 | 2.00 | 1.50 | 0.33 | 0.50 | 2.00 | 8.33 | 6.00 |
| p1040r11 | 2.00 | 1.50 | 2.00 | 2.00 | 0.50 | 2.00 | 2.00 | 12.00 | 12.67 |
| p3091r6 | 2.00 | 0.67 | 2.00 | 0.00 | 0.00 | 0.17 | 2.00 | 6.84 | 6.67 |
| p2806r5 | 2.00 | 0.00 | 2.00 | 2.00 | 0.67 | 1.00 | 2.00 | 9.67 | 9.33 |
| p3100r8 | 2.00 | 1.33 | 2.00 | 1.33 | 1.00 | 1.00 | 2.00 | 10.66 | 10.33 |
| p2826r4 | 1.83 | 0.00 | 2.00 | 0.17 | 0.17 | 1.17 | 0.00 | 5.34 | 5.67 |
| p2287r6 | 1.00 | 0.67 | 0.00 | 0.00 | 0.33 | 0.00 | 2.00 | 4.00 | 6.67 |
| p2719r7 | 2.00 | 0.00 | 1.50 | 0.00 | 0.67 | 0.50 | 0.33 | 5.00 | 7.33 |

Agreement with the reviewers' mean (these figures match the sheet's "Human vs papergate v4" tab):

| criterion | bias | MAE | r |
|---|---|---|---|
| motivation | +0.08 | 0.28 | 0.36 |
| audience | -0.10 | 0.37 | 0.72 |
| prior_art | +0.10 | 0.40 | 0.37 |
| vehicle | +0.15 | 0.48 | 0.69 |
| coordination | -0.27 | 0.33 | 0.82 |
| insufficiency | -0.02 | 0.32 | 0.76 |
| implementation | +0.10 | 0.23 | 0.78 |
| **total** | +0.05 | 1.25 | 0.84 |

### 5.2 Papergate v1 (in the sheet)

v1 produced only whole-number totals.

| paper | v1 total | reviewers' total |
|---|---|---|
| p3045r9 | 14 | 11.00 |
| p2728r14 | 9 | 4.00 |
| p0260r20 | 12 | 6.00 |
| p1040r11 | 13 | 12.67 |
| p3091r6 | 11 | 6.67 |
| p2806r5 | 12 | 9.33 |
| p3100r8 | 14 | 10.33 |
| p2826r4 | 9 | 5.67 |
| p2287r6 | 5 | 6.67 |
| p2719r7 | 6 | 7.33 |

v1 totals against the reviewers' mean: bias +2.53, MAE 3.13, r 0.62.

### 5.3 Current Paperweight (not in the sheet)

Three runs of Paperweight made in November 2026, with the model `deepseek-v4-pro` served by vLLM. Same aggregation as v4: 3 samples per section averaged, then top2 across sections (max for implementation). In addition, every non-zero grade must cite a quote that is checked against the paper text; a sample whose quote is not found counts as 0. Grades below are the mean of the three runs.

| paper | motivation | audience | prior_art | vehicle | coordination | insufficiency | implementation | total | reviewers' total |
|---|---|---|---|---|---|---|---|---|---|
| p3045r9 | 2.00 | 2.00 | 2.00 | 1.61 | 2.00 | 1.22 | 2.00 | 12.84 | 11.00 |
| p2728r14 | 1.61 | 1.17 | 2.00 | 0.06 | 0.28 | 0.11 | 2.00 | 7.22 | 4.00 |
| p0260r20 | 1.83 | 0.50 | 2.00 | 0.67 | 0.56 | 0.33 | 2.00 | 7.89 | 6.00 |
| p1040r11 | 2.00 | 0.61 | 2.00 | 1.56 | 1.61 | 1.56 | 2.00 | 11.34 | 12.67 |
| p3091r6 | 2.00 | 0.06 | 2.00 | 0.00 | 0.00 | 0.11 | 2.00 | 6.17 | 6.67 |
| p2806r5 | 1.94 | 0.00 | 2.00 | 0.17 | 0.00 | 0.83 | 2.00 | 6.94 | 9.33 |
| p3100r8 | 2.00 | 2.00 | 2.00 | 1.22 | 1.11 | 0.44 | 2.00 | 10.78 | 10.33 |
| p2826r4 | 1.56 | 0.00 | 2.00 | 0.00 | 1.11 | 0.17 | 0.00 | 4.83 | 5.67 |
| p2287r6 | 1.06 | 0.61 | 0.61 | 0.00 | 0.00 | 0.00 | 2.00 | 4.28 | 6.67 |
| p2719r7 | 2.00 | 0.50 | 1.50 | 0.56 | 1.44 | 0.50 | 0.11 | 6.61 | 7.33 |

Agreement with the reviewers' mean:

| criterion | bias | MAE | r |
|---|---|---|---|
| motivation | +0.10 | 0.32 | 0.19 |
| audience | +0.01 | 0.54 | 0.54 |
| prior_art | +0.21 | 0.39 | 0.22 |
| vehicle | -0.22 | 0.35 | 0.85 |
| coordination | -0.02 | 0.29 | 0.87 |
| insufficiency | -0.24 | 0.47 | 0.46 |
| implementation | +0.08 | 0.26 | 0.79 |
| **total** | -0.08 | 1.56 | 0.77 |

On these ten papers, current Paperweight is further from the reviewers than v4 was on totals: MAE 1.56 against 1.25, r 0.77 against 0.84. By criterion, it is worse on audience (MAE 0.54 against 0.37) and insufficiency (0.47 against 0.32), better on vehicle (0.35 against 0.48) and coordination (0.29 against 0.33), and about level on the rest. Its low r on motivation and prior_art matters little: those two criteria have almost no spread (section 4).

Run-to-run variation, from the same three runs: the mean grade per criterion in each run, and the mean absolute change of a paper's grade between two runs.

| criterion | run 1 | run 2 | run 3 | mean change between runs |
|---|---|---|---|---|
| motivation | 1.78 | 1.87 | 1.75 | 0.08 |
| audience | 0.68 | 0.80 | 0.75 | 0.10 |
| prior_art | 1.83 | 1.80 | 1.80 | 0.02 |
| vehicle | 0.58 | 0.58 | 0.58 | 0.12 |
| coordination | 0.83 | 0.82 | 0.78 | 0.13 |
| insufficiency | 0.55 | 0.53 | 0.50 | 0.14 |
| implementation | 1.60 | 1.60 | 1.63 | 0.02 |
| **total** | 7.87 | 8.00 | 7.80 | 0.31 |

Per-paper totals by run: p3045r9 12.67/13.00/12.84; p2728r14 7.34/7.50/6.83; p0260r20 8.17/7.67/7.83; p1040r11 11.34/11.17/11.51; p3091r6 6.33/6.17/6.00; p2806r5 7.00/7.00/6.83; p3100r8 10.50/11.00/10.83; p2826r4 4.67/5.33/4.50; p2287r6 4.33/4.50/4.00; p2719r7 6.33/6.67/6.83.

## 6. How to evaluate a change

A recipe that makes results comparable with the tables above.

1. **Grade the ten papers** with the changed version, producing for each paper a grade per criterion on the 0 to 2 scale and a total.
2. **Compare against the reviewers' mean** (section 3, CSV): per criterion and for the total, compute bias, MAE and r, as in section 5.
3. **Compare against the baselines:** current Paperweight (5.3) is the version to beat; v4 (5.1) shows what has been achieved before. Section 4's "one reviewer vs the other two" columns show roughly where human-level agreement lies.
4. **Run it more than once.** A single run can move a paper's total by about 0.3 points (section 5.3) without any change to the tool. A difference between versions smaller than that is not evidence. Run each version at least twice.
5. **Be wary of small differences.** With ten papers, moving one paper's grade on one criterion by one step changes that criterion's MAE by 0.10. Differences of 0.05 to 0.10 in a criterion's MAE, or of a few hundredths in r, are noise.
6. **Don't tune to these ten papers alone.** Wording changes made while watching these scores will fit these papers' quirks. Before adopting a change, check that it doesn't change grades on other papers in ways a careful reader would disagree with.

Pitfalls seen in earlier work on this data:

- **Wording changes mostly move the level, not the ranking.** Several rewordings of audience and insufficiency (criterion text or guidance) raised or lowered grades across the board and reshuffled borderline papers, but did not improve correlation with the reviewers.
- **Totals are the most robust measure.** Per-criterion errors partly cancel and totals spread more across papers, so total r and MAE are steadier than any single criterion's.
- **Server caching can masquerade as a tool change.** On the vLLM server used for these runs, prefix caching changes answers slightly: a prompt the server has seen recently is answered from cached intermediate results, which can tip borderline grades differently from a freshly computed prompt. In yes/no grading tests on this server, cached prompts gave noticeably fewer positive answers than fresh ones. When comparing two versions, make sure both runs are fresh (for example, after a pod restart, or with prefix caching disabled), or the comparison can show differences the tool change did not cause.

## Appendix: Papergate v4 and v1 narrative outputs

The written reports each version produced for each paper, verbatim from the sheet, for seeing how the tool explains its grades and where its reasoning departs from the reviewers'. The v1 output for p2826r4 had a truncated "Verdict" label in the sheet, restored here.

### Papergate v4

#### p3045r9

*Verdict: Excellent (13/14)*

The paper offers substantial support for standardizing its proposed quantities and units library, with particularly strong evidence of real-world impact, a clear intended audience, and meaningful implementation experience. The case is thinnest where it needs to show that an external library cannot adequately serve the same need, since that argument leans on assertions about company policy and uniqueness rather than demonstrated limitations of non-standard solutions.

- The strongest support comes from concrete production reports of critical bugs prevented, such as warehouse robots misinterpreting dimensions and flight computers confusing velocity parameters, which grounds the need in real failures.

- The paper also establishes clear coordination value through built-in interoperability with existing types and the prospect of shared vocabulary types across organizations.

- The most glaring omission is a convincing demonstration that a non-standard library would be insufficient, since the claim that mp-units is uniquely comprehensive does not by itself show why standardization is required.


#### p2728r14

*Verdict: Adequate (6/14)*

The paper offers a mixed case for its own standardization, with solid grounding in prior art and implementation experience but much thinner support for the core motivations, affected audience, and necessity of a standard library facility. The strongest material concerns what has already been built and what it can replace, while the weakest area is the absence of any demonstrated coordination with existing Unicode or text-processing facilities.

- The paper's implementation experience is its most concrete asset, with a reference implementation and an experimental branch available for review.

- Its discussion of prior art and alternatives is well supported, including the relationship to removed `codecvt` facets and the Unicode substitution methodology.

- The claims about who is affected and why the problem matters rest largely on assertion rather than demonstrated need or evidence of widespread harm.

- The paper offers no established coordination or interoperability story with existing standard or ecosystem text-processing components.


#### p0260r20

*Verdict: Strong (8/14)*

The paper offers solid grounding for the core motivation, prior art, and implementation experience behind a standard concurrent queue, but it leaves the affected audience and the necessity of standardization over a library solution largely unargued. The thinnest parts are not technical feasibility but the case for who specifically needs this in the standard and why existing or third-party libraries cannot meet that need.

- The paper most convincingly establishes that concurrent queues are fundamental, that existing standard containers are unsuitable, and that prior implementations and proposals provide a meaningful foundation.

- It also demonstrates real implementation experience through a partial implementation and Boost's synchronized queue.

- The argument that the standard is needed because the concepts themselves are valuable is asserted but not tied to concrete users or interoperability requirements.

- The most glaring omission is any identification of who is affected, leaving the proposal without a clear constituency or demonstrated demand.


#### p1040r11

*Verdict: Excellent (12/14)*

The paper offers substantial support for standardizing `std::embed`, with most of the necessary case built on concrete performance comparisons, compiler implementation experience, and a clear account of existing alternatives. The thinnest part is coordination and interoperability: the paper gestures at a broad range of data formats and build-system interactions, but does not actually establish how the proposed facility would coordinate with those ecosystems.

- The strongest support is the demonstrated implementation experience in LLVM/Clang and GCC trunks, which shows the feature is more than a design sketch.

- The paper also convincingly establishes why a library-only solution will not do, citing measured superiority over optimized compiler builds and the platform-specific fragility of existing tool-based workarounds.

- The most glaring omission is the lack of established coordination and interoperability evidence, where the paper asserts broad applicability across data formats and build systems without showing how those integrations would work in practice.


#### p3091r6

*Verdict: Adequate (7/14, close to Strong)*

The paper gives a reasonably clear account of the problem with current map access and points to usable prior art and an implementation, but it leaves the central standardization rationale largely unargued. The thinnest parts are exactly where a proposal needs to be most persuasive: why this belongs in the standard, how it fits with existing and forthcoming library work, and why a non-member facility would not suffice.

- The strongest support is the explanation of why existing `operator[]` access is inadequate and what a simpler lookup expression should provide.

- The paper also establishes meaningful prior art through Python-style lookup and the cited Folly functionality, with an accompanying implementation and tests.

- The case for standardizing this as a member function is weakened by the admission that namespace-scope functions could provide the functionality, without showing why that route is insufficient.

- The most glaring omission is the absence of any established argument for why the standard should adopt this facility or how it coordinates with related standardization efforts.


#### p2806r5

*Verdict: Strong (10/14)*

The paper offers a reasonably strong case for why the feature is needed and why it cannot simply be a library facility, and it is grounded in concrete implementation experience. The support is thinnest around the affected audience and around the practical coordination story with the pattern matching work it repeatedly invokes.

- The clearest support comes from the working implementation in Clang and the linked compiler explorer examples, which show the proposed syntax is more than a sketch.

- The paper establishes the core motivation by showing that immediately invoked lambdas cannot express `break`, `continue`, `return`, or coroutine control flow from the enclosing context.

- The discussion of prior art and rejected spellings shows the design choices were made against real alternatives rather than in isolation.

- The most glaring omission is any account of who is affected by the problem or how broadly the need is felt across C++ users.


#### p3100r8

*Verdict: Strong (11/14, close to Excellent)*

The paper offers solid grounding for its standardization case in its motivation, prior art, and implementation experience, but it leaves several essential justifications asserted rather than demonstrated. The thinnest support concerns who is concretely affected, why the standard is the right vehicle, how the feature coordinates with existing practice, and why a library solution would be insufficient.

- The strongest support comes from the paper's clear explanation of why the problem matters and its demonstrated implementation experience across compilers and sanitizers.

- The paper also establishes credible prior art by building on Contracts as adopted for C++26 and referencing companion work with detailed wording and implementation commentary.

- The case for standardization is weakened by the absence of established evidence about who is affected and why standardization, rather than a library or existing tooling, is necessary.

- The most glaring omission is the lack of established coordination and interoperability evidence, since the claimed benefits of a shared contract-violation API are asserted without being shown to work with existing tools or user code.


#### p2826r4

*Verdict: Adequate (5/14)*

The paper gives a partial but uneven account of why this feature belongs in the standard, with its strongest material concentrated in motivation and comparison to existing work, while the case for standardization itself remains largely asserted rather than demonstrated. The thinnest areas are the absence of any affected-user analysis or implementation experience, and only brief, unsupported claims about why a library solution cannot suffice or how the feature would coordinate with existing practice.

- The paper clearly establishes why renaming or regrouping functions is a real problem in large codebases and why current workarounds fall short.

- It credibly situates the proposal against prior art such as parametric expressions and constexpr parameters, distinguishing the intended model.

- The claim that this cannot be done in a library rests on a few suggestive remarks about reference conversions and trampolines, but those are not developed into a persuasive technical argument.

- The most glaring omission is the complete lack of implementation experience or any discussion of who would be affected by the change.


#### p2287r6

*Verdict: Adequate (4/14)*

The paper offers only a thin case for standardization: its strongest evidence is implementation experience, while most of the rationale rests on brief, undeveloped claims. The thinnest areas are the absence of any discussion of prior art, why the standard is the right venue, or why a library solution cannot suffice.

- The paper does establish implementation experience, citing both a longstanding GCC extension and a prototype Clang implementation.

- The paper claims but does not establish why the feature matters, offering only a short example of designated initialization failing for a derived aggregate.

- The paper claims but does not establish who is affected or how the change would coordinate with existing practice, relying on a single anecdote about code breaking during a C++20 upgrade.

- The paper does not establish prior art, alternatives, the need for a standard change rather than a library solution, or why standardization is warranted at all.


#### p2719r7

*Verdict: Adequate (5/14)*

The paper gives a reasonably clear account of the problem it wants to solve and the existing workarounds, but it leaves several important parts of the standardization case largely asserted rather than demonstrated. The thinnest support is around who is concretely affected, why the standard is the right venue, and whether the design has been validated by implementation experience.

- The strongest support is the explanation of why type-specific allocation information matters and how current language mechanisms force awkward or unsafe workarounds.

- The discussion of prior art and alternatives is also well grounded, including existing customization points and an earlier design direction.

- The paper does not establish who the affected users or codebases are, leaving the scope and urgency of the problem vague.

- The most glaring omission is the lack of established implementation experience, since the only cited experience is a claim about simplifying lookup rather than evidence that the proposed mechanism works in practice.

### Papergate v1

#### p3045r9

*Verdict: Excellent (14/14)*

The paper offers substantial support for its own standardization, grounding its case in concrete production failures, comparisons with existing libraries, and a detailed account of how its safety model exceeds current alternatives. The support is thinnest where it leans on rhetorical examples rather than demonstrated interoperability or committee-facing integration details.

- The strongest support comes from the implementation experience and production feedback, which tie the proposed feature to real, high-stakes bug prevention across robotics, flight software, and energy calculations.

- The prior art section is also compelling because it shows specific, divergent behaviors among established units libraries, making a clear argument that only a standardized approach can resolve such inconsistencies.

- The most glaring omission is the lack of concrete evidence about how the proposed vocabulary types would actually coordinate with existing or planned standard library interfaces beyond the Mars Orbiter anecdote.


#### p2728r14

*Verdict: Strong (9/14)*

The paper offers concrete support in a few areas—implementation experience, prior art, and a standards rationale—but leaves several core parts of its standardization case unstated, particularly around interoperability and why a library solution would be insufficient. The thinnest support is for the asserted importance of the problem and for the claim that this belongs in the standard rather than in a standalone library.

- The strongest support is the existence of a reference implementation derived from a libstdc++ implementation detail, which grounds the proposal in real code.

- The paper also gives specific prior art and a concrete standards rationale tied to replacing deprecated `codecvt` functionality without exceptions.

- The most glaring omission is the absence of any discussion of coordination or interoperability with existing or planned Unicode and text facilities.

- The paper also does not address why a library would not be an adequate vehicle, leaving the standardization case incomplete.


#### p0260r20

*Verdict: Excellent (12/14, close to Strong)*

The paper offers a moderately supported case for standardization, with its strongest grounding in implementation experience and the existence of a concrete reference implementation, but it leaves several key justifications asserted rather than demonstrated. The thinnest support concerns who is actually affected and why a library-only solution would be insufficient, both of which are stated without evidence or elaboration.

- The availability of a partial implementation at a public repository provides the most concrete evidence that the proposed concepts are viable in practice.

- The argument for standardizing the concepts as a common specification across implementations is supported by reference to their use with non-standard queue implementations.

- The claim that bounded blocking queues are “very old and widely used” is asserted without examples, citations, or user testimony.

- The rejection of a library-only approach rests entirely on a statement about `deque`’s reference-returning operations, with no exploration of alternative library designs or why they would fail.


#### p1040r11

*Verdict: Excellent (13/14)*

The paper provides a reasonably concrete case for its own standardization, with the strongest evidence coming from implementation experience, prior art, and specific user pain points. The support is thinnest where the paper asserts broad relevance and interoperability without demonstrating coordination with other proposals or affected stakeholders.

- The paper points to an existing implementation and compiler patches, which grounds the proposal in practical experience rather than speculation.

- It cites specific, named users such as MongoDB and explains concrete failures of current approaches, including compiler memory overhead and platform-specific workarounds.

- The discussion of `#embed` as prior art is clear and helps situate why further standardization is being requested.

- The claim that a very large number of programmers attempt to include non-C++ data is asserted without evidence, leaving the breadth of affected users unsubstantiated.


#### p3091r6

*Verdict: Strong (11/14, close to Excellent)*

The paper gives a reasonably concrete account of the problem and points to existing practice, but it leaves several parts of the standardization case asserted rather than demonstrated, especially around who is affected and how the feature would fit with related library directions.

- The strongest support comes from the specific description of how current `map` and `unordered_map` interfaces force awkward `find`-based code.

- The reference to Folly’s `MapUtil.h` provides useful implementation experience and prior art.

- The discussion of alternative names shows some design deliberation, though it is brief.

- The most glaring omission is the lack of any coordination or interoperability discussion, leaving the relationship to existing lookup patterns and future associative-container evolution unaddressed.


#### p2806r5

*Verdict: Excellent (12/14, close to Strong)*

The paper gives a reasonably concrete account of why the feature is needed and how it fits into existing and forthcoming language work, but it leaves the affected audience almost entirely implicit. The strongest material concerns implementation experience, prior art, and the interaction with pattern matching, while the thinnest support is the absence of any discussion of who would use the feature or how broadly it would affect C++ programmers.

- The paper backs its standardization case most strongly with a working Clang implementation and a compiler explorer link, showing the proposal is more than a design sketch.

- It also grounds the feature in recognizable prior art, especially Rust’s `?` operator, and explains why immediately invoked lambdas cannot substitute for the proposed expression form.

- The discussion of coordination with the pattern matching proposal is specific and shows awareness of how the feature would interact with an active standardization effort.

- The most glaring omission is that the paper never addresses who is affected, leaving the expected user base and practical impact of the feature unstated.


#### p3100r8

*Verdict: Excellent (14/14)*

The paper grounds its standardization case in concrete evidence, from enumerating undefined-behavior wording in the standard to mapping existing sanitizer and compiler flags onto its proposed semantics. The support is broad across rationale, implementation experience, and interoperability, though the discussion of why a library solution is insufficient leans on cost rather than exploring whether a narrower standard facility could address the same need.

- The strongest support comes from implementation experience, where existing tools like `-ftrapv`, ASan, and UBSan are explicitly tied to the proposed semantics, showing the design is already partially realizable.

- The paper also makes a specific, quantified case for scope by counting 81 instances of explicit undefined-behavior language, which gives the standardization effort a clear target.

- The thinnest support is in the library alternative discussion, which asserts instrumentation is too expensive for production but does not address whether a standardized subset or opt-in library mechanism could satisfy the same goals without full language-wide adoption.


#### p2826r4

*Verdict: Strong (9/14)*

The paper offers a narrow but concrete rationale for standardization, mainly through examples showing how the feature would ease C API wrapping and avoid code duplication. The support is thinnest around motivation and real-world validation: it does not explain who needs this or why it matters beyond the examples, and the only implementation experience cited is an acknowledgment with no details.

- The strongest support is the specific claim that expression aliases avoid instantiating separate function bodies for different format strings, which directly addresses why a library solution would not suffice.

- The paper also gives a concrete prior-art comparison, noting that Parametric Expressions did not interact well with overload sets.

- The most glaring omission is the lack of any discussion of who is affected or why the problem matters to users at large.

- Implementation experience is asserted only through an acknowledgment, with no description of what was implemented, tested, or learned.


#### p2287r6

*Verdict: Adequate (5/14)*

The paper gives a partial account of why the limitation matters and what alternatives exist, but it leaves several standard proposal expectations unaddressed, so the case for standardization rests on a narrow base. The strongest material concerns the concrete incompatibility and the enumerated design approaches; the thinnest areas are motivation beyond a single anecdote and any discussion of implementation, interoperability, or why a library solution is insufficient.

- The paper supports the core problem with a specific language restriction and a concrete report of code breaking during a C++20 upgrade.

- It grounds the design discussion by laying out three potential approaches for designated initialization of the base class.

- It does not address implementation experience, standard wording impact, or coordination with existing rules.

- It asserts who is affected without broader evidence and never explains why a library-only solution would not suffice.


#### p2719r7

*Verdict: Adequate (6/14)*

The paper offers uneven support for its own standardization, grounding its technical motivation and prior-art connections in concrete examples while leaving several evaluative dimensions entirely unaddressed. The strongest material concerns why the feature is needed and why library-only solutions fall short, but the absence of discussion about affected users, implementation experience, and standardizing rationale leaves the case incomplete.

- The paper gives specific, credible reasons why knowledge of the allocated type matters for custom allocation functions and why existing library mechanisms cannot fill the gap.

- It connects the proposed wording to prior CWG issues, showing awareness of related standardization history and precedent.

- The discussion of global `operator new` replacement conflicts provides a useful, concrete interoperability concern, though it is not developed into a full coordination analysis.

- The paper does not address who is affected, what implementation experience exists, or why standardization is the right venue, leaving several core justification questions unanswered.
