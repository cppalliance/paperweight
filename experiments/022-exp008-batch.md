---
name: exp022_exp008_batch
description: Run exp022_exp008_low sequentially over a shard of blinded WG21 papers
runvil: 0
prompts:
  - 022-exp008-low.md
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
  local raw = execute("022-exp008-low.md", { paper = entry.paper, context_mode = mode })
  local parsed = json.decode(raw)
  parsed.id = entry.id
  parsed.report = nil
  out[i] = parsed
end
return json.encode(out)
```
