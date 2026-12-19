#!/usr/bin/env python3
"""Vault linter — checks Obsidian notes against CLAUDE.md rules.

Stdlib-only. Usage:

    python3 lint_notes.py [PATH ...]

PATH may be a file, a folder, or omitted (lints the whole vault from CWD).
Exit code is the number of errors (capped at 125). Warnings do not fail.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Iterable

# ----- Configuration ------------------------------------------------------- #

VAULT_ROOTS = {
    "0-Draft",
    "1-Knowledge",
    "2-Notes",
    "3-Projects",
    "4-Archive",
}

# Top-level subfolders that lint should walk. Other roots (Templates,
# Appendix, Day Planners, .obsidian, .git, .trash, .stfolder, ...) are skipped.
LINT_ROOTS = VAULT_ROOTS

ALLOWED_TYPE_TAGS = {
    "t/paper",
    "t/clipping",
    "t/note",
    "t/blog",
    "t/techblog",
    "t/develop",
    "t/writings",
    "t/slides",
}

ALLOWED_TOPIC_FIRST = {
    "ai",
    "hardware",
    "systems",
    "algorithm",
    "programming",
    "history",
    "philosophy",
    "literature",
    "personal",
    "maths",
    "tools",
    "business",
}

# Mature topic families use a curated second-level vocabulary. Unknown values
# remain warnings so the vault can evolve deliberately without blocking lint.
CURATED_TOPIC_TAGS = {
    "history": {
        "history",
        "history/china",
        "history/world",
        "history/ancient",
        "history/modern",
        "history/contemporary",
        "history/methods",
        "history/sources",
    },
    "literature": {
        "literature",
        "literature/traditional",
        "literature/webnovel",
        "literature/history",
        "literature/theory",
        "literature/criticism",
        "literature/genre",
        "literature/skills",
        "literature/research",
    },
    "business": {
        "business",
        "business/governance",
        "business/strategy",
        "business/product",
        "business/portfolio",
        "business/operations",
        "business/legal",
        "business/finance",
        "business/sales",
        "business/customers",
        "business/risk",
    },
}

# Deprecated tag → suggested replacement. Drawn from Appendix/tag.md.
DEPRECATED_TAGS = {
    "from/from/web": "from/web",
    "t/t/note": "t/note",
    "t/t/develop": "t/develop",
    "thoughts": "personal",
    "obsidian": "t/techblog",
    "skill": "t/note",
    "idea": "t/note",
    "notes": "t/note",
    "architecture": "systems",
    "quantum": "maths",
    "culture": "personal",
    "society": "personal",
    "reflection": "personal",
    "writing": "literature/skills",
    "faiss": "algorithm/ann",
    "triton": "programming/triton",
    "社会学": "personal",
    "网文": "literature/webnovel",
    "武侠": "literature/webnovel",
    "paper-clipping": "t/paper",
}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2}(?::\d{2})?)?$")
TAG_CHAR_RE = re.compile(r"^[a-z0-9一-鿿][a-z0-9/_\-一-鿿]*$")  # allow CJK in topic tags

# ----- Data types ---------------------------------------------------------- #


@dataclass
class Issue:
    path: Path
    line: int
    level: str  # "error" or "warn"
    code: str
    message: str

    def format(self, root: Path) -> str:
        try:
            rel = self.path.relative_to(root)
        except ValueError:
            rel = self.path
        return f"{rel}:{self.line}: {self.level}[{self.code}] {self.message}"


@dataclass
class Report:
    issues: list[Issue] = field(default_factory=list)
    files_checked: int = 0

    def add(self, issue: Issue) -> None:
        self.issues.append(issue)

    @property
    def errors(self) -> list[Issue]:
        return [i for i in self.issues if i.level == "error"]

    @property
    def warnings(self) -> list[Issue]:
        return [i for i in self.issues if i.level == "warn"]


# ----- Frontmatter parsing ------------------------------------------------- #


def split_frontmatter(text: str) -> tuple[str | None, int]:
    """Return (yaml_block, end_line_index) or (None, 0) if no frontmatter.

    end_line_index is the line number (1-based) of the closing ``---``.
    """
    if not text.startswith("---"):
        return None, 0
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), i + 1
    return None, 0


def parse_simple_yaml(block: str) -> dict[str, object]:
    """Tiny YAML subset parser sufficient for vault frontmatter.

    Handles:
      key: value
      key: [a, b, c]
      key:
        - a
        - b
    """
    out: dict[str, object] = {}
    current_key: str | None = None
    current_list: list[str] | None = None
    for raw in block.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith(("  - ", "\t- ")) or (current_list is not None and line.lstrip().startswith("- ")):
            if current_list is None:
                continue
            value = line.lstrip()[2:].strip().strip('"').strip("'")
            current_list.append(value)
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        if value == "":
            current_key = key
            current_list = []
            out[key] = current_list
            continue
        if value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            items = [s.strip().strip('"').strip("'") for s in inner.split(",")] if inner else []
            out[key] = items
            current_key = None
            current_list = None
            continue
        out[key] = value.strip('"').strip("'")
        current_key = None
        current_list = None
    return out


# ----- Validators ---------------------------------------------------------- #


def parse_date(value: str) -> datetime | None:
    value = value.strip()
    if not DATE_RE.match(value):
        return None
    for fmt in ("%Y-%m-%d", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M", "%Y-%m-%dT%H:%M:%S"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def lint_tag(tag: str, path: Path, line: int, report: Report) -> None:
    if not isinstance(tag, str) or not tag:
        report.add(Issue(path, line, "error", "tag-empty", "empty tag"))
        return
    if tag in DEPRECATED_TAGS:
        report.add(
            Issue(
                path,
                line,
                "warn",
                "tag-deprecated",
                f"`{tag}` is deprecated → use `{DEPRECATED_TAGS[tag]}`",
            )
        )
        return
    if tag.lower() != tag:
        # Allow CJK (which has no case) but flag any uppercase ASCII.
        if any("A" <= c <= "Z" for c in tag):
            report.add(Issue(path, line, "error", "tag-case", f"`{tag}` must be lowercase"))
            return
    parts = tag.split("/")
    if len(parts) > 2:
        report.add(Issue(path, line, "error", "tag-depth", f"`{tag}` exceeds max 2 levels"))
        return
    if not TAG_CHAR_RE.match(tag.replace("/", "/")):
        # Soft check: only ASCII tags need to match the strict pattern; CJK passes the regex too.
        report.add(Issue(path, line, "warn", "tag-chars", f"`{tag}` contains unusual characters"))

    head = parts[0]
    if head in {"t", "from", "p"}:
        if head == "t" and tag not in ALLOWED_TYPE_TAGS:
            report.add(
                Issue(path, line, "error", "tag-type-unknown", f"unknown type tag `{tag}`")
            )
        # `from/*` and `p/*` are open vocabularies.
        return
    # Topic tag — first-level should be in the known set.
    if head not in ALLOWED_TOPIC_FIRST:
        report.add(
            Issue(
                path,
                line,
                "warn",
                "tag-topic-unknown",
                f"`{tag}` first-level `{head}` is not in known topics; consider adding it to CLAUDE.md or remap",
            )
        )
        return
    curated = CURATED_TOPIC_TAGS.get(head)
    if curated is not None and tag not in curated:
        report.add(
            Issue(
                path,
                line,
                "warn",
                "tag-topic-noncanonical",
                f"`{tag}` is outside the curated `{head}` vocabulary; reuse Appendix/tag.md or add it deliberately",
            )
        )


def lint_frontmatter(path: Path, fm: dict[str, object], end_line: int, report: Report) -> None:
    # created
    created_raw = fm.get("created")
    if not created_raw or not str(created_raw).strip():
        report.add(Issue(path, 1, "error", "fm-created-missing", "missing `created` in frontmatter"))
        created_dt = None
    else:
        created_dt = parse_date(str(created_raw))
        if created_dt is None:
            report.add(
                Issue(path, 1, "error", "fm-created-format", f"`created: {created_raw}` is not a valid date")
            )

    # updated
    updated_raw = fm.get("updated")
    if not updated_raw or not str(updated_raw).strip():
        report.add(Issue(path, 1, "error", "fm-updated-missing", "missing `updated` in frontmatter"))
    else:
        updated_dt = parse_date(str(updated_raw))
        if updated_dt is None:
            report.add(
                Issue(path, 1, "error", "fm-updated-format", f"`updated: {updated_raw}` is not a valid date")
            )
        elif created_dt and updated_dt < created_dt:
            report.add(
                Issue(path, 1, "warn", "fm-updated-before-created", "`updated` is earlier than `created`")
            )

    # tags
    tags = fm.get("tags")
    if tags is None:
        report.add(Issue(path, 1, "warn", "fm-tags-missing", "no `tags` field; add at least an empty list `[]`"))
    elif isinstance(tags, list):
        for tag in tags:
            lint_tag(str(tag), path, 1, report)
    else:
        report.add(Issue(path, 1, "error", "fm-tags-shape", "`tags` must be a list"))


def lint_location(path: Path, vault_root: Path, report: Report) -> None:
    try:
        rel = path.relative_to(vault_root)
    except ValueError:
        return
    parts = rel.parts
    if not parts:
        return
    top = parts[0]
    if top in {"Templates", "Appendix", "Day Planners", ".obsidian", ".trash"}:
        return
    if top not in VAULT_ROOTS:
        report.add(
            Issue(path, 0, "warn", "loc-unknown-root", f"file under unknown root `{top}`; expected one of {sorted(VAULT_ROOTS)}")
        )


# ----- Driver -------------------------------------------------------------- #


def iter_markdown_files(targets: Iterable[Path], vault_root: Path) -> Iterable[Path]:
    for target in targets:
        if target.is_file() and target.suffix == ".md":
            yield target
            continue
        if not target.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(target):
            # Prune hidden/system dirs.
            dirnames[:] = [
                d
                for d in dirnames
                if not d.startswith(".")
                and d not in {"node_modules", "venv", "vector_db", "Templates", "Appendix"}
            ]
            for name in filenames:
                if name.endswith(".md"):
                    yield Path(dirpath) / name


def lint_file(path: Path, vault_root: Path, report: Report) -> None:
    report.files_checked += 1
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        report.add(Issue(path, 0, "error", "encoding", "file is not valid UTF-8"))
        return

    lint_location(path, vault_root, report)

    block, end_line = split_frontmatter(text)
    if block is None:
        report.add(Issue(path, 1, "error", "fm-missing", "no YAML frontmatter at top of file"))
        return
    try:
        fm = parse_simple_yaml(block)
    except Exception as exc:  # pragma: no cover - defensive
        report.add(Issue(path, 1, "error", "fm-parse", f"could not parse frontmatter: {exc}"))
        return
    lint_frontmatter(path, fm, end_line, report)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Lint Obsidian vault notes against CLAUDE.md rules.")
    parser.add_argument("paths", nargs="*", help="Files or folders to lint (default: all vault roots under CWD).")
    parser.add_argument("--vault-root", default=os.getcwd(), help="Vault root for relative paths (default: CWD).")
    parser.add_argument("--quiet", action="store_true", help="Only print errors, hide warnings.")
    args = parser.parse_args(argv)

    vault_root = Path(args.vault_root).resolve()
    if args.paths:
        targets = [Path(p).resolve() for p in args.paths]
    else:
        targets = [vault_root / r for r in LINT_ROOTS if (vault_root / r).is_dir()]

    report = Report()
    for f in iter_markdown_files(targets, vault_root):
        lint_file(f, vault_root, report)

    issues = report.issues if not args.quiet else report.errors
    issues.sort(key=lambda i: (str(i.path), i.line))
    for issue in issues:
        print(issue.format(vault_root))

    err = len(report.errors)
    warn = len(report.warnings)
    print(
        f"\nChecked {report.files_checked} file(s): {err} error(s), {warn} warning(s).",
        file=sys.stderr,
    )
    return min(err, 125)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
