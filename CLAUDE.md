# AGENTS.md / CLAUDE.md

This is the operational entry point for this Obsidian vault. `AGENTS.md` is a relative symlink to this file, so maintain one shared guide.

Edit `CLAUDE.md` in place and preserve the `AGENTS.md` symlink. Shared retrieval instructions live in `.agents/skills/zvec/`; `.claude/skills/zvec` and `.codex/skills/zvec` both link there.

## Sources Of Truth

- This file contains the rules that always apply.
- Read [[Appendix/folders|Appendix/folders.md]] when placement, folder structure, project archiving, or assets are involved.
- Read [[Appendix/tag|Appendix/tag.md]] when choosing, adding, or migrating tags.
- Use `.claude/skills/create.md`, `.claude/skills/categorize.md`, and `.claude/skills/lint.md` for the detailed task procedures.
- For local retrieval, follow [[Appendix/Workflows/Vault Retrieval]] and `.agents/skills/zvec/SKILL.md`.
- For academic papers, read [[Appendix/Workflows/Paper Workflow]] and [[Appendix/Workflows/Paper Evidence Checklist]] before acting.
- For meeting recordings, transcripts, AI summaries, or minutes, read [[Appendix/Workflows/Meeting Minutes Workflow]] before acting.

If a helper disagrees with this file, follow this file and then synchronize the helper.

## Operating Rules

- Preserve user edits and existing note content. Move, rename, or rewrite only what the task requires.
- Treat `1-Knowledge/Clippings/` as a permanent source archive. When organizing a clipping into topical knowledge, keep the original clipping in `Clippings/`, create or update a separate derived knowledge note, and link the two; do not move, delete, or replace the archived clipping.
- Do not reorganize `.obsidian/`, `.git/`, `.stfolder/`, `.trash/`, `.taskmaster/`, `.claude/`, `.codex/`, or `.agents/` as note content.
- Keep the Claude-facing and Codex-facing setup synchronized unless the user explicitly asks to split them.
- Use Obsidian wiki-links for internal references and normal Markdown links for external URLs. Prefer the shortest unambiguous wiki-link; add a path only to resolve duplicate names.
- Chinese and English filenames are both acceptable. Prefer stable, descriptive names over generic `_index.md`, `Untitled`, or `Pasted image` names.
- Every Markdown note under a managed note root must start with valid `created`, `updated`, and list-form `tags` frontmatter.
- Preserve `created`; update `updated` when changing note content or location.
- Keep binary and generated assets out of the vault root and managed note roots.
- Keep bulk storage, backups, and rebuildable data out of Git. Read [[#Git And Storage]] before you stage binaries or compact the repository.

## Links In Agent Responses

Use an absolute file link for each local Markdown note in a response.
When the local bridge is available, add an adjacent Obsidian link for the same note.
Use this format for notes you create, edit, move, or ask the user to open.

- Run commands from the current vault root. Never copy a path or vault name from another machine.
- Check the optional bridge with `python3 .claude/skills/scripts/obsidian_link_bridge.py status`.
- If requested, start it in a dedicated terminal with `python3 .claude/skills/scripts/obsidian_link_bridge.py serve`.
- Generate each link with `python3 .claude/skills/scripts/obsidian_link_bridge.py url 'Homepage.md'`. Substitute the actual relative note path.
- Use the exact local HTTP URL. The bridge redirects to Obsidian and accepts only existing Markdown files inside this vault.
- If unavailable, return the file link alone. Never route private paths through an external redirect service.
- Do not generate bridge links for directories or external files. Keep wiki-links inside notes.

## Vault Map

| Root | Purpose |
| --- | --- |
| `0-Draft/` | Unclear, raw, clipped, or unfinished material |
| `1-Knowledge/` | Learned knowledge, papers, tutorials, and references |
| `2-Notes/` | The user's essays, analysis, reflections, and creative output |
| `3-Projects/` | Active bounded projects and their technical source of truth |
| `4-Archive/` | Inactive material and completed projects |
| `Appendix/` | Assets, source collections, exports, and support files |

The five managed note roots are `0-Draft/` through `4-Archive/`. `Templates/`, `Day Planners/`, and `Homepage.md` retain their existing support roles.

## Where new notes come from and where they go

Read [[Appendix/folders]] before routing an incoming note.
The creation method sets the initial location. The note's purpose determines its final location.

| Source | Initial location | Next step |
| --- | --- | --- |
| Ordinary new note | Current folder | Check its purpose before filing |
| QuickAdd inbox or unfinished writing | `0-Draft/` | Find an existing destination or file by purpose |
| Core daily notes | `Day Planners/` | Extract reusable ideas and link back |
| Full web clipping | `1-Knowledge/Clippings/` | Preserve the source and link a separate topic note |
| Zotero Integration | `1-Knowledge/References/` | Keep the import path stable for repeat imports |
| Meeting evidence | `Appendix/Meeting Transcripts/Raw/` | Link one source to the relevant minutes |
| Pasted image | `Appendix/Projects/figures/` | Embed it in the relevant note |

## Placement

Use this order when more than one destination seems plausible:

1. Work for one active bounded project → `3-Projects/<ProjectName>/`.
2. Learned knowledge or external reference → the most specific `1-Knowledge/<Topic>/`.
3. User-created writing, analysis, reflection, or personal material → `2-Notes/<Type>/`.
4. Raw, unfinished, or ambiguous material → `0-Draft/`.
5. Inactive but valuable material → `4-Archive/`; completed projects move as a whole to `4-Archive/Done/<ProjectName>/`.

Keep technical details in `3-Projects/`. Folder presence does not override a project's explicit `status`.

Each project should normally have a home note named after its folder. See [[Appendix/folders]] for the detailed folder map.

## Assets

- Ordinary pasted screenshots, generated figures, and one-off note images → `Appendix/Projects/figures/`.
- Reference books and papers → `Appendix/books/`.
- Create `Appendix/Projects/<ProjectName>/` only for a genuine bundle with a shared lifecycle, source set, generator, manifest, or deliverable.
- Preserve existing attachment links and structured collections. Keep imported images under `Appendix/zotero/`.
- Never leave ad-hoc `assets/` folders or PNG/JPG/SVG/PDF/ZIP files beside managed notes.

## Git And Storage

Track notes, small text files, and plugin settings and theme files.
Download plugin code from upstream releases. Keep it out of Git.
Keep independent backups outside Git. Review staged paths and content before publishing.
Plugin settings already tracked by Git can accumulate private data.
Exclude personal paths, credentials, private URLs, recent files, and local commands.
Do not upload notes to external services without user authorization.

| Rule | Requirement |
| --- | --- |
| Never commit | Video, audio, archives (`.zip`, `.tar.gz`), fonts, vector databases, model caches, and generated exports. |
| Large files | Ask the user before you add any file over 5 MB. |
| Derived content | Keep re-fetchable or rebuildable material untracked. Record its source in frontmatter instead. |
| Binary attachments | `Appendix/` holds them on disk. Do not add them to the index. |

- Keep external mirrors out of Git. Preserve their source identifiers and version fields.
- Before a bulk rewrite, make a tar backup in a scratch directory. Do not use Git as that rollback point.

### Compact The Repository

Check the size when `.git` passes about 1 GB, or every few months:

```bash
du -sh .git && git count-objects -vH && git for-each-ref | wc -l
```

Compact in this order:

1. List the refs. Coding agents write whole working-tree snapshots under namespaces such as `refs/codex/`, `refs/claude/`, and `refs/t3/orchestration-v2/`. Each snapshot keeps all its blobs alive.
2. Delete the stale agent checkpoint refs after you confirm them with the user.
3. Run `git gc --prune=now` to pack loose objects and drop unreachable ones.
4. Report the size before and after.

Inspect every ref namespace before cleanup. Preserve active checkpoints and their companion indexes.

To remove large blobs from past commits you must rewrite history. That changes every commit ID. Ask the user first, and never run it unprompted.

## Note Contract

Default frontmatter:

```yaml
---
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags:
  - t/note
---
```

Tags are lowercase and use at most two levels. Topic tags have no prefix. Use `t/` for types, `from/` for sources, and `p/` for projects. Reuse the vocabulary in [[Appendix/tag]].

Keep properties small. Default to `created`, `updated`, and `tags` only.
Add fields only for a working query, a required plugin, or useful source identity.
Keep `status` when it controls an active project or distinguishes a draft.
Do not add empty fields or repeat the filename, folder, or tags.
Do not store source checks, refresh logs, or per-source read timestamps in properties.
For recurring reports, keep necessary coverage windows and successful cutoffs in a short body table.
Keep source links and material limitations in the body; omit routine execution records.
Preserve required sync identifiers, source versions, citation fields, and presentation settings.
Use a few useful tags, usually one to three. Do not fill every tag category.
Remove duplicates and parent tags already covered by a specific child tag.

### Durable Note Content

- Keep durable subject content in notes: facts, ideas, analysis, decisions, sources, and useful next questions.
- Keep agent execution details in chat unless the user requests an operation log.
- Omit browser/account/tool choices, search paths, reading counts, coverage arithmetic, routine checks, lint results, and completion statements.
- Omit generic assurances, exclusions, guarantees, and lists of actions the agent did not perform.
- Do not create replacement audit notes, cleanup logs, or appendices for removed boilerplate.
- A source-page answer-count mismatch describes collection coverage. Report it in chat; omit it from research notes.
- State a limitation only when it changes a claim's meaning or a user's decision. Place it beside that claim.
- Preserve source attribution, original quotations, source versions, experimental conditions, and meaningful uncertainty.
- Recurring reports may retain required source windows and cutoffs. Experiment reports retain methods and actual results.
- Remove conversation-dependent wording such as “this round” or “this task” before saving. State stable topic facts directly.
- During cleanup, inspect context. Preserve original source text, technical meanings, and genuine project status.

## Simplified Technical Writing

Write to about 80% of ASD-STE100. ASD-STE100 is Simplified Technical English. It is a controlled-language standard for technical documents. The target is a practical subset, not full certification.

Apply this to new and rewritten prose in notes. Apply it to every agent reply in chat as well. This covers answers, explanations, and handoffs. Do not rewrite an existing note only to match this style.

| Rule | Requirement |
| --- | --- |
| Sentence length | At most 20 English words, or 30 Chinese characters. |
| Voice | Use the active voice. |
| One idea | Put one core point, or one instruction, in each sentence. |
| Plain words | Use the simplest unambiguous word. Write `use`, not `utilize`. |
| Terms | Explain each technical term at its first use. |

Keep the domain names. ASD-STE100 keeps technical nouns such as `TMEM`, `WGMMA` and Beam Search. It simplifies the words around them. Explain the name once, then reuse it.

Prefer a table or a list over a long paragraph. Break a long derivation into numbered steps. State each number with the arithmetic that produced it.

These limits do not apply to:

- Quoted source text, paper abstracts, and transcripts. Keep them verbatim.
- Code, commands, YAML, JSON, and math.
- Existing notes that the current task does not touch.

## Working Method

### Retrieve Local Evidence

Current Markdown is the source of truth. Choose the search route from what is already known:

| Need | Route |
| --- | --- |
| Known filename, title, or alias that may appear only in the filename | `rg --files -g '*.md'`, then filter the paths and read the file |
| Exact term, paper ID, quotation, wiki-link, or all occurrences | `rg -n -S -g '*.md'`; use fixed-string matching for literal text |
| Unknown wording, related concepts, or cross-note discovery | Local Zvec-Grep through `.agents/skills/zvec/scripts/search.sh query` |
| Ranked body-text matches in a known area | The same wrapper with `query --fts` and a focused `-g` filter |

1. Narrow to a relevant root or topic when it is known. Try Chinese/English aliases where useful; filename aliases are not necessarily indexed body text.
2. Treat ranked results as candidate locations. Confirm paths and read current source sections before answering, citing, or editing. `--limit` counts fragments, so several results may belong to one note.
3. If results are weak, narrow the scope or change the wording, then use `rg` and direct reads. An empty Top-K result, missing index, or truncated embedding does not prove that a note is absent. Use exact search for exhaustive checks such as backlinks before a move.

### Maintain Retrieval

- The wrapper pins the local model and uses `direct` mode. Keep the default free of daemons, watchers, remote embedding, query-expansion models, and rerankers; ordinary queries use the existing index.
- When recent additions, edits, moves, or deletions must be discoverable through the auxiliary index, run `bash .agents/skills/zvec/scripts/search.sh index` once after the batch. Use `query --refresh wait` when a specific query requires current content. Do not run a full rebuild after every note edit.
- Use `status --check-ready` to diagnose readiness and inspect failed, pending, or truncated fragments. An index check does not replace source readback; report any limitation material to the answer.
- Keep `.zvec-grep/` excluded from Git and Syncthing. Dependencies and model caches live outside the vault; rebuild indexes locally on a new machine. Read [[Vault Retrieval]] for installation and scope details rather than inventing a new retrieval stack.
- Use the bundled retrieval tools. Do not silently install a second search stack.

### Create Or Edit

1. Search for an existing note or merge target before creating a parallel note.
2. Choose placement and tags from the referenced guides.
3. Preserve the note's purpose, language, and heading style.
4. Merge into the closest existing section instead of adding duplicate sections.
5. Add useful wiki-links, read the result back, and run targeted lint.

### Move Or Organize

1. Inspect content, frontmatter, backlinks, possible duplicates, and destination.
2. Move rather than copy when preserving identity matters.
3. Preserve `created`, update `updated`, normalize tags, and repair affected links.
4. For larger moves, validate both the moved files and the destination folder.

### Validate

Run from the vault root. Replace the sample path with the changed note or directory.

```bash
python3 .claude/skills/scripts/lint_notes.py --vault-root "$PWD" "3-Projects/Catalog/Catalog.md"
```

Also run the relevant parser or runtime check: JSON validation for `.canvas`, YAML parsing for `.base`, file/hash/link checks for assets, and `git diff --check` for edited text. Report limitations instead of claiming unverified success.

## Task-Specific Guides

- Academic paper ingestion and reading: [[Appendix/Workflows/Paper Workflow]]
- Experimental and evidence QA for paper notes: [[Appendix/Workflows/Paper Evidence Checklist]]
- Meeting transcript ingestion, calibration, and minutes: [[Appendix/Workflows/Meeting Minutes Workflow]]
- Detailed placement and folder structure: [[Appendix/folders]]
- Tag vocabulary and naming rules: [[Appendix/tag]]
- Templates: `Templates/`

Use `/create`, `/categorize`, and `/lint` when those vault tasks are available.
