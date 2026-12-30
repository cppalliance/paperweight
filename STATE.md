# Paperweight: current thinking

Read [PRINCIPLES.md](PRINCIPLES.md) for our starting expectations. Log evidence that falls outside them and investigate it before revising the criteria.

Paperweight asks which questions a WG21 proposal attempts to answer. A weak answer counts. Readers judge truth, adequacy and whether to standardize. The public result must fit at a glance: one point per question, backed by an exact verbatim passage from the paper, with zero generated essay prose.

## What we have learned

- **Corpus and holdout ([Entries 000-010, 018](LOG.md)).** `candidates.csv` holds 37 R0 proposals (2015-2026); `controls.csv` holds 2 non-proposal scope controls (`P4240R0`, `P3038R0`). `validation.csv` holds 12 untouched documents (10 R0 proposals, 2 admin papers) reserved strictly for post-freeze evaluation.
- **Why legacy Paperweight varied.** Inspection of the prior 1,144-line prompt showed three variance sources: `temperature = 0.3` across `3 * nchunks * ncrit` calls, `0/1/2` quality grading ("assertion" vs "specifics"), and multi-section `top2` aggregation that penalized concise single-section evidence and yielded 1/10 exact run-to-run score agreement.
- **Boundary findings ([Entries 013-017](LOG.md)).** Splitting "evaluates against a requirement" from "fails a needed task" failed isolated agreement (`Entry 016`, `B1=110` vs `B2=111`) because performance constraints blur task and requirement. Merging into two bits (identifies narrower remedy; states its shortcoming) reached `9/9` isolated agreement (`Entry 017`).

## Active inquiry

1. **Entry 027/028 proved asymmetric absence re-prompting trades misses for false positives, and isolated remaining splits to `~2.1%` tail sampling on `>50 KB` papers at untouched `temperature = 1.0`.**
2. **Run Entry 029** (`experiments/029-whole-paper-v4.md`: `3` unbiased 1-turn quote-first votes per criterion, `33` calls/paper vs legacy `212`) three times across all 18 full documents (`54` full-paper runs). Target: `>= 98%` (`157/160`) per-criterion 3-run unanimity and `192/192` mutation specificity.
3. **If Entry 029 clears thresholds:** score the full 37-paper R0 corpus (`candidates.csv`), inspect score distribution, freeze the prompt, and evaluate once on the untouched 12-paper `validation.csv` holdout.
