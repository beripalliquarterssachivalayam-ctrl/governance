#!/usr/bin/env python3
"""Verify release-manifest source, tag identity, and artifact digest.

For each docs/releases/v<semver>.md, this check requires:
- a full 40-character source_commit whose governance-pack tree matches the SHA-256;
- a matching semver tag name (the tag name must match the manifest filename);
- when the tag exists, a full tag_commit pin that exactly matches the commit resolved by that tag;
- the tagged governance-pack tree to match the same digest; and
- source_commit to be an ancestor of the tagged commit.

Pull requests may run before a new release tag exists. In that narrow window,
--allow-pending-tags reports an explicit PENDING result; it never reports the tag
as checked. Once a tag exists, tag_commit is mandatory even in pending mode.
The release process adds the tag_commit binding in a post-tag docs-only commit.
A push to the release branch uses strict mode (without --allow-pending-tags).
"""
from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

DIGEST = re.compile(r"^\|\s*Artifact digest \(sha256\)\s*\|\s*\x60([0-9a-f]{64})\x60\s*\|$", re.MULTILINE)
SOURCE = re.compile(r"^\|\s*\x60source_commit\x60[^|]*\|\s*\x60([0-9a-f]{40})\x60\s*\|$", re.MULTILINE)
TAG_COMMIT = re.compile(r"^\|\s*\x60tag_commit\x60[^|]*\|\s*\x60([0-9a-f]{40})\x60\s*\|$", re.MULTILINE)
TAG_COMMIT_PENDING = re.compile(r"^\|\s*`tag_commit`[^|]*\|\s*`PENDING`\s*\|$", re.MULTILINE)
TAG = re.compile(r"^\|\s*Tag\s*\|\s*\x60(v[0-9]+\.[0-9]+\.[0-9]+)\x60[^|]*\|\s*$", re.MULTILINE)


def _git(root: Path, *args: str) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            timeout=20,
        )
    except (OSError, subprocess.SubprocessError):
        return 127, ""
    return proc.returncode, proc.stdout


def tree_digest(root: Path, rev: str, subtree: str = "governance-pack") -> str | None:
    code, out = _git(root, "ls-tree", "-r", f"{rev}:{subtree}")
    if code != 0:
        return None
    return hashlib.sha256(out.encode()).hexdigest()


def check(root: Path, *, allow_pending_tags: bool = False) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []
    releases_dir = root / "docs" / "releases"
    releases = sorted(releases_dir.glob("v*.md")) if releases_dir.is_dir() else []
    if not releases:
        notes.append("no release manifests to check")
        return errors, notes

    for manifest in releases:
        text = manifest.read_text(encoding="utf-8")
        table_rows = [line for line in text.splitlines() if line.lstrip().startswith("|")]
        digest_labels = [line for line in table_rows if "Artifact digest (sha256)" in line]
        source_labels = [line for line in table_rows if "`source_commit`" in line]
        tag_labels = [line for line in table_rows if line.lstrip().startswith("| Tag |")]
        tag_commit_labels = [line for line in table_rows if "`tag_commit`" in line]

        digest_rows = list(DIGEST.finditer(text))
        source_rows = list(SOURCE.finditer(text))
        tag_rows = list(TAG.finditer(text))
        tag_commit_rows = list(TAG_COMMIT.finditer(text))
        tag_commit_pending_rows = list(TAG_COMMIT_PENDING.finditer(text))

        if len(digest_labels) != 1 or len(digest_rows) != 1:
            errors.append(f"{manifest.name}: expected exactly one valid 64-character Artifact digest row; found {len(digest_labels)} identity rows")
        if len(source_labels) != 1 or len(source_rows) != 1:
            errors.append(f"{manifest.name}: expected exactly one full 40-character source_commit row; found {len(source_labels)} identity rows")
        if len(tag_labels) != 1 or len(tag_rows) != 1:
            errors.append(f"{manifest.name}: expected exactly one valid Tag row; found {len(tag_labels)} identity rows")
        valid_tag_commit = (
            len(tag_commit_rows) == 1 and len(tag_commit_pending_rows) == 0
        ) or (
            len(tag_commit_rows) == 0 and len(tag_commit_pending_rows) == 1
        )
        if len(tag_commit_labels) != 1 or not valid_tag_commit:
            errors.append(f"{manifest.name}: expected exactly one tag_commit row containing a full 40-character SHA or literal PENDING; found {len(tag_commit_labels)} identity rows")
        if len(digest_labels) != 1 or len(digest_rows) != 1 or len(source_labels) != 1 or len(source_rows) != 1 or len(tag_labels) != 1 or len(tag_rows) != 1 or len(tag_commit_labels) != 1 or not valid_tag_commit:
            continue

        digest = digest_rows[0]
        source = source_rows[0]
        tag = tag_rows[0]
        tag_commit_field = tag_commit_rows[0] if tag_commit_rows else None
        tag_commit_pending = bool(tag_commit_pending_rows)
        if tag.group(1) != manifest.stem:
            errors.append(f"{manifest.name}: its Tag row names {tag.group(1)} but the file is "
                          f"{manifest.stem}.md; a manifest must describe its own release")
            continue

        source_sha = source.group(1)
        actual = tree_digest(root, source_sha)
        if actual is None:
            errors.append(f"{manifest.name}: source_commit {source_sha} does not resolve to a "
                          "governance-pack tree (fetch full Git history)")
        elif actual != digest.group(1):
            errors.append(f"{manifest.name}: digest {digest.group(1)[:12]}… does not match the "
                          f"source tree at {source_sha} ({actual[:12]}…)")

        tag_name = tag.group(1)
        # show-ref distinguishes an ordinary absent tag (exit 1) from a Git/runtime failure
        # (other non-zero exits). Only the former may enter the deliberate PR pending window.
        ref_code, _ = _git(root, "show-ref", "--verify", "--quiet", f"refs/tags/{tag_name}")
        if ref_code == 1:
            if allow_pending_tags and tag_commit_pending:
                notes.append(f"PENDING: {manifest.name}: source tree checked; tag {tag_name} "
                             "and its exact tag_commit binding do not exist yet")
            elif allow_pending_tags:
                errors.append(f"{manifest.name}: tag {tag_name} is absent but tag_commit is not literal PENDING")
            else:
                errors.append(f"{manifest.name}: tag {tag_name} is not present locally, so the digest "
                              "was NOT verified from the tag (fetch full history and tags)")
            continue
        if ref_code != 0:
            errors.append(f"{manifest.name}: Git could not determine whether tag {tag_name} exists "
                          f"(exit {ref_code}); tag verification is unavailable, not pending")
            continue

        tag_code, tag_output = _git(root, "rev-parse", "--verify", f"refs/tags/{tag_name}^{{commit}}")
        tag_sha = tag_output.strip()
        if tag_code != 0 or not tag_sha:
            errors.append(f"{manifest.name}: tag {tag_name} exists but does not resolve to a commit "
                          f"(exit {tag_code}); tagged-tree verification failed")
            continue

        if not tag_commit_field:
            errors.append(f"{manifest.name}: exact tag_commit is required once tag {tag_name} exists")
        elif tag_commit_field.group(1) != tag_sha:
            errors.append(f"{manifest.name}: tag_commit {tag_commit_field.group(1)} does not match "
                          f"actual tag {tag_name} target {tag_sha}")

        tagged = tree_digest(root, f"{tag_name}^{{commit}}")
        if tagged is None:
            errors.append(f"{manifest.name}: tag {tag_name} has no governance-pack tree")
        elif tagged != digest.group(1):
            errors.append(f"{manifest.name}: digest does not reproduce from tag {tag_name} "
                          f"({tagged[:12]}…)")

        ancestry_code, _ = _git(root, "merge-base", "--is-ancestor", source_sha, tag_sha)
        if ancestry_code != 0:
            errors.append(f"{manifest.name}: source_commit {source_sha} is not an ancestor "
                          f"of tag {tag_name} target {tag_sha}")

        notes.append(f"{manifest.name}: verified source tree, exact tag target, tagged tree, and ancestry")

    return errors, notes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify release manifests against exact tagged commits.")
    parser.add_argument("--root", default=".", help="repository root")
    parser.add_argument("--allow-pending-tags", action="store_true",
                        help="allow only a missing, not-yet-created tag on pull-request CI")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    errors, notes = check(root, allow_pending_tags=args.allow_pending_tags)
    for note in notes:
        print(f"note: {note}")
    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        return 1
    if any(note.startswith("PENDING:") for note in notes):
        print("PASS-WITH-PENDING: source digests verified; tag identity and tagged-tree verification remain pending")
    elif any(note == "no release manifests to check" for note in notes):
        print("PASS: no release manifests present")
    else:
        print("PASS: every release manifest's full source SHA, exact tag target, digest, and ancestry verify")
    return 0


if __name__ == "__main__":
    sys.exit(main())
