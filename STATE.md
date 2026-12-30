# Paperweight V2: current thinking

V1 is archived untouched in [2026-12-30-v1/](2026-12-30-v1/README.md) (git tag `v1` at `23fad97`). Read [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) for what V1 proved and where it fell short.

## Carried-forward constraints

- Untouched provider `temperature` (DeepSeek native default).
- Typed `adhoc` stop tools with `quote` before `present` and Lua verbatim substring verification.
- Single-pass execution; no multi-sample voting.
- Avoid subjective "which design is smaller" checks and context-free two-sentence snipping.
- Measure whole-paper exact-score agreement, track-scoped ranking stability, and agreement against pre-run human passage labels.

## Locked V2 decisions ([RUBRIC.md](RUBRIC.md), Entry 001)

- `alternatives`: external competing designs, prior WG21 proposals, or ecosystem approaches only.
- `why_standard` parity: report `library` and `toolchain` on separate leaderboards.
- `scope_restraint`: renamed honestly as deliberate exclusions; no minimality claim.
- Triage: four labels (`not_proposal`, `early_design`, `library`, `toolchain`).

## Remaining gate (no model runs yet)

1. Resolve the four edge-case defaults in [RUBRIC.md](RUBRIC.md) (`problem`, `adoption_cost`, `checkable_artifact`, `field_experience`) after prose review of the V1 holdout split quotes.
2. Select and freeze a fresh stratified V2 holdout manifest (including `> 65 KB` papers in both tracks) and record human passage labels before any V2 model run.

`PRINCIPLES.md` and `AGENTS.md` (including the pre-run sign-off rule, Entry 002) are approved. Commits and tag `v1` stay local until the holdout manifest is ready.
