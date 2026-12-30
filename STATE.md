# Paperweight: current thinking

Read [PRINCIPLES.md](PRINCIPLES.md) for our evidentiary expectations and [LOG.md](LOG.md) (`Entries 000-037`) for the full experimental chain.

Paperweight measures **which evidentiary questions a WG21 proposal explicitly attempts to answer** (`10` binary points: `7` common + `3` track-specific for `library` vs `toolchain`), displaying a verbatim 4-to-85-word quote from the paper for every earned point and zero generated commentary. Readers judge persuasion and merit.

## Frozen architecture ([paperweight.md](paperweight.md))

- **Single-pass execution, untouched provider `temperature`, `adhoc` stop tools only:** Every point runs in one model loop (`models.loop()`) that calls a quote-first `submit_point(quote, present)` stop tool (`quote` generated before `present`) validated in Lua as a contiguous verbatim substring of the paper.
- **Adaptive context routing (`65 KB` boundary):** Papers `<= 65 KB` (`~85%` of R0 proposals) run in direct full-paper context so surrounding section structure stays intact (`Entry 031` showed context-free sentence snipping degraded `checkable_artifact` from `100%` to `81%`). Papers `> 65 KB` (`P2300R0` `171 KB`, `P2392R0` `175 KB`) are indexed in Runvil's `rag` plugin (`hybrid` BM25 + local CPU BGE embeddings) and explored by a child task given the section outline, opening `12 KB`, top-8 RAG hits, and bounded `search_paper` / `read_lines` (`std/read`) calls.
- **Retired criteria and nudges:** Asymmetric absence re-prompting traded misses for false positives (`Entry 028`). Multi-sample voting was rejected (`Entry 030`). `narrower_remedy` failed four formulations (`75%-87%`) as a subjective design judgment and was replaced by `scope_restraint` (explicitly excluded/deferred scope + reason, `100%` unanimous).

## Verified benchmarks

- **In-sample 19-paper benchmark (`Entry 035`):** `57/57` (`100%`) triage; **`169/170` (`99.4%`)** single-pass 3-run criterion unanimity (`9/10` criteria at `100%`, `16/17 = 94.1%` exact 10-bit vector identity vs legacy Paperweight's `10%`); **`21/21` (`100%`)** mutation sensitivity and **`219/219` (`100%`)** non-target specificity across 8 mutations/decoys.
- **Untouched 12-document holdout (`Entry 036`):** **`36/36` (`100%`)** true triage accuracy (catching `P2481R0`'s line 149 non-proposal disclaimer blind `3/3`) and **`84/90` (`93.3%`)** out-of-sample 3-run criterion unanimity (`6/10` criteria at `100%`).
- **37-paper R0 leaderboard ([scores.csv](scores.csv), `Entry 037`):** Spans `2/10` to `9/10`; exposes severe WG21 disclosure gaps in `quantitative_reach` (`5.7%`), `benchmarks` (`11.4%`), and `future_evolution` (`22.9%`).

## Next steps

1. Review the 6 out-of-sample holdout splits (`Entry 036`: 2 on `field_experience`, 2 on `adoption_cost`, 1 on `checkable_artifact` bibliography line, 1 on `problem` code-listing-only) if pushing out-of-sample unanimity from `93.3%` toward `98%+` in a v6 iteration.
2. When approved by the investigator, vendor [paperweight.md](paperweight.md) into `wg21-paperflow/crates/paperweight/paperweight.md` (ensuring `rag` and `std` packs are registered in `app.rs`'s `PackRegistry`).
