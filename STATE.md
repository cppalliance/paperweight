# Paperweight V2: current thinking

V1 is archived untouched in [2026-12-30-v1/](2026-12-30-v1/README.md) (git tag `v1` at `23fad97`, pushed to `origin`). Read [2026-12-30-v1/FINDINGS.md](2026-12-30-v1/FINDINGS.md) for V1 evidence and limits.

## Status (Entry 007)

`AGENTS.md`, `PRINCIPLES.md`, `RUBRIC.md`, [holdout-v2.csv](holdout-v2.csv), and [holdout-v2-reference-labels.json](holdout-v2-reference-labels.json) are **LOCKED**. Zero DeepSeek V2 model calls have run yet.

- **Built and syntax-checked (`runvil_check` ok):**
  - Production prompt: [paperweight.md](paperweight.md) (4 triage labels, checklist-only `early_design`, separate track labels, PDF ligature byte cleanup for `P1031R0`).
  - Controlled ablation harness: [experiments/v2-ablation.md](experiments/v2-ablation.md) + [experiments/v2-batch.md](experiments/v2-batch.md) (`context_mode`: `direct` vs `rag`, identical criteria tables verified by [build_v2_eval.py](build_v2_eval.py)).
  - Analyzer: [analyze_v2.py](analyze_v2.py) (tracks original CSV vs reference triage, per-check and whole-paper repeatability, track-scoped Spearman rank correlation, quote stability, and reference-label FP/FN).

## Next gate (awaiting PI greenlight to run DeepSeek V2)

1. Run **pre-registered Experiment 008** (one-variable ablation: `direct` vs `rag`, 3 independent single-pass runs per mode on the 16 blinded holdout documents).
2. Compare `direct` vs `rag` separately on `<= 65 KB` and `> 65 KB` buckets, then freeze the winning context mode in `paperweight.md` (no post-hoc tuning on the holdout) and report V2 `FINDINGS.md`.
