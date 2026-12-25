#!/usr/bin/env python3
"""Check that a release manifest's digest matches the tree at its tag.

A digest nobody verifies is a decoration. Two releases in a row shipped a digest that could not be
reproduced from the tag: once because the command embedded the commit id (ADR-0004), once because the
digest was computed before a later edit to the pack. Both were caught by hand, after the tag existed.

This script owns the class. For every `docs/releases/v<semver>.md` that names a digest and a
`source_commit`, it recomputes `git ls-tree -r <source_commit>:governance-pack | sha256sum`, and also
at the tag, which is where a reader will look. A tag that is not present locally is a failure, not a
skip: a shallow clone must be fixed (`git fetch --unshallow --tags`), not reported as verified. The
one legitimate window is a pull request whose manifest was written before its tag can exist; CI on
pull requests passes `--allow-pending-tags`, which downgrades a missing tag to a loud PENDING note
and changes the PASS line so it never claims a tag was reproduced when it was not.

Usage:
    python3 scripts/check_release_manifest.py --root . [--allow-pending-tags]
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


def check(root: Path, *, allow_pending_tags: bool = False) -> tuple[list[str], list[str]]:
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
        if not digest:
            errors.append(f"{manifest.name}: no Artifact digest (sha256) field")
            continue
        if not source:
            errors.append(f"{manifest.name}: no `source_commit` field")
            continue
        if not tag:
            errors.append(f"{manifest.name}: no Tag row matching `| Tag | `v<semver>` — the tag is the "
                          "place a reader reproduces the digest from, so the manifest must name it")
            continue
        if tag.group(1) != manifest.stem:
            errors.append(f"{manifest.name}: its Tag row names {tag.group(1)} but the file is "
                          f"{manifest.stem}.md; a manifest must describe its own release")
            continue
        actual = tree_digest(root, source.group(1))
        if actual is None:
            errors.append(f"{manifest.name}: `{source.group(1)}` does not resolve to a governance-pack tree "
                          "(missing object? `git fetch --unshallow --tags` for a shallow clone)")
        elif actual != digest.group(1):
            errors.append(f"{manifest.name}: digest {digest.group(1)[:12]}… does not match the tree at "
                          f"{source.group(1)} ({actual[:12]}…)")
        tagged = tree_digest(root, f"{tag.group(1)}^{{commit}}")
        if tagged is None:
            if allow_pending_tags:
                notes.append(f"PENDING: {manifest.name}: tag {tag.group(1)} not present yet "
                             "(allowed on a pull request; must exist before this merges)")
            else:
                errors.append(f"{manifest.name}: tag {tag.group(1)} is not present locally, so the digest "
                              "was NOT verified from the tag — run `git fetch --unshallow --tags` "
                              "(or check out with fetch-depth: 0) and re-run")
        elif tagged != digest.group(1):
            errors.append(f"{manifest.name}: the digest does not reproduce from tag {tag.group(1)} "
                          f"({tagged[:12]}…) — a reader will see a mismatch on an untampered artifact")
        notes.append(f"{manifest.name}: checked against {source.group(1)} and {tag.group(1)}")
    return errors, notes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check release manifests against their tagged trees.")
    parser.add_argument("--root", default=".", help="repository root")
    parser.add_argument("--allow-pending-tags", action="store_true",
                        help="downgrade a missing tag to a PENDING note (pull-request CI only, "
                             "before the tag can exist)")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    errors, notes = check(root, allow_pending_tags=args.allow_pending_tags)
    for note in notes:
        print(f"note: {note}")
    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        return 1
    if any(n.startswith("PENDING") for n in notes):
        print("PASS-WITH-PENDING: digests reproduce from their source commits; "
              "tag reproduction is pending a tag that does not exist yet")
    elif any(n == "no release manifests to check" for n in notes):
        print("PASS: no release manifests present; the first release will be verified against its tag")
    else:
        print("PASS: every release manifest's digest reproduces from its source commit and tag")
    return 0


if __name__ == "__main__":
    sys.exit(main())
