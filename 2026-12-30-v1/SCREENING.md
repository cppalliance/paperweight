# Exploratory screen

Read the assigned `.papers/raw` Markdown files throughout, including appendices. Use section maps and inspect prose throughout long specifications. Keep every paragraph that could help a reader assess the case for a proposal, even a thin assertion. Read PRINCIPLES.md for examples, not a closed list. Include performance measurements with setup and comparisons, contrary evidence, experience, alternatives, constraints, code examples and tables needed to understand a claim. Keep ambiguous passages. Drop administrative matter, repetitive specification and pure syntax demonstrations where they add nothing. Preserve whole paragraphs and intact fences. Do not judge or summarize.

For each paper append whitespace-separated, ascending, disjoint inclusive line ranges (like `4-12 18-18`) to `ranges/PxxxxR0.txt` after the existing SHA-256. Use Python `utf-8-sig` and `splitlines()` for numbering. Use a bulk script for mechanical writes. Verify bounds. Leave commits, log and rendering to the coordinator.

To reproduce, obtain exact revisions in `candidates.csv` and `controls.csv` via WG21 MCP `get_paper_download_url`, save unchanged as `.papers/raw/PxxxxR0.md`, then run `python extract.py`. The ranges record editorial choices, not verified evidence labels. The script checks the source hashes and renders `.papers/extracts/` with source locations.
