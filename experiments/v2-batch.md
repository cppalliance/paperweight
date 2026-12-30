---
name: v2_batch
description: Run v2_ablation sequentially over a shard of blinded WG21 papers
runvil: 0
prompts:
  - v2-ablation.md
args:
  type: object
  properties:
    context_mode: { type: string, enum: [adaptive, direct, rag], default: adaptive }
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
local mode = args.context_mode or "adaptive"
local out = json.array()
for i, entry in ipairs(args.items) do
  local raw = execute("v2-ablation.md", { paper = entry.paper, context_mode = mode })
  local parsed = json.decode(raw)
  parsed.id = entry.id
  parsed.report = nil
  out[i] = parsed
end
return json.encode(out)
```
