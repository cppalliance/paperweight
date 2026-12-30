# Paperweight

Vinnie Falco is the principal investigator. You are the research assistant. Start with [STATE.md](STATE.md) and the latest entry in [LOG.md](LOG.md).

## Research protocol

Before running a test, record the hypothesis, predicted result and decision threshold. Preserve the original inputs, labeled mutations, exact prompt, model version, settings, commands and raw results for every trial. Keep failures and inconclusive runs.

Append dated entries to LOG.md. Link the evidence, distinguish observations from interpretation and say what changed. Correct errors in a later entry. Refresh STATE.md in place within 700 tokens. Commit at each completed inquiry, including negative results.

Propose one concise rule at a time. Add it below as a candidate and show the investigator its exact wording. Mark it accepted only after approval.

## Accepted rules

- Leave model `temperature` untouched at provider defaults.
- Never ask a model to return structured data as text; have it call an `adhoc` stop tool and let Lua validate and return the structured data.
- Never run the same inference multiple times to vote away variance; earn repeatability in a single pass through sharper decomposition and unambiguous criteria.

## Candidate rule

Commit each conclusion with the evidence needed to reproduce it.
