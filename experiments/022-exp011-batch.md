---
name: exp022_exp011_batch
description: Run exp022_exp011_low sequentially over WG21 papers
runvil: 0
prompts:
  - 022-exp011-low.md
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
  local raw = execute("022-exp011-low.md", { paper = entry.paper, context_mode = args.context_mode })
  local parsed = json.decode(raw)
  parsed.id = entry.id
  parsed.report = nil
  out[i] = parsed
end
return json.encode(out)
```
