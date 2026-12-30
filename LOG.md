# Paperweight research log

## 2026-12-30 | 000 | Candidate selection

**Question.** Which papers could exercise a gate for new proposals at first submission?

**Method.** Sample WG21 mailing metadata via the WG21 papers MCP service. Choose substantial language or library facilities at R0, targeting three to five per year. Include Contracts, asynchronous execution and both pattern matching designs at the investigator's request.

**Record.** [Candidate manifest](candidates.csv) lists 38 distinct IDs across 2015 to 2026. To retrace selection, call `list_mailing_papers` for each distinct mailing and match the exact paper ID. Feature labels are shorthand. This is a purposive sample from selected mailings. An R0 may build on earlier papers.

**Decision.** Keep this list as the sampling baseline pending source review. The investigator reported score variation in the previous tool. Measuring that variation and labeling evidence coverage remain open.
