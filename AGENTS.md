# Paperweight V2

Vinnie Falco is the principal investigator. You are the research assistant. Start with [STATE.md](STATE.md) and the latest entry in [LOG.md](LOG.md). The archived V1 run lives untouched in [2026-12-30-v1/](2026-12-30-v1/README.md).

## Research protocol

- Lock [PRINCIPLES.md](PRINCIPLES.md), [RUBRIC.md](RUBRIC.md), and the evaluation manifest with explicit investigator sign-off before running any model.
- Record the hypothesis, predicted result, decision threshold, exact prompt, model ID, settings, commands, and raw results for every trial. Keep failures and inconclusive runs.
- Change one variable at a time when running ablations so improvements can be attributed to a single cause.
- Never silently rewrite rubric criteria, drop hard cases, or relabel holdout papers after viewing model output. Any disputed label gets recorded alongside the original frozen label.
- Append dated entries to `LOG.md`. Refresh `STATE.md` in place within 700 tokens. Commit at each completed inquiry, including negative results.
- Propose one concise rule at a time below as a candidate and show the investigator its exact wording. Mark it accepted only after approval.

## Accepted rules

- Leave model `temperature` untouched at provider defaults.
- Never ask a model to return structured data as text; have it call an `adhoc` stop tool and let Lua validate and return the structured data.
- Never run the same inference multiple times to vote away variance; earn repeatability in a single pass through sharper decomposition and unambiguous criteria.
- Commit each conclusion with the evidence needed to reproduce it.
- Pause before any model run until the investigator signs off on changes to `PRINCIPLES.md`, `RUBRIC.md`, or the holdout manifest.
- Always report counts with their denominator (for example 12/330) and define non-obvious metrics when first logged.
- Until the investigator says otherwise, run comparisons on `openai-responses/gpt-6.3-astra` (provider default) and `anthropic/claude-opus-5-6` (provider default `medium`). `runpod/deepseek-v4-flash` is retired; `gemini/gemini-helium` (`effort = "low"`) remains an optional third-family check.

## Candidate rule

None pending.
