---
name: exp030_batch
description: Run exp030_extract_verify sequentially over a shard of blinded WG21 papers
runvil: 0
prompts:
  - 030-extract-verify.md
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
  local raw = execute("030-extract-verify.md", { paper = entry.paper })
  local parsed = json.decode(raw)
  parsed.id = entry.id
  parsed.report = nil
  out[i] = parsed
end
return json.encode(out)
```
