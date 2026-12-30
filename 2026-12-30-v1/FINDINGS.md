# Paperweight: Can a reader reproduce the score?

- Principal investigator: Vinnie Falco
- Research report: 30 December 2026
- Version studied: [Paperweight v5](paperweight.md), frozen at `e6121fa`

**Six of nine previously unseen proposals changed score across three runs.** Each moved by one point. The individual checks were much more stable: 84 of 90 gave the same answer every time. For a reader looking through a checklist, that distinction may be tolerable. For a committee sorting a mailing by score, a single point can change which paper gets attention.

The strongest result came from editing real papers. In all 21 trials where we added a specific kind of evidence, Paperweight awarded the intended point. All 219 other comparisons stayed unchanged, including a decoy that combined an impressive vote, an empty heading and a misleading citation. Those edits came from just two papers. They show that the instrument responds to the distinctions we designed it to recognize. The unseen papers show how much work remains before readers can rely on a ranking.

## What a point means

Consider two claims: “Several libraries supply their own version of this type” and “Callers must translate between those types whenever two libraries interact.” The first describes existing practice. The second identifies a cost of fragmentation. An author who connects that cost to a shared standard type has attempted to explain why WG21 should act. Whether the proposed type would actually solve the problem is for readers to decide.

That distinction defines Paperweight. The [principles](PRINCIPLES.md) describe what we think a first proposal should address. The score counts how many of ten questions the instrument found an answer to in the submitted document. A weak argument can earn a point. Ten pages on one subject earn the same point as a qualifying paragraph. A blank box means the scorer did not find a qualifying passage. The author may have answered elsewhere, or the scorer may have missed it.

The intended incentive is public disclosure. An author can improve the score by answering the published questions. The evidence behind each point gives readers something specific to challenge. This study tested the scoring mechanism. Whether publishing scores changes author behavior or committee priorities remains an open question.

## What the papers disclosed

We deliberately sampled substantial first revisions from selected WG21 mailings between 2015 and 2026. An R0 is the first revision under a paper number; it can follow years of work under other numbers. The sample supports comparisons within this collection, not estimates for WG21 as a whole or trends by year.

Of [37 candidates](candidates.csv), the scorer treated P1635R0 and P2685R0 as exploratory papers and scored 35. Both had been flagged as borderline before scoring. The [recorded scores](scores.csv) range from 2 to 9, with a median of 6. Each row represents one run. Nine rows use the first calibration run and 28 use a subsequent corpus run.

The seven common checks show a gap between discussing a design and documenting its consequences:

- **35 of 35** compared at least one alternative. An internal design choice qualifies. This point did not distinguish papers in the sample.
- **30 of 35** described a current problem, and **30 of 35** acknowledged a cost or limitation of the proposal. The cost check includes a limitation of a prototype. It is a much lower bar than estimating the burden of maintaining the facility.
- **27 of 35** named something deliberately omitted or deferred and gave a reason. Only **8 of 35** explained how adopting the proposed design would constrain or preserve a future option.
- **4 of 35** reported a numeric performance or implementation measurement. **2 of 35** quantified how widely the problem or an equivalent facility occurs.

The remaining three questions depend on how users could try the proposed facility. Among 18 library proposals, Paperweight credited 14 with an inspectable implementation, 7 with reported usage experience and **5 with a reason to prefer standardization over independent distribution**. Among 17 proposals requiring toolchain support, it credited 5 with an inspectable prototype, 9 with lessons from practice and **17 with a limitation of current language or library techniques**.

The last comparison is especially easy to misread. A library author has to explain what standard distribution changes. A language author can point to the cost of an existing workaround. Those are different questions. The fact that every toolchain paper earned the point could reflect the wording of the check as much as the authors' arguments. A shared total does not establish that the two tracks are equally demanding.

### Three cases that explain the numbers

**[P2900R0, Contracts](examples/P2900R0-verdict.md), 4/10.** In its introduction the paper explicitly directs readers to a companion paper for motivation and design history. Paperweight found a comparison with macro-based facilities but did not credit a concrete current problem. The score describes what a reader can find in this document. It cannot stand in for a review of the Contracts effort.

**[P1144R0, Object relocation](examples/P1144R0-verdict.md), 8/10.** The author explains how a customization point could become entrenched and recommends leaving heterogeneous relocation out. This earned the scope point. It did not earn the future evolution point, which asks about the consequences of adopting the design that remains. The same verdict cites one speedup for both a benchmark and a lesson from practice. Points count questions covered, not independent pieces of evidence.

**[P2300R0, Asynchronous execution](https://wg21.link/P2300R0), 8, 7, 7.** The paper says “the lack of a standard obstructs generic design.” Only the first run credited the standardization point. The CSV records 8 because it uses the first run, not because 8 was more representative. This was the only unstable check in the final calibration trial, even though the retrieval query included the wording of that very passage.

## How we tested repeatability

For each document we compared three separate executions. Each execution produced its own verdict. We never combined the three results into a score. A check counted as repeatable only when all three executions agreed. We also compared all ten answers together, their sum, and the text offered in support. These tests answer different questions.

### Calibration on papers we used to develop the prompt

The [final benchmark](whole-paper-fixtures-v3.json) contained nine original proposals, eight edited versions of two of those proposals, and two documents expected to fall outside the gate. All 57 classifications matched expectations. On the 17 scored inputs, 169 of 170 checks agreed across all three runs. Sixteen inputs kept the same ten answers.

The eight edited versions account for 80 of those 170 checks. Counting **only the nine originals**, 89 of 90 checks agreed and 8 of 9 papers kept their complete scorecards. The variants are useful controlled comparisons, but they add little diversity to the sample.

We added seven positive passages to copies of [P0661R0](https://wg21.link/P0661R0) and [P2662R0](https://wg21.link/P2662R0), one edit per copy. The edits covered standardization, benchmarks, reach, future evolution and deliberate exclusions. The eighth variant was the decoy. We compared each edited scorecard with its original in the same run. Seven edits times three runs give 21 intended changes. The other nine checks on each positive edit, plus all ten on the decoy, give 219 opportunities for an unintended change. Every comparison matched the prediction.

These are **synthetic statements**, including the survey and timing figures. Their purpose was to change the text in a known way. They are not findings about the facilities or claims made by the original authors.

### Validation on papers selected before tuning

We reserved [12 documents](validation.csv) using mailing metadata and obtained their text after freezing the prompt. The scorer assigned the same status to each document in all three runs. It agreed with the original proposal versus non-proposal labels on **11 of 12 documents**, or 33 of 36 classifications.

The exception was [P2481R0](https://wg21.link/P2481R0). The author presents a problem and several possible syntaxes, explicitly saying “I don’t actually have a solution for you.” On inspection we agreed with the scorer's decision to treat it as exploratory. That is a **post-run review of a disputed label**. The original comparison remains 33 of 36. Counting the revised label as a perfect blind result would overstate the test.

The nine papers that received scores had six disagreements, each on a different paper:

- **Experience:** P0274R0 scored 7, 6, 6. A description of how a container avoids allocation sometimes counted as a report of use. P1222R0 scored 4, 5, 5. The contested passage reported user requests for an API.
- **Cost:** P0683R0 scored 0, 0, 1. The passage explained how to preserve an existing parse. P4247R0 scored 4, 5, 5. The positive runs cited different consequences of overload choices.
- **Implementation:** P1950R0 scored 4, 5, 5. Two runs credited a reference implementation listed in the bibliography.
- **Current problem:** P3008R0 scored 4, 5, 5. One positive run cited a precondition that NaNs fail to meet. The other cited a code example illustrating the problem.

Thus **84 of 90 individual answers agreed, but only 3 of 9 complete scorecards agreed**. All six changes affected the total. Every holdout document used the direct reading path, so this test says nothing about retrieval on unseen large papers.

Even when an answer was consistently positive, the selected text varied. Of 39 checks credited on all three holdout runs, **15 returned exactly the same quotation** each time. This counts any difference in wording, punctuation, spacing or excerpt boundaries. Different quotations can support the same answer. The count measures stability of the displayed evidence, not its adequacy.

## What changed during development

The [research log](LOG.md) records the predictions and failures. Three decisions matter for interpreting the final score.

**We changed the question about minimality.** Asking whether a smaller remedy would suffice forced the model to decide what “smaller” meant. Was a fixed-capacity container a narrower proposal, or just a different implementation? Four formulations produced agreement between 75% and 87.5%. The replacement asks whether the author names a capability left out and explains why. It was stable on both final samples. It measures a different disclosure. A paper can explain why it omits one feature while proposing ten others it never justifies.

**We separated finding a passage from judging its merit.** On short passages, all 23 decisions matched the expected answers across three runs. On full documents, the initial version reached 127 of 140 unanimous decisions. Asking the model to reconsider every negative answer left agreement at 150 of 160, the same as the preceding version. Extracting short snippets and giving them to a separate reviewer reached 147 of 160. In the latter trial, the decoy changed an unrelated answer in two runs even though the scorer ignored the misleading numbers. Checking the full scorecard caught that failure.

**We let each question direct the search.** The frozen version uses Runvil with DeepSeek V4 Flash at provider defaults. For cleaned documents up to 65,000 bytes, each worker reads the paper directly. For larger documents, each gets an outline, up to 12,000 opening bytes, eight initial search hits and a budget of three further searches or line-range reads. The worker submits its decision through a typed tool. Lua checks that a positive quotation of 4 to 85 words occurs in the paper after normalizing case, whitespace and selected punctuation. It does not establish that the quotation supports the point. The length limit can also miss an argument spread across sections.

The final two calibration trials reached 166 and 169 unanimous decisions out of 170. We changed the search strategy, document cutoff and questions together. We also used troublesome passages to tune the prompt. These results cannot isolate the contribution of retrieval, establish an optimal size threshold, or predict agreement on new papers from a particular mailing.

## Implications for the mailing

**Use the checklist as a reading aid and treat a one-point difference as unresolved.** Confidence: high for this sample, because six of nine unseen scores moved by that amount. The data do not establish a safe ranking margin or an admission cutoff. Reproducing a decision also differs from getting it right. The study used controlled edits to test specific answers, but independent reviewers have yet to label all ten checks on the original papers.

The next useful test would freeze a new sample that includes large proposals, have independent readers mark qualifying passages before they see scores, and measure agreement separately for each track. It should retain disagreements about eligibility and compare the actual ordering of papers across runs. Confidence: high, because those measurements address the gaps between a reproducible checklist, a defensible score and a stable ranking.

## Reproducing the figures

The [calibration outputs](experiments/results/034), [holdout outputs](experiments/results/holdout) and [additional candidate outputs](experiments/results/corpus) are archived. The batch runs used [the instrumented v5 prompt](experiments/034-paperweight-v5.md) through [its batch wrapper](experiments/034-batch.md). The root prompt renders Markdown. The two standalone examples show that presentation.

From the repository root, with Python 3 and the original Markdown inputs:

1. Follow [SCREENING.md](SCREENING.md) to restore the candidate and control revisions. Obtain the exact IDs in `validation.csv` through WG21 MCP and save the unmodified Markdown under `.papers/validation/` using the same ID naming convention.
2. Run `python build_032.py` followed by `python build_final_eval.py`. These reconstruct the document identifiers and answer keys. The identifiers depend on the exact source text.
3. Run `python -X utf8 analyze_032.py 034` and `python -X utf8 analyze_holdout.py` to compare the archived executions. Run `python -X utf8 build_scores.py` to regenerate `scores.csv`.
4. To separate original calibration papers from variants, keep scored rows whose answer key has a null `base_id`. To check quote stability, group holdout rows by document and criterion ID, retain groups with three positive decisions, and compare the three decoded `quote` strings without normalization.

These steps recount saved results. Fresh inference may produce different passages or scores. The holdout has now been examined and can serve as a regression set in later work. A new blind test requires new documents.
