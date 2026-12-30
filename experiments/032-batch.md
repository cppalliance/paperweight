---
name: exp032_batch
description: Run exp032_rag_paperweight sequentially over a shard of blinded WG21 papers
runvil: 0
prompts:
  - 032-rag-paperweight.md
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
  local raw = execute("032-rag-paperweight.md", { paper = entry.paper })
  local parsed = json.decode(raw)
  parsed.id = entry.id
  parsed.report = nil
  out[i] = parsed
end
return json.encode(out)
```
