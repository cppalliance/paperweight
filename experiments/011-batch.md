---
name: exp011_batch
description: Run exp011_extreme_ablation sequentially over extreme-length WG21 papers
runvil: 0
prompts:
  - 011-extreme-ablation.md
args:
  type: object
  properties:
    context_mode: { type: string, enum: [direct, rag, hybrid_dossier] }
    items:
      type: array
      items:
        type: object
        properties:
          id: { type: string }
          paper: { type: string }
        required: [id, paper]
  required: [context_mode, items]
---

## Batch

```lua
local out = json.array()
for i, entry in ipairs(args.items) do
  local raw = execute("011-extreme-ablation.md", { paper = entry.paper, context_mode = args.context_mode })
  local parsed = json.decode(raw)
  parsed.id = entry.id
  parsed.report = nil
  out[i] = parsed
end
return json.encode(out)
```
