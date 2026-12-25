#!/usr/bin/env python3
"""Provenance gate: can this change answer Q1-Q6 from durable records?

Designed to run in CI (offline, stdlib only) and by hand before a merge.

Usage:
    python3 provenance_gate.py --root . --pr 57 --commit-sha <head-sha>
    python3 provenance_gate.py --root . --record docs/agent-runs/RUN-2026-12-25-a1b2.md
    python3 provenance_gate.py --root . --pr 0 --commit-sha deadbeef --expect-fail

Exit codes: 0 = gate passes, 1 = gate fails, 2 = usage error.
--expect-fail inverts the result, so a self-test can prove the gate is capable of failing.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = (
    "run_id",
    "requester_github_handle",
    "requester_reference",
    "model",
    "model_version",
    "prompt_path",
    "prompt_hash",
    "commit_sha",
    "pr_number",
    "risk_class",
)
SHA_RE = re.compile(r"^[0-9a-f]{7,40}$")
PLACEHOLDER_RE = re.compile(r"<[^>]*>|TODO|TBD|FIXME")
RISK_CLASSES = {"1", "2", "3"}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_frontmatter(text: str) -> dict:
    """Parse the flat key/value frontmatter used by run records (nested maps are ignored)."""
    if not text.startswith("---"):
        return {}
    lines = text.split("\n")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}
    data: dict = {}
    for raw in lines[1:end]:
        if not raw.strip() or raw.lstrip().startswith("#") or raw.startswith(" "):
            continue
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$", raw)
        if not match:
            continue
        value = match.group(2).strip().strip('"').strip("'")
        data[match.group(1)] = value
    return data


def section(text: str, title: str) -> str:
    match = re.search(r"^##\s+" + re.escape(title) + r".*$", text, re.MULTILINE)
    if not match:
        return ""
    start = match.end()
    following = re.search(r"^##\s+", text[start:], re.MULTILINE)
    return text[start : start + following.start()] if following else text[start:]


def check_record(path: Path, root: Path, pr: int | None, commit_sha: str | None) -> tuple[list[str], dict]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    front = parse_frontmatter(text)
    info = {"record": str(path), "fields": front}

    for field in REQUIRED_FIELDS:
        if field not in front or front[field] == "":
            errors.append(f"Q-field missing: {field}")
    for field in ("requester_github_handle", "requester_reference", "prompt_path", "prompt_hash", "model", "model_version"):
        value = front.get(field, "")
        if value and PLACEHOLDER_RE.search(value):
            errors.append(f"{field} is still a placeholder: {value!r}")

    sha = front.get("commit_sha", "")
    if sha and not SHA_RE.match(sha):
        errors.append(f"commit_sha is not a hexadecimal SHA: {sha!r}")
    if commit_sha and sha and not (commit_sha.startswith(sha) or sha.startswith(commit_sha)):
        errors.append(f"commit_sha {sha} does not match the head SHA under test {commit_sha}")
    if pr is not None and front.get("pr_number"):
        try:
            if int(float(front["pr_number"])) != int(pr):
                errors.append(f"pr_number {front['pr_number']} does not match the PR under test {pr}")
        except ValueError:
            errors.append(f"pr_number is not a number: {front['pr_number']!r}")

    risk = front.get("risk_class", "")
    if risk and risk not in RISK_CLASSES:
        errors.append(f"risk_class must be 1, 2 or 3, got {risk!r}")
    if risk in {"2", "3"} and not front.get("pr_number"):
        errors.append("risk class 2/3 requires a pr_number to join Q4")

    prompt_rel = front.get("prompt_path", "")
    if prompt_rel and not PLACEHOLDER_RE.search(prompt_rel):
        prompt_file = (root / prompt_rel).resolve()
        if not prompt_file.exists():
            errors.append(f"Q3 broken: prompt file does not exist: {prompt_rel}")
        else:
            actual = sha256_file(prompt_file)
            claimed = front.get("prompt_hash", "")
            if claimed and not PLACEHOLDER_RE.search(claimed) and claimed != actual:
                errors.append(f"Q3 broken: prompt_hash {claimed[:12]}... != actual {actual[:12]}...")

    snapshot = section(text, "Capability snapshot")
    if not snapshot:
        errors.append("Q6 missing: no '## Capability snapshot' section")
    else:
        scope = re.search(r"\|\s*credential scope\s*\|\s*([^|]*)\|", snapshot, re.IGNORECASE)
        if not scope:
            errors.append("Q6 missing: capability snapshot has no 'credential scope' row")
        else:
            value = scope.group(1).strip()
            if not value or PLACEHOLDER_RE.search(value):
                errors.append(f"Q6 incomplete: credential scope is empty or placeholder ({value!r})")
        captured = re.search(r"\|\s*captured_at\s*\|\s*([^|]*)\|", snapshot, re.IGNORECASE)
        if captured and PLACEHOLDER_RE.search(captured.group(1)):
            errors.append("Q6 invalid: captured_at is a placeholder (snapshots are captured before the run)")

    if front.get("reconstructed", "").lower() in {"true", "yes"} and risk in {"2", "3"}:
        errors.append("a reconstructed run record is a compensating control, not evidence; it may not carry class 2/3")

    action_log = section(text, "Action log")
    if not action_log:
        errors.append("Q2 missing: no '## Action log' section")
    elif len(re.findall(r"^\|\s*\d+", action_log, re.MULTILINE)) < 1:
        errors.append("Q2 incomplete: action log has no numbered rows")

    verification = section(text, "Verification")
    if not verification:
        errors.append("verification section missing: a run record must link claims to commands")

    info["action_rows"] = len(re.findall(r"^\|\s*\d+", action_log, re.MULTILINE))
    return errors, info


def find_records(root: Path) -> list[Path]:
    return sorted((root / "docs" / "agent-runs").glob("RUN-*.md")) if (root / "docs" / "agent-runs").is_dir() else []


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check that a change's provenance chain resolves.")
    parser.add_argument("--root", default=".", help="repository root")
    parser.add_argument("--pr", type=int, default=None, help="pull request number under test")
    parser.add_argument("--commit-sha", default=None, help="head commit SHA under test")
    parser.add_argument("--record", default=None, help="check one record file directly")
    parser.add_argument("--allow-missing-record-if-docs-only", action="store_true",
                        help="permit a missing record when the caller asserts a docs-only change")
    parser.add_argument("--expect-fail", action="store_true",
                        help="self-test mode: succeed only if the gate reports a failure")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"usage error: {root} is not a directory", file=sys.stderr)
        return 2

    candidates = [Path(args.record)] if args.record else find_records(root)
    errors: list[str] = []
    checked: list[dict] = []

    selected = candidates
    if args.commit_sha and candidates and not args.record:
        matching = [p for p in candidates
                    if parse_frontmatter(p.read_text(encoding="utf-8")).get("commit_sha", "").startswith(args.commit_sha[:7])
                    or args.commit_sha.startswith(parse_frontmatter(p.read_text(encoding="utf-8")).get("commit_sha", "x"))]
        selected = matching

    if not selected:
        if args.allow_missing_record_if_docs_only:
            message = "no run record found; caller asserted a docs-only change (level 1 ceiling)"
            print(json.dumps({"status": "pass_with_warning", "warning": message}) if args.json else f"WARN: {message}")
            return 1 if args.expect_fail else 0
        errors.append("no run record found in docs/agent-runs/ for this change")

    for record in selected:
        if not record.exists():
            errors.append(f"record does not exist: {record}")
            continue
        problems, info = check_record(record, root, args.pr, args.commit_sha)
        errors.extend(f"{record.name}: {p}" for p in problems)
        checked.append(info)

    if args.json:
        print(json.dumps({"status": "fail" if errors else "pass", "errors": errors, "records": checked}, indent=2, default=str))
    else:
        for info in checked:
            print(f"record: {info['record']} (action rows: {info['action_rows']})")
        for error in errors:
            print(f"FAIL: {error}")
        if not errors:
            print("PASS: provenance chain resolves for this change")

    if args.expect_fail:
        if errors:
            print("PASS: the gate correctly reported a failure (self-test)")
            return 0
        print("FAIL: the gate passed a record that should have failed (self-test)")
        return 1
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
