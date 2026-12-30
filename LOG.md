# Paperweight research log

## 2026-12-30 | 000 | Candidate selection

**Question.** Which papers could exercise a gate for new proposals at first submission?

**Method.** Sample WG21 mailing metadata via the WG21 papers MCP service. Choose substantial language or library facilities at R0, targeting three to five per year. Include Contracts, asynchronous execution and both pattern matching designs at the investigator's request.

**Record.** [Candidate manifest](candidates.csv) lists 38 distinct IDs across 2015 to 2026. To retrace selection, call `list_mailing_papers` for each distinct mailing and match the exact paper ID. Feature labels are shorthand. This is a purposive sample from selected mailings. An R0 may build on earlier papers.

**Decision.** Keep this list as the sampling baseline pending source review. The investigator reported score variation in the previous tool. Measuring that variation and labeling evidence coverage remain open.

## 2026-12-30 | 001 | Starting position

**Design decision.** Record [our expectations](PRINCIPLES.md) before labeling papers. Both kinds of proposal should explain what standardization changes. We expect different opportunities to gather experience because trying a compiler fork can require replacing a project's toolchain. This is a starting assumption. Future entries will track passages that challenge it or reveal forms of evidence we missed.

## 2026-12-30 | 002 | Reach of the benefit

**Design decision.** The investigator identified a gap: evidence of a large gain for one organization says little about who else benefits. We added reach, magnitude and the effect of wider adoption to [the principles](PRINCIPLES.md). Counting only direct users could understate the reach of infrastructure such as allocators. Readers decide whether the reach warrants standardization.
