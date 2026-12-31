# Paperweight V2: current thinking

V1 is archived in [2026-12-30-v1/](2026-12-30-v1/README.md) (tag `v1` at `23fad97`). `origin/master` is pushed through `c0d657e`. Read [FINDINGS.md](FINDINGS.md) for Experiments 008-038 (1,098 completed V2 single-pass doc/claim runs across 52 WG21 docs, 5.5 KB to 431 KB, 4 model families) plus the `<del>`/`<ins>` audit (Entry 040) and Joaquín's legacy ground data ([2026-12-30-paperweight-ground-data.md](2026-12-30-paperweight-ground-data.md)).

## Current shipped baseline ([paperweight.md](paperweight.md), [RUBRIC.md](RUBRIC.md))

- **Core:** Pure `direct` mode (zero `rag`/`std` packs), Markdown-prose `## Criteria` loaded verbatim via `prompt.section()`, PDF ligature cleanup (`clean_paper()` leaves `<del>`/`<ins>` untouched), full-paper triage + 10 parallel `GradeDirect` workers, quote-first `adhoc` stop tools.
- **Opt-in flags (both default `false`):**
  - `dual_clerk: true`: binds `roles.fast` to a second family at provider default (optional `secondary_effort` override, e.g. `"low"` for Helium); never votes, emits `[~]` contested flags.
  - `verify_claims: true`: parallel `VerifyDirect` full-paper pass annotating cited claims with `Context note (`verdict`): "<verbatim quote>"` (zero generated prose, never deletes claims).

## 52-doc champion pairing (Exp 038 - 47 unanimously scored, 156 runs/model)

- **`openai-responses/gpt-6.3-astra` (default):** 51/52 triage, **462/470 (98.3%)** rep, **40/47 (85.1%)** exact vec/score, 201/272 (73.9%) quote stab, 5/1,563 (0.3%) retries, `joaquin-10` `r = 0.675` / **`rho = 0.787`**.
- **`anthropic/claude-opus-5-6` (`medium` default):** **52/52 (100%)** triage, 455/470 (96.8%) rep, 33/47 (70.2%) exact vec/score, **202/270 (74.8%)** quote stab, **4/1,563 (0.3%)** retries, `joaquin-10` **`r = 0.730`** / `rho = 0.767`.
- **Cross-model agreement:** Astra vs Opus `med` **443/470 (94.3%)** (vs Helium `low`: 436/470 = 92.8%; Opus `med` vs Helium `low`: 441/470 = 93.8%).

## Latest audit (Entry 040 - negative result)

- [audit_diff_tags.py](audit_diff_tags.py): **0/5,839** benchmark quotes pulled real deleted wording diffs; all **27/5,839** quotes with literal `<del>` came from `tomd` false-`<del>` artifacts (`P3433R0` 21, `P2946R0` 6). All 5/17 benchmark docs with `<del>` before `Wording` are `tomd` PDFs. Leave `clean_paper()` unchanged; fix false `<del>` emission upstream in `tomd`.

## Next refinement options

1. Add **typed JSON output** alongside Markdown (staying in this repo until ready to port to `wg21-website`).
2. Run an end-to-end **`dual_clerk: true` + `verify_claims: true`** smoke test (`Astra + Opus 5.6 medium`) on `P2826R4` or `P3100R8`.
3. Investigate `tomd`'s false `<del>` emission in its own repo (outside `paperweight/`).
