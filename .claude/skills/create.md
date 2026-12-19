---
name: create
description: Create a new note in the Obsidian vault with proper template, frontmatter, tags, and placement.
---

# Create Note

## Workflow

1. **Start in `0-Draft/`** unless the destination is already clear. Bounded project execution stays in `3-Projects/<ProjectName>/`.
2. **Choose the template**. Use `Templates/Note.md` for general notes and `Templates/Project.md` for projects.
   Use `Templates/ArticleTemplate.md` for articles and `Templates/Clipping.md` for original clippings.
   Zotero Integration renders `Templates/ZoteroTemplate.md`. For manual notes, use this structure.
   ```markdown
   ---
   created: YYYY-MM-DD HH:mm
   updated: YYYY-MM-DD HH:mm
   tags: []
   ---
   Intro

   ## Heading 1

   ## References
   ```
3. **Keep frontmatter small**: default to `created`, `updated`, and list-form `tags`. Add fields only for a working query, required plugin, or useful source identity. Omit empty fields and source-check or refresh logs. Keep necessary report windows and successful cutoffs in a short body table.
4. **Use Obsidian wiki-links** `[[Homepage]]` for internal references
5. **Keep durable subject content** under `CLAUDE.md` → `Durable Note Content`. Put agent progress, tools, coverage counts, and routine checks in chat. Keep only claim-specific limitations that affect interpretation.

## Tag Rules

All tags: **lowercase**, `/` hierarchy, max 2 levels. Reuse `Appendix/tag.md`. Use a few useful tags, usually one to three; do not fill every category. Remove duplicates and parent tags already covered by child tags.

**Topic Tags** (no prefix) — first-level categories are fixed, second-level is open:
- `ai` — e.g. `ai/llm`, `ai/rag`, `ai/agent`, `ai/inference`, `ai/training`, `ai/vision`, `ai/rl`, ...
- `hardware` — e.g. `hardware/gpu`, `hardware/tpu`, `hardware/wafer`, `hardware/noc`, ...
- `systems` — e.g. `systems/compiler`, `systems/distributed`, `systems/os`, `systems/docker`, ...
- `algorithm` — e.g. `algorithm/ann`, `algorithm/graph`, `algorithm/optimization`, ...
- `programming` — e.g. `programming/cuda`, `programming/python`, `programming/cpp`, ...
- `history` — e.g. `history/china`, `history/world`, `history/methods`, ...
- `philosophy` — e.g. `philosophy/greek`, `philosophy/religion`, ...
- `literature` — e.g. `literature/traditional`, `literature/webnovel`, `literature/skills`, ...
- `personal`, `maths`, `tools`, `business` — e.g. `business/strategy`, `business/product`, `business/operations`, `business/legal`, `business/finance`, `business/sales`

**Type Tags** (t/ prefix, fixed): `t/paper`, `t/clipping`, `t/note`, `t/blog`, `t/techblog`, `t/develop`, `t/writings`, `t/slides`

**Source Tags** (from/ prefix, open): `from/zotero`, `from/books`, `from/web`, ...

**Project Tags** (p/ prefix, open): `p/catalog`

## Naming

- Descriptive titles with spaces (e.g., "Understanding Deep Learning Theory Note.md")
- Chinese and English both acceptable

## Verify

After creating the note, run the linter to confirm frontmatter and tags are valid:

```bash
python3 .claude/skills/scripts/lint_notes.py "<path to new note>"
```

Fix any errors before reporting done. See `.claude/skills/lint.md` for the full
issue-code reference.
