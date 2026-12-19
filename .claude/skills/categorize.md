---
name: categorize
description: Move a note to its correct vault location, fix tags, deduplicate, or archive. Use when organizing, relocating, or cleaning up notes.
---

# Categorize / Move Note

## Step 1: Determine Destination

- **Learned FROM others** -> `1-Knowledge/[Topic]/`
- **Created BY user** -> `2-Notes/[Type]/`
- **Active project work** -> `3-Projects/[ProjectName]/`
- **Outdated/completed** -> `4-Archive/` or `4-Archive/Done/[ProjectName]/`
- **New idea / WIP** -> `0-Draft/`

Exception: a source clipping already in `1-Knowledge/Clippings/` stays there permanently. Organizing it means creating or updating a separate derived knowledge note and linking the two, not moving or replacing the clipping.

## Step 2: Pick Subfolder

**1-Knowledge:**
| Content | Folder |
|---|---|
| AI/ML, LLMs | `AI/` |
| Systems, cloud, DevOps, eBPF, GPU, parallel | `Systems/` |
| Programming languages, frameworks | `Programming/` |
| Accelerators, memory, TPU/GPU | `Hardware/` |
| History, historiography, primary sources, historical databases | `History/` |
| Algorithms, data structures | `Algorithm/` |
| Dev tools (Git, Docker, etc.) | `Tools/` |
| Philosophy, theory | `Philosophy/` |
| Literary analysis | `Literature/` |
| Mathematics | `Maths/` |
| Book reviews, reading notes | `Reading/` |
| Cheatsheets, quick reference | `References/` |
| Learning methods, frameworks | `Software/` |
| Web articles (permanent source archive) | `Clippings/` |

**2-Notes:**
| Content | Folder |
|---|---|
| Personal essays, book reviews, creative writing | `Blog/` |
| Technical tutorials, how-to, code examples | `TechBlog/` |
| Business analysis, industry research | `Business/` |
| Creative writing, long-form | `Writings/` |
| Personal tracking, misc | `Personal/` |

**4-Archive:**
| Content | Folder |
|---|---|
| Technical analysis, knowledge | `4-Archive/Knowledge/` |
| Personal notes, general learning | `4-Archive/Notes/` |
| Time-stamped (weekly logs, PhD, career) | `4-Archive/Historical/` |
| Completed projects | `4-Archive/Done/[ProjectName]/` |
## Step 3: Fix Tags

Use a few useful tags, usually one to three. Do not fill every category.
Remove duplicate tags and parent tags already covered by a child.
Keep properties small under `CLAUDE.md`; omit empty fields and routine source-check logs.

All tags: **lowercase**, `/` hierarchy, max 2 levels. Reuse the curated vocabulary for history, literature, and business. Elsewhere, create a second-level tag only when it is expected to recur or supports a stable query.

**Type Tags** (t/, fixed): `t/paper`, `t/clipping`, `t/note`, `t/blog`, `t/techblog`, `t/develop`, `t/writings`, `t/slides`

**Topic Tags** (no prefix) — first-level fixed, second-level open:
- `ai` — e.g. `ai/llm`, `ai/rag`, `ai/agent`, `ai/inference`, `ai/training`, `ai/vision`, `ai/rl`, ...
- `hardware` — e.g. `hardware/gpu`, `hardware/tpu`, `hardware/wafer`, `hardware/noc`, ...
- `systems` — e.g. `systems/compiler`, `systems/distributed`, `systems/os`, `systems/docker`, ...
- `algorithm` — e.g. `algorithm/ann`, `algorithm/graph`, `algorithm/optimization`, ...
- `programming` — e.g. `programming/cuda`, `programming/python`, `programming/cpp`, ...
- `history` — combine region, period, and purpose: `history/china`, `history/world`, `history/ancient`, `history/modern`, `history/contemporary`, `history/methods`, `history/sources`
- `philosophy` — e.g. `philosophy/greek`, `philosophy/religion`, ...
- `literature` — combine object and work mode: `literature/traditional`, `literature/webnovel`, `literature/history`, `literature/theory`, `literature/criticism`, `literature/genre`, `literature/skills`, `literature/research`
- `business` — examples include `business/governance`, `business/strategy`, `business/product`, `business/portfolio`, `business/operations`, `business/legal`, `business/finance`, `business/sales`, `business/customers`, `business/risk`
- `personal`, `maths`, `tools`

**Source Tags** (from/, open): `from/zotero`, `from/books`, `from/web`, ...

**Project Tags** (p/ prefix, open): `p/catalog`

## Step 4: Dedup & Cleanup

- Check duplicates via SHA-256 checksum (not just filename)
- Priority: Active Projects > Knowledge > Notes > Drafts > Archives
- Preserve every original clipping in `1-Knowledge/Clippings/`. When its content is integrated into topical knowledge, create or update a separate knowledge note and link it to the clipping; never move, delete, or replace the archived source as part of categorization.
- Move ordinary images and generated assets to the shared `Appendix/Projects/figures/` directory. Create `Appendix/Projects/<ProjectName>/` only for a genuine project bundle; do not create per-note figure folders or a temporary intake directory. Preserve short unambiguous wiki-links and add paths only to resolve duplicate filenames.
- Update `updated` timestamp in frontmatter after moving
- Remove agent execution boilerplate under `CLAUDE.md` → `Durable Note Content`. Inspect context; preserve source text, methods, real project status, and claim-specific uncertainty. Do not move removed boilerplate into another vault note.

## Step 5: Verify

After moving, run the linter on the new path:

```bash
python3 .claude/skills/scripts/lint_notes.py "<new path>"
```

Fix any errors before reporting done. See `.claude/skills/lint.md`.
