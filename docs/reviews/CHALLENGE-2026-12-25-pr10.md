# Challenge review — PR #10 (v1.7.0, fail-closed checks)

**What this is.** A second pass briefed to break the change, required by `ADR-0005` for class-3 work. It is not a second opinion.

## The change under attack

- PR: `#10` · risk class: `3` (gates and validator rules change; decision in `ADR-0007`)
- Claim under test: *every check now fails on the state it exists to reject, the install path works verbatim, and the current-state documents agree with the manifest and the live repository.*

## Attacks run, worst first

| # | Attack | Result | What it proves |
|---|---|---|---|
| 1 | Run the release check in a shallow clone (the checkout this session started in: tags v1.5.0/v1.6.0 absent) | before: notes + `PASS: …reproduces from its source commit and tag`. after: `FAIL: tag … is not present locally, so the digest was NOT verified from the tag — run git fetch --unshallow --tags` | the exact vacuous-PASS shape of the v1.6.1 defect is closed; `--allow-pending-tags` prints `PASS-WITH-PENDING`, never a bare PASS |
| 2 | Run `INSTALL.md` path A **verbatim** in an empty repository | before: `cp: cannot create regular file '.github/workflows/ci.yml'` (exit 1) — a second dead instruction of the class v1.6.0 claimed to have swept. after: steps 1–3 exit 0, six checks green, gate fails closed pre-PR | the install trial is evidence now, not a citation of a previous trial |
| 3 | Delete the `captured_at` row / empty the Verification table / set `pr_number: 7.5` / point `--record` at a missing file | before: all pass or traceback. after: Q6/Q-verification errors, integer error, exit 2 | provenance rows that used to be optional-by-accident are required |
| 4 | Register a prompt twice (stale hash first, correct second) | before: PASS (dict overwrite). after: `duplicate row` failure | the register cannot hide a stale row behind a correct one |
| 5 | Point `check_blackboard.py` / `check_doc_paths.py` at an empty root; name a deleted template in a bare `cp` code block | before: PASS with zero checked / PASS (unbackticked paths invisible). after: fail-closed errors naming the remedy and the missing file | absence and the historical dead-instruction form are both caught |
| 6 | Ship the old CI template against its own rules | `|| true` ×2, `echo "no linter configured yet"` passing, a `templates/ruleset-main.json` path that does not exist after install, unpinned pip, no Python in two jobs, and the docs-only bypass wired on. All removed; new steps fail closed until adapted | a gate that cannot fail was dressed as a gate in the template every adopter copies |
| 7 | Compare the pack against the live GitHub API | docs said **public**, API says **private** (rulesets 403); docs said merge-commit-only, settings allow squash/rebase; agent PATCH settings → 403. Recorded in `docs/evidence/ruleset-snapshot.md` + accepted risks, owner actions named | the contradiction was real, and the part the agent cannot fix is now an owned action, not prose |
| 8 | Hunt version/count drift mechanically | root README 1.6.0 vs manifest 1.6.1; "four/five/six/seven checks" across five documents; `scripts/README.md` listing 3 of 6 scripts | drift is now validator-enforced (README versions, scripts list), not vigilance |
| 9 | Read the committed binary nobody scans | `agents-proposed.zip`: 76 files, contents scanned — no secrets (only hit: a scanner's own pattern string). Removed anyway: unscannable-by-design is the defect | a governance pack should not carry a dark spot it defines others against |
| 10 | Re-run my own first patch application | same-file parallel edits silently lost updates; the suite stayed red (12 failures) until patches were reapplied atomically and grep-verified | the tests-first discipline caught a failure in the fixing process itself; recorded in the run record |

## What survived

- All 59 negative-control tests (39 existing + 20 new), green after being red against the pre-fix scripts.
- The worked example chain, all eight historical run records, and releases v1.5.0–v1.6.1 still verify under the stricter gate (`--root .` bulk ancestry pass).
- The clean-room install: verbatim steps 1–3 exit 0; the six no-PR checks pass in an empty repository with no network and no setup.

## What broke

Everything in the table above that says "before" — most importantly a PASS line that claimed tag reproduction in shallow clones, and an install instruction that failed verbatim one release after the previous dead instruction was announced swept. Both are the same lesson the pack keeps re-learning: claims survive by being checked, not by being written.

## Blind spots

- Same author. The challenge review attacks mechanisms; it cannot supply the second human `ADR-0005` names as missing.
- `--allow-pending-tags` is a deliberate pre-merge hole: a manifest merging in that window is only caught post-merge by the strict push run. Accepted in `ADR-0007`, recorded here again because it is the weakest point of the fix.
- PR #9 (parallel `fix/v1.6.2-integrity-audit` branch, v1.6.2) overlaps this change in the release check, tests, workflow and several documents. Merge order is the owner's decision; whichever lands second needs a rebase pass. This review does not cover that branch's changes.
- Repository settings the agent token cannot change (visibility, squash/rebase toggles) remain owner actions; the snapshot records the verified state, not a fix.
- No hosted product-repository trial: adoption under deadline is still untested, as `GOVERNANCE.md` §6 risk #5 says.

## Verdict

`holds` — accepted by the agent as owner under `ADR-0005`, dated 2026-12-25, sunset 2027-01-24. The two owner actions (settings toggles, visibility decision) and the PR #9 sequencing decision are explicitly not this verdict's to make.
