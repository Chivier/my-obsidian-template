# Paper Workflow

Use this workflow whenever a new academic paper is added, read, or turned into a durable vault note. Read [[Paper Evidence Checklist]] alongside it.

## 1. Lock The Source Identity

- Open the canonical abstract page and PDF.
- Record the exact title, authors, arXiv/DOI or venue ID, version/date, and page count.
- Confirm the downloaded file with PDF metadata and SHA-256.
- Never silently switch to a different paper when the supplied URL, title, or ID is ambiguous.

## 2. Search Before Creating

- Search by paper ID, title, citekey, and distinctive terms with `rg`; use local Zvec-Grep for conceptual or related-paper discovery as described in [[Vault Retrieval]]. Read the current Markdown for evidence.
- Retrieve and inspect full candidate notes rather than trusting search snippets.
- Read `Templates/ZoteroTemplate.md` and the closest mature paper notes.
- Reuse or merge an existing note instead of creating a duplicate.

## 3. Place The Durable Outputs

- General paper notes go in the most specific `1-Knowledge/<Topic>/` folder.
- Papers serving one bounded project may stay under `3-Projects/<ProjectName>/`.
- Archive general source PDFs in `Appendix/books/`; use `Appendix/Projects/<ProjectName>/` only when the PDF belongs to a genuine project bundle.
- Use a stable descriptive PDF filename and link it from the note.
- Keep temporary extraction and rendering files outside the managed note roots.

## 4. Read Text And Layout Together

- Extract layout-preserving text for full-paper search.
- Visually inspect every page when practical; otherwise inspect every page containing the abstract, architecture, algorithms, main result tables and figures, limitations, threats to validity, and any appendix used in the note.
- Cross-check a canonical HTML or publisher view when available.
- Do not infer table or figure content from garbled text extraction.

## 5. Write The Note

Open Quick View with the concrete problem, the inputs, and the outputs. Explain how the method connects them. Distinguish training inputs and outputs from inference when they differ. Give one result with its conditions. For a position paper, describe the proposed claim and its evidence.

Use the mature structure:

```text
Quick View
Reading Notes
Summary
Strengths/Weaknesses
Can I do better?
Takeaways
```

Separate paper claims, direct observations, and project implications. Preserve the evidence details in [[Paper Evidence Checklist]] and add useful wiki-links to related notes.

Apply `CLAUDE.md` → `Durable Note Content`. Keep source identity, results, methods, and claim-specific limitations. Report reading coverage, browser actions, visual checks, and routine validation in chat. Do not append an agent work log or generic non-reproduction disclaimer.

## 6. Validate

- Read the final note and PDF path back.
- Run targeted `lint_notes.py` and `git diff --check`.
- Confirm internal links and the archived PDF resolve.
- Recheck final PDF page count and SHA-256.
- Move disposable temporary files to Trash rather than deleting them irreversibly without need.

## 7. Report Completion

Return the note path, source-PDF path, confirmed identity/version/page count/hash, lint result, and the most important evidence boundary. A chat summary alone is not completion.
