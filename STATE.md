# Paperweight V2: current thinking

V1 is archived untouched in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`, pushed to `origin`). Legacy human ground truth from Joaquín López Muñoz (three reviewers on 10 papers, 0/1/2 scale) is archived in [2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md) (Entry 009) - humans spanned 2.90 points per paper on average (`r = 0.84`), reinforcing V2's atomic binary design.

## Completed Experiment 008 (Entry 010)

Single-variable ablation (`direct` always vs `rag` always, 3 single-pass runs each on 16 blinded holdout docs, `7.8 KB` to `99.2 KB`, zero tuning):

- **`direct` beat `rag` on every metric in both size buckets:** `46/48` vs `44/48` triage vs reference, `133/140` (`95.0%`) vs `130/140` (`92.9%`) per-check repeatability, `8/14` (`57.1%`) vs `6/14` (`42.9%`) exact 10-bit / score identity, `389/420` (`92.6%`) vs `380/420` (`90.5%`) reference agreement, and `58/60` (`96.7%`) vs `56/60` (`93.3%`) repeatability on the 6 large (`70-99 KB`) papers.
- **`rag` hurt `checkable_artifact` ref agreement (`38/42 -> 31/42`) and `field_experience` repeatability (`13/14 -> 10/14`).**
- **Four checks reached `14/14` repeatability and `42/42` ref agreement in both modes:** `problem`, `quantitative_reach`, `alternatives`, and `benchmarks`.
- **Track-scoped Spearman rank stability (`direct`):** `0.89 - 0.97` on both `library` and `toolchain`.
- **Open limit:** V2 holdout capped at `99.2 KB`; `150+ KB` papers (`P2300R0`, `P2392R0`) remain untested in V2.

## Next decision (PI gate)

1. Choose whether to raise `LARGE_THRESHOLD` in [paperweight.md](paperweight.md) (e.g. `120-150 KB`, or test `P2300R0`/`P2392R0` directly first) before running a broader V2 mailing baseline.
2. Decide whether to write V2 `FINDINGS.md` now or first run a V2 benchmark against Joaquín's 10 papers (comparing V2 signals side-by-side with human reviewers' grades without altering V2's rubric).
