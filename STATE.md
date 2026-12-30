# Paperweight: current thinking

Read [FINDINGS.md](FINDINGS.md) for results and limitations, [PRINCIPLES.md](PRINCIPLES.md) for expectations and [LOG.md](LOG.md) for the experimental record.

Paperweight measures which questions the author attempts to answer. Seven common points and three track-specific points each require a supporting quotation. Readers judge persuasion and merit.

## Frozen architecture ([paperweight.md](paperweight.md))

- Keep provider defaults, one decision per check and typed `adhoc` tools. Lua checks normalized quotation matches. Repeated trials measure variance; they never vote.
- Above 65,000 cleaned bytes, each worker gets the opening, outline, eight hybrid search hits and three further search or read calls. Shorter documents go directly to each worker.
- The scorer checks whether authors explain a deliberate omission. This is distinct from explaining why a smaller change would fail. The latter proved unstable.

## Verified benchmarks

- Calibration: 169 of 170 checks repeated, including 80 on synthetic variants. All 21 targeted changes and 219 unchanged comparisons matched predictions.
- Holdout: 84 of 90 checks repeated but only 3 of 9 scored papers kept the same total. Eligibility matched the original labels on 33 of 36 calls. We disputed one label after seeing the result. Every holdout document used direct reading.
- [Scores](scores.csv) describe one run on a selected sample. A one-point difference may disappear on rerun.

## Next steps

1. Use the six holdout disagreements for regression work. Reserve a fresh sample including large papers and collect independent passage labels before the next blind evaluation.
2. When approved by the investigator, vendor [paperweight.md](paperweight.md) into `wg21-paperflow/crates/paperweight/paperweight.md` (ensuring `rag` and `std` packs are registered in `app.rs`'s `PackRegistry`).
