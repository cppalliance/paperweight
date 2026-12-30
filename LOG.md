# Paperweight V2 research log

## 2026-12-30 | 000 | Archive V1 and stage V2 rubric review

**Archive.** Tagged commit `23fad97` as `v1` and moved all tracked V1 files (except `.gitignore`) into [2026-12-30-v1/](2026-12-30-v1/README.md). Kept `.gitignore` and the gitignored `.papers/` raw cache at the repository root.

**Why restart at V2.** Review of [2026-12-30-v1/chat/skillgate-paperweight-markdown-documentation.md](2026-12-30-v1/chat/skillgate-paperweight-markdown-documentation.md) and [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) showed that V1 skipped PI sign-off on core rubric substitutions, bundled multiple prompt/architecture changes together between runs, shipped an uneven `why_standard` bar across tracks (17 of 17 toolchain vs 5 of 18 library), lacked papers over 65,000 bytes in the holdout, and lacked independent human labels on the original papers.

**High-confidence V1 findings carried forward:**
- Leave model `temperature` untouched at provider defaults (DeepSeek).
- Use typed `adhoc` stop tools with `quote` ordered before `present` and Lua verbatim substring checks instead of text-parsed structured output.
- Run one pass per check; never use multi-sample voting to hide variance.
- Subjective scope comparisons (`narrower_remedy`) repeatedly failed stability (75% to 87.5% across four rewrites).
- Context-free two-sentence snipping degraded `checkable_artifact` (100% down to 81.2%) because headers and surrounding context matter.
- Whole-paper exact-score agreement is far stricter than per-check agreement (V1 holdout: 84 of 90 checks vs 3 of 9 identical scorecards).
- Triage reliably separates non-proposals and exploratory papers from actionable proposals.
- `quantitative_reach`, `benchmarks`, and `future_evolution` are sparse in R0 papers and worth keeping as targets.

**V1 claims NOT carried forward as proven:**
- Do not treat V1's 169 of 170 calibration unanimity as production reliability (80 checks were synthetic edits of two papers used during tuning).
- Do not treat V1's `library` and `toolchain` `/10` totals as directly comparable.
- Do not treat V1's `scores.csv` as a safe ranking (6 of 9 unseen papers moved by one point).
- Do not treat the 65,000-byte RAG cutoff as optimal until ablated as a single variable.

**Current gate.** Drafted V2 [AGENTS.md](AGENTS.md), [PRINCIPLES.md](PRINCIPLES.md), [RUBRIC.md](RUBRIC.md), and [STATE.md](STATE.md). No V2 model runs may execute until the PI resolves the five open decisions in [RUBRIC.md](RUBRIC.md) and signs off on [PRINCIPLES.md](PRINCIPLES.md).
