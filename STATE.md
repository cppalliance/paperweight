# Paperweight: current thinking

Read [PRINCIPLES.md](PRINCIPLES.md) for our starting expectations. Log evidence that falls outside them and investigate it before revising the criteria.

Paperweight asks which questions a WG21 proposal attempts to answer. A weak answer counts. Readers judge truth, adequacy and whether to standardize. The public result must fit at a glance: one point per question, backed by an exact verbatim passage from the paper, with zero generated essay prose.

## What we have learned

- **Corpus and holdout ([Entries 000-010, 018](LOG.md)).** `candidates.csv` holds 37 R0 proposals (2015-2026); `controls.csv` holds 2 non-proposal scope controls (`P4240R0`, `P3038R0`). `validation.csv` holds 12 untouched documents (10 R0 proposals, 2 admin papers) reserved strictly for post-freeze evaluation.
- **Why legacy Paperweight varied.** Inspection of the prior 1,144-line prompt showed three variance sources: `temperature = 0.3` across `3 * nchunks * ncrit` calls, `0/1/2` quality grading ("assertion" vs "specifics"), and multi-section `top2` aggregation that penalized concise single-section evidence and yielded 1/10 exact run-to-run score agreement.
- **Boundary findings ([Entries 013-017](LOG.md)).** Splitting "evaluates against a requirement" from "fails a needed task" failed isolated agreement (`Entry 016`, `B1=110` vs `B2=111`) because performance constraints blur task and requirement. Merging into two bits (identifies narrower remedy; states its shortcoming) reached `9/9` isolated agreement (`Entry 017`).

## Active inquiry

1. **Run Entry 023** (`experiments/023-whole-paper.md` via `023-batch.md`) three times on Runvil's live `default` model (`runpod/deepseek-v4-flash`, untouched temperature, `adhoc` stop tools) across 16 full documents (2 scope controls, 9 R0 proposals up to 175 KB, and 5 surgical full-paper mutations/decoys).
2. **Audit every split bit** across the 3 runs (`140` proposal-criterion pairs), refine or drop any temperamental criterion, expand across the full 37-paper R0 corpus, and freeze before touching `validation.csv`.
