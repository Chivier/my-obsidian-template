# Paper Evidence Checklist

Use this checklist while following [[Paper Workflow]]. Its purpose is to keep the note useful for later research without converting paper claims into stronger facts.

Use this checklist during work. Do not paste its execution status into paper notes. Preserve only source identity and evidence details needed to interpret the subject, following `CLAUDE.md` → `Durable Note Content`.

## Source And Version

- [ ] Exact title, authors, identifier, version/date, venue status, and page count are recorded.
- [ ] The PDF identity matches the canonical abstract or publisher page.
- [ ] The archived PDF path and SHA-256 are recorded or otherwise recoverable.
- [ ] Supplementary material used by the note is identified separately.

## Experimental Denominators

- [ ] Workload, dataset, model, input/output shape, scale, precision, and quality constraints are explicit where relevant.
- [ ] Baseline names and versions are preserved.
- [ ] Hardware, software/runtime versions, and deployment topology are preserved.
- [ ] Sample count, repetition count, concurrency, warmup, cache state, and aggregation method are recorded when reported.
- [ ] Maximum, average, median, percentile, and geometric-mean results are not substituted for one another.
- [ ] Compilation, preprocessing, runtime, communication, memory, power, and monetary costs are separated when the paper separates them.
- [ ] Ablations are tied to the exact component and metric they test.

## Evidence Boundaries

- [ ] Paper claims are attributed to the paper.
- [ ] Directly inspected tables, figures, algorithms, and appendices are distinguishable from the authors' interpretation.
- [ ] The user's or project's implications are marked as analysis, not presented as paper results.
- [ ] Correlation, sequence, or before/after observation is not described as causal without a causal design.
- [ ] Missing baselines, unsupported workloads, unavailable artifacts, and threats to validity are stated.
- [ ] A result on one product, scale, topology, or benchmark is not transferred to a related system without evidence.

## Visual Coverage

- [ ] Abstract and problem framing were inspected.
- [ ] Architecture and algorithm figures were inspected visually.
- [ ] Main result tables and captions were inspected visually.
- [ ] Limitations, threats to validity, and relevant appendices were inspected.
- [ ] Garbled extraction did not become the sole basis for a figure or table claim.

## Note Quality

- [ ] The note follows the `Quick View → Reading Notes → Summary → Strengths/Weaknesses → Can I do better? → Takeaways` spine.
- [ ] Related notes and the archived PDF use working wiki-links.
- [ ] Frontmatter, placement, and tags match the vault rules.
- [ ] The main takeaway includes both what the paper supports and what it does not establish.

## Final Verification

- [ ] Targeted lint reports zero errors.
- [ ] `git diff --check` passes.
- [ ] PDF page count and SHA-256 match the archived file.
- [ ] Temporary extraction and rendered-page files are outside managed roots or moved to Trash.
- [ ] The completion report names the durable note/PDF outputs and the central evidence boundary.
