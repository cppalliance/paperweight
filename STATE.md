# Paperweight V2: current thinking

V1 is archived untouched in [2026-12-30-v1/](2026-12-30-v1/README.md) (git tag `v1` at `23fad97`). Read [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) for what V1 proved and where it fell short.

## Carried-forward constraints

- Untouched provider `temperature` (DeepSeek native default).
- Typed `adhoc` stop tools with `quote` before `present` and Lua verbatim substring verification.
- Single-pass execution; no multi-sample voting.
- Avoid subjective "which design is smaller" checks and context-free two-sentence snipping.
- Measure whole-paper exact-score agreement, track-scoped ranking stability, and agreement against pre-run human passage labels.
- Pause before any model run until the PI signs off on `PRINCIPLES.md`, `RUBRIC.md`, and the holdout manifest.

## Locked V2 decisions ([RUBRIC.md](RUBRIC.md), Entries 001-003)

- `alternatives`: external competing designs, prior WG21 proposals, or ecosystem approaches only.
- `why_standard` parity: separate `library` and `toolchain` leaderboards.
- `scope_restraint`: renamed honestly as deliberate exclusions; no minimality claim.
- Triage: `not_proposal`, `early_design` (evaluated off-leaderboard as next-revision guidance), `library`, `toolchain`.
- Edge cases locked: prose required for `problem`; proposed-design hazards only for `adoption_cost`; follow in-paper `References` cited as implementation for `checkable_artifact`; named-library user requests accepted and bare mechanism claims rejected for `field_experience`.

## Remaining gate (no model runs yet)

1. Confirm `early_design` output format (checklist-only vs short generated prose) and confirm in-paper `References` only (no external paper fetching).
2. Select and freeze a fresh stratified V2 holdout manifest (including `> 65 KB` papers in both tracks) and record human passage labels before any V2 model run.
