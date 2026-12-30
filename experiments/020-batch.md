---
name: exp020_batch
description: Run exp020_effort sequentially over WG21 papers with optional effort level
runvil: 0
prompts:
  - 020-effort.md
args:
  type: object
  properties:
    context_mode: { type: string, enum: [direct, rag, hybrid_dossier] }
    effort: { type: string, enum: [minimal, low, medium, high, xhigh] }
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
  local call_args = { paper = entry.paper, context_mode = args.context_mode }
  if args.effort then
    call_args.effort = args.effort
  end
  local raw = execute("020-effort.md", call_args)
  local parsed = json.decode(raw)
  parsed.id = entry.id
  parsed.report = nil
  out[i] = parsed
end
return json.encode(out)
```
