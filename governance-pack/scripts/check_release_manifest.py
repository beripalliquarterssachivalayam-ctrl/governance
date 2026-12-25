#!/usr/bin/env python3
"""Check that a release manifest's digest matches the tree at its tag.

A digest nobody verifies is a decoration. Two releases in a row shipped a digest that could not be
reproduced from the tag: once because the command embedded the commit id (ADR-0004), once because the
digest was computed before a later edit to the pack. Both were caught by hand, after the tag existed.

This script owns the class. For every `docs/releases/v<semver>.md` that names a digest and a
`source_commit`, it recomputes `git ls-tree -r <source_commit>:governance-pack | sha256sum`, and — when
the tag exists — also at the tag, which is where a reader will look.

Usage:
    python3 scripts/check_release_manifest.py --root .
"""
from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

DIGEST = re.compile(r"Artifact digest \(sha256\)\s*\|\s*`([0-9a-f]{64})`")
SOURCE = re.compile(r"`source_commit`[^|]*\|\s*`([0-9a-f]{7,40})`")
TAG_COMMIT = re.compile(r"`tag_commit`[^|]*\\|\\s*`([0-9a-f]{40})`")
# MULTILINE matters: without it the anchor only matches the first character of the file, the tag row is
# never found, and the check silently degrades to "source commit only" — a check that cannot fail.
TAG = re.compile(r"^\| Tag \|\s*`(v[0-9]+\.[0-9]+\.[0-9]+)`", re.MULTILINE)


def _git(root: Path, *args: str) -> tuple[int, str]:
    proc = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    return proc.returncode, proc.stdout


def tree_digest(root: Path, rev: str, subtree: str = "governance-pack") -> str | None:
    code, out = _git(root, "ls-tree", "-r", f"{rev}:{subtree}")
    if code != 0:
        return None
    return hashlib.sha256(out.encode()).hexdigest()


def check(root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []
    releases = sorted((root / "docs" / "releases").glob("v*.md")) if (root / "docs" / "releases").is_dir() else []
    if not releases:
        notes.append("no release manifests to check")
        return errors, notes
    for manifest in releases:
        text = manifest.read_text(encoding="utf-8")
        digest = DIGEST.search(text)
        source = SOURCE.search(text)
        tag = TAG.search(text)
        expected_tag_commit = TAG_COMMIT.search(text)
        if not digest:
            errors.append(f"{manifest.name}: no Artifact digest (sha256) field")
            continue
        if not source:
            errors.append(f"{manifest.name}: no `source_commit` field")
            continue
        actual = tree_digest(root, source.group(1))
        if actual is None:
            errors.append(f"{manifest.name}: `{source.group(1)}` does not resolve to a governance-pack tree")
        elif actual != digest.group(1):
            errors.append(f"{manifest.name}: digest {digest.group(1)[:12]}… does not match the tree at "
                          f"{source.group(1)} ({actual[:12]}…)")
        if not tag:
            errors.append(f"{manifest.name}: no release tag field; tagged-tree verification is mandatory")
        elif not expected_tag_commit:
            errors.append(f"{manifest.name}: no exact tag_commit field; release tag identity is unverifiable")
        else:
            # A missing local tag is not an acceptable skip. CI fetches all tags and fails closed.
            tag_name = tag.group(1)
            tag_commit_code, tag_commit = _git(root, "rev-parse", "--verify", f"refs/tags/{tag_name}^{{commit}}")
            if tag_commit_code != 0 or not tag_commit.strip():
                errors.append(f"{manifest.name}: tag {tag_name} is missing or does not resolve locally")
            else:
                tag_commit = tag_commit.strip()
                if tag_commit != expected_tag_commit.group(1):
                    errors.append(f"{manifest.name}: tag_commit {expected_tag_commit.group(1)} does not match "
                                  f"actual tag {tag_name} target {tag_commit}")
                tagged = tree_digest(root, f"{tag_name}^{{commit}}")
                if tagged is None:
                    errors.append(f"{manifest.name}: tag {tag_name} has no governance-pack tree")
                elif tagged != digest.group(1):
                    errors.append(f"{manifest.name}: the digest does not reproduce from tag {tag_name} "
                                  f"({tagged[:12]}…) — a reader will see a mismatch on an untampered artifact")
                # The explicit tag_commit pins the exact release commit; ancestry additionally proves
                # that the pack source being digested is part of that release history.
                ancestry_code, _ = _git(root, "merge-base", "--is-ancestor", source.group(1), tag_commit)
                if ancestry_code != 0:
                    errors.append(f"{manifest.name}: tagged commit is not the source_commit or its descendant "
                                  f"(source {source.group(1)}, tag {tag_name} at {tag_commit[:12]})")
        notes.append(f"{manifest.name}: checked against {source.group(1)}" + (f" and {tag.group(1)}" if tag else ""))
    return errors, notes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check release manifests against their tagged trees.")
    parser.add_argument("--root", default=".", help="repository root")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    errors, notes = check(root)
    for note in notes:
        print(f"note: {note}")
    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        return 1
    print("PASS: every release manifest's digest reproduces from its source commit and tag")
    return 0


if __name__ == "__main__":
    sys.exit(main())
