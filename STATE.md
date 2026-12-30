# Paperweight V2: current thinking

V1 is archived untouched in [2026-12-30-v1/](2026-12-30-v1/README.md) (git tag `v1` at `23fad97`). Read [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) for what V1 proved and where it fell short.

## Carried-forward constraints

- Untouched provider `temperature` (DeepSeek native default).
- Typed `adhoc` stop tools with `quote` before `present` and Lua verbatim substring verification.
- Single-pass execution; no multi-sample voting.
- Avoid subjective "which design is smaller" checks (failed four V1 rewrites) and context-free two-sentence snipping (hurt `checkable_artifact`).
- Measure whole-paper exact-score agreement, ranking stability, and agreement against pre-run human passage labels - not just per-check unanimity.

## Current gate (no model runs yet)

Review and lock [PRINCIPLES.md](PRINCIPLES.md) and the five open decisions in [RUBRIC.md](RUBRIC.md) with the principal investigator:

1. `alternatives` discrimination (35 of 35 in V1).
2. `why_standard` parity across library (5 of 18) vs toolchain (17 of 17).
3. `scope_restraint` vs minimality (rename honestly, test a new proxy, or drop).
4. Triage label for early-design exploratory papers (`not_proposal` vs `early_design`).
5. Fresh untouched holdout including papers over 65,000 bytes, human passage labels before scoring, and one-variable-at-a-time ablations.

Also review the two unvetted V1 passages flagged in [PRINCIPLES.md](PRINCIPLES.md) (direct vs indirect beneficiaries, and minimality framing).
