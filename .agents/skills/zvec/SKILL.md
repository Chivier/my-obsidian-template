---
name: zvec
description: Search local Markdown by meaning or ranked keywords with Zvec-Grep. Use rg for exact matches, filenames and backlinks.
---

Run from the vault root. See [[Vault Retrieval]] for setup and scope.

```bash
search=.agents/skills/zvec/scripts/search.sh
bash "$search" status --check-ready
bash "$search" query '图书检索' --limit 5 --preview short
bash "$search" query --fts '馆藏' -g '3-Projects/**' --limit 5
```

Use setup once, then index. Refresh after batches with index or query --refresh wait.
Keep direct mode and local embeddings. Check freshness and failures.
Read current Markdown before citing or editing. Fall back to rg when results are weak.
