#!/usr/bin/env python3
"""Check that the paths the pack tells a reader to use actually exist.

Three dangling-reference defects were found by hand in three releases: a `RETENTION.md` that was
never written, a `blackboard/README.md` with no template, and a skeleton step naming three
templates that did not exist. Hand-checks do not scale, so this script owns the class of defect:
every `templates/`, `references/`, `scripts/` or `memory/` path in a pack document must resolve,
and so must every file named after "Copy from `templates/`:".

Usage:
    python3 scripts/check_doc_paths.py --root .
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PATH_TOKEN = re.compile(r"`((?:templates|references|scripts|memory)/[A-Za-z0-9_.\-/]+)`")
# Capture to end of line: a file name contains a dot, so the sentence period is not a safe stop.
COPY_LIST = re.compile(r"Copy from `templates/`:\s*([^\n]+)", re.IGNORECASE)
BARE = re.compile(r"`([A-Za-z0-9_.-]+\.(?:md|ya?ml|json|py))`")


def _resolves(root: Path, token: str, source: Path) -> bool:
    candidates = [root / token, source.parent / token, root / "00-governance-kernel" / token]
    if token.startswith("scripts/"):
        candidates.append(root / token)
    return any(c.exists() for c in candidates)


def check(root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []
    docs = [p for p in root.rglob("*.md")
            if p.name != "changelog.md" and "examples" not in p.parts and "__pycache__" not in p.parts]
    checked = 0
    for doc in sorted(docs):
        text = doc.read_text(encoding="utf-8")
        for token in PATH_TOKEN.findall(text):
            checked += 1
            if not _resolves(root, token, doc):
                errors.append(f"{doc.relative_to(root)}: `{token}` does not exist")
        for listed in COPY_LIST.findall(text):
            for name in BARE.findall(listed):
                checked += 1
                if not (root / "templates" / name).exists():
                    errors.append(f"{doc.relative_to(root)}: copy list names `templates/{name}`, which does not exist")
    notes.append(f"documented paths checked: {checked}")
    return errors, notes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check that documented paths resolve.")
    parser.add_argument("--root", default=".", help="pack root")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    errors, notes = check(root)
    for note in notes:
        print(f"note: {note}")
    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        return 1
    print("PASS: every documented path resolves")
    return 0


if __name__ == "__main__":
    sys.exit(main())
