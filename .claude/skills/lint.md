---
name: lint
description: Lint Obsidian notes against vault rules — frontmatter, tags, location, deprecated tags. Use when verifying a created/moved note, or auditing a folder before commit.
---

# Lint

Verify notes match the core rules in `CLAUDE.md`, the vocabulary in `Appendix/tag.md`, and the detailed placement rules in `Appendix/folders.md`.
The actual checks run in `.claude/skills/scripts/lint_notes.py` (stdlib only,
no install needed).

## When to run

- After `/create` — verify the new note's frontmatter and tags are valid.
- After `/categorize` — verify the moved file lives in an allowed root and tags still pass.
- Before committing a batch of notes.
- On demand: "lint 0-Draft" / "lint this file" / "lint everything".

## How to invoke

From the vault root:

```bash
# Whole vault (default = all five managed roots)
python3 .claude/skills/scripts/lint_notes.py

# A folder
python3 .claude/skills/scripts/lint_notes.py 1-Knowledge/AI

# A single file
python3 .claude/skills/scripts/lint_notes.py "0-Draft/some note.md"

# Errors only (no warnings)
python3 .claude/skills/scripts/lint_notes.py --quiet
```

Exit code = number of errors (0 means clean). Warnings never fail.

## Workflow

1. Determine target (file / folder / vault). Default to the file the user just
   touched if it's obvious from context.
2. Run the linter from the vault root with the resolved path.
3. Read the report. For each issue:
   - **`fm-missing` / `fm-*-missing` / `fm-*-format`** — fix the frontmatter
     directly (preserve existing values; today's date for `updated`).
   - **`tag-case` / `tag-depth` / `tag-type-unknown`** — replace with a valid tag
     from `Appendix/tag.md`.
   - **`tag-deprecated`** — apply the suggested replacement from the message.
   - **`tag-topic-unknown`** — pick a closest known first-level topic, or, if the
     topic is genuinely new and recurring, propose adding it to `Appendix/tag.md` and synchronizing the linter; update `CLAUDE.md` only if the global tag principles change.
   - **`tag-topic-noncanonical`** — for curated history, literature, and business
     families, reuse the suggested vocabulary or update all tag-system sources if
     the new term is genuinely recurring.
   - **`fm-tags-missing`** — add `tags: []` (empty list is valid; the user can
     populate later).
   - **`loc-unknown-root`** — move the file to one of the recognized roots
     (`/categorize`).
   - **`encoding`** — re-save the file as UTF-8.
4. Re-run the linter to confirm zero errors before reporting done.
5. Review prose under `CLAUDE.md` → `Durable Note Content`. Remove agent progress, tool choices, coverage arithmetic, generic disclaimers, and routine check reports. Do not delete source quotations, experimental methods, or meaningful uncertainty by keyword.

## Report format

Each line is `path:line: level[code] message`. Group by file when summarizing
back to the user; lead with errors, then warnings.

## Notes

- Templates, Appendix, and Day Planners are intentionally **not** linted —
  they are not knowledge content.
- `.obsidian/`, `.trash/`, `.git/`, `node_modules/`, `venv/`, `vector_db/` are
  pruned by the walker.
- The script never edits files. Fix issues with `Edit`, then re-run.
