# Paperweight: current thinking

Read [PRINCIPLES.md](PRINCIPLES.md) for our starting expectations. Log evidence that falls outside them and investigate it before revising the criteria.

Paperweight asks which questions a WG21 proposal attempts to answer. A weak answer counts. Readers judge truth, adequacy and whether to standardize. The public result should fit at a glance: one point per question, with the passage behind each point available for inspection.

The investigator expects a sortable mailing and public checklist to encourage disclosure. That incentive effect is a hypothesis separate from whether the scorer works.

## Where we are

[Entry 000](LOG.md) records the 38 candidates. We have mailing metadata. Paper text, human labels and repeated trials come next. Prior reports of unstable scores motivate the study. We have yet to establish which techniques improve repeatability.

## Next experiment

1. Retrieve explicit R0 IDs from `candidates.csv` via the WG21 papers MCP service. Verify identity and scope, preserve source hashes and document exclusions. Reserve untouched papers for validation before tuning.
2. Start with one question: Does the author explain what standardization adds over leaving the facility in the ecosystem? Agree with the investigator on examples, expected labels, trial count and acceptance threshold before running.
3. Pair a human-checked original with separate edits: add a weak but explicit answer, add only a heading, add unrelated prose, then paraphrase the answer. Keep each edit traceable to its source. Attribute synthetic text to the experiment.
4. Repeat identical inputs. Compare each point and supporting quote across runs. Check whether intended edits flip the point and controls preserve it. Stable totals can hide swapped points. If results disagree, inspect the passages before revising the question. Keep validation papers untouched until the rubric is frozen.
