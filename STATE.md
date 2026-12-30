# Paperweight V2: current thinking

V1 is archived untouched in [2026-12-30-v1/](2026-12-30-v1/README.md) (git tag `v1` at `23fad97`). Read [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) for what V1 proved and where it fell short.

## Status (Entry 004)

`AGENTS.md`, `PRINCIPLES.md`, and `RUBRIC.md` are **LOCKED** by the principal investigator. Zero V2 model runs have executed.

- **Accepted constraints:** untouched provider `temperature`; typed `adhoc` stop tools (`quote` before `present`, Lua verbatim substring checks); single-pass only (no multi-sample voting); pause before any model run until PI signs off on `PRINCIPLES.md`, `RUBRIC.md`, or the holdout manifest.
- **Locked rubric highlights:** external-only `alternatives`; separate `library` and `toolchain` leaderboards; `scope_restraint` renamed honestly as deliberate exclusions (no minimality claim); four triage labels including `early_design` rendered checklist-only with zero score/prose; prose required for `problem`; proposed-design hazards only for `adoption_cost`; in-paper `References` followed when cited as implementation; named-library user requests accepted and pure mechanism claims rejected for `field_experience`.

## Remaining gate (no model runs yet)

1. Select and freeze a fresh stratified V2 holdout manifest (`holdout-v2.csv`) with `<= 65 KB` and `> 65 KB` papers in both `library` and `toolchain` tracks, plus `early_design` and `not_proposal` controls, excluding all 51 V1 IDs.
2. Record pre-run human passage labels on original holdout papers before any V2 model run.
