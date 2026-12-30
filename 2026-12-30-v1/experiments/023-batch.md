---
name: exp023_batch
description: Run exp023_whole_paper sequentially over a shard of blinded WG21 papers
runvil: 0
prompts:
  - 023-whole-paper.md
args:
  type: object
  properties:
    items:
      type: array
      items:
        type: object
        properties:
          id: { type: string }
          paper: { type: string }
        required: [id, paper]
  required: [items]
---

## Batch

```lua
local out = json.array()
for i, entry in ipairs(args.items) do
  local raw = execute("023-whole-paper.md", { paper = entry.paper })
  local parsed = json.decode(raw)
  parsed.id = entry.id
  parsed.report = nil
  out[i] = parsed
end
return json.encode(out)
```
