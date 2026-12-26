# Builder Instructions — Governance Pack Enhancement (Branch → PR → Protected `main`)

**Repository:** `beripalliquarterssachivalayam-ctrl/governance`
**Pack:** `governance-pack/` (v1.7.1)
**Base commit (from audit report):** `d5fa729`
**Source:** "Foundation-First Skill Harness — Audit and Update Report" (2026-12-26)

**Status of this document:** Written without repository access. Nothing here has been executed. Every claim in the audit report is unverified until the builder reproduces it.

---

## 0. Session contract (read first)

1. **One batched goal per session.** Deliver the skill-pack enhancement as one PR. Do not mix in releases, tooling changes, or unrelated cleanups. Those become separate sessions.
2. **Decide "finish or stop" before starting.** Write the decision in the first status note.
   - **Finish** means: all Part B steps complete, all checks pass, PR open and mergeable.
   - **Stop** means: stop at the last clean commit boundary, with the branch pushed, the PR left as draft, and a "Next step" line in the PR description.
   - Do not leave a half-applied skill, a failing check, or an unpushed commit. Either finish the current commit or revert it before stopping.
3. **Use checks as summaries, not transcripts.** Record for each check: command, pass/fail, and counts (for example, "83 tests, 0 failures"). Link the CI run. Do not paste full CI logs into the PR or the chat.
4. **Merge authority is GitHub's merge state, plus the required checks and approvals.** See Part C4 for the exact query.

---

## Part A — Analysis of the audit report

### A1. What is sound
- **Scope discipline:** 18 skills each received a disposition. No gates, counts, or formats changed. No version bump or tag.
- **Honesty:** the report states it was a single-session self-review, that the walk test was manual, and that independent review was not run.
- **Sound rejections:** merging or retiring skills would break the validator's fixed 18-skill rule. The 18th skill was correctly proposed as a class-3 change (ADR plus validator update), not slipped in.
- **Specific, small gap closures:** idea-stage discovery (03), session-workspace branch exception (04), screenshot alt text (05), fail-first testing (08), accessibility trap (10), bug-diagnosis trigger (13), provider-switch procedure (16), foundation row F8 (00).

### A2. Concerns to resolve before merge
1. **Direct commits to `main` are the wrong default.** They bypass review, CI, and clean rollback. Use a branch and PR (Part C).
2. **Renumbering race in skill 03.** The report says parallel edits raced and were fixed sequentially. Verify final step numbers, and verify every file that cites skill 03's steps. A stale cross-reference is the most likely silent break.
3. **Self-review only.** The same session wrote and checked the edits. Require an independent challenge review or a human reviewer before merge.
4. **Audit file location.** `AUDIT-2026-12-26-harness.md` sits inside `governance-pack/`. Confirm no validator, glob, or doc-path check treats it as a skill or a broken link. If unsure, move it to `docs/audits/`.
5. **Unreproduced numbers.** "+24/−12 lines," "83 tests," "119 paths," and "4 releases verify" must each be rerun, not copied.
6. **Shallow clone.** The release-manifest check passed only after full history and tags were fetched. CI must use `fetch-depth: 0` and fetch tags, or local and CI results will disagree.
7. **Matrix tokens.** Tokens such as `N1→10`, `17+15`, and `12★` must be defined in the pack. Otherwise a reader cannot distinguish "not applicable" from "owned elsewhere."
8. **Thin KEEP evidence.** Thirteen skills are kept on a presence check alone. Record one concrete example per KEEP, or accept the risk explicitly in the PR.
9. **Accessibility deferral.** Accessibility is currently owned by the kernel (F8), skill 03, and skill 10. The standalone skill is deferred. Record this as an open decision, not as closed.
10. **Walk test is manual.** A scripted check of the nine contract headings per skill would strengthen this. It changes a gate, so it belongs in a separate PR.

---

## Part B — Builder task (in order)

### B1. Baseline (no edits)
```bash
git fetch --all --tags --prune
git status --short
git rev-parse --short origin/main
git merge-base --is-ancestor d5fa729 origin/main && echo "base OK"
```
**Stop and report** if the working tree is dirty or `d5fa729` is not an ancestor of `origin/main`. Do not guess.

### B2. Reproduce the report's checks
```bash
python3 governance-pack/scripts/validate_pack.py --root governance-pack
python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py'
python3 governance-pack/scripts/check_doc_paths.py
python3 governance-pack/scripts/check_prompt_index.py
python3 governance-pack/scripts/check_blackboard.py
python3 governance-pack/scripts/check_release_manifest.py --strict
```
Record one summary line per check. Any failure blocks the PR until explained. Never edit a manifest, hash, or test to make a check pass.

### B3. Create the branch
```bash
git switch -c gov/skill-harness-v1.7.2 origin/main
```

### B4. Apply changes as small commits
One logical change per commit, each followed by a validator rerun:
1. `docs(kernel): add F8 readability foundation to 00`
2. `docs(issues): add idea-stage discovery and UI accessibility criterion to 03`
3. `docs(branches): require owner and deletion date for session-workspace exception in 04`
4. `docs(pr): require alt text for screenshot evidence in 05`
5. `docs(agents): require failing check before behaviour change in 08`
6. `docs(review): add accessibility row to 10`
7. `docs(day-to-day): add bug-diagnosis trigger to 13`
8. `docs(evidence): add provider-switch procedure to 16`
9. `docs(audit): add harness audit report under docs/audits/`

### B5. Verify scope
```bash
git diff --stat origin/main...HEAD
git diff --name-only origin/main...HEAD
```
Only the eight skill files and the audit file may change. No version, tag, changelog, manifest, or ADR may change.

### B6. Cross-reference check
- Grep for references to skill 03's step numbers and to `I0`.
- Grep for references to skill 16's step numbers.
- Confirm all added links resolve (`check_doc_paths.py`).

### B7. Push and open the PR
```bash
git push -u origin gov/skill-harness-v1.7.2
gh pr create --draft --base main --head gov/skill-harness-v1.7.2 \
  --title "Harness audit: close 8 evidenced gaps in governance-pack skills (no gate changes)" \
  --body-file .github/pull_request_template.md
```
Use the Part D body if no template exists. Mark ready for review only after Part C4 passes.

---

## Part C — Getting changes into `main` the professional way

**Principle:** `main` is protected. Changes arrive only through a pull request that passes required checks and has the required approvals. Nobody pushes directly to `main`, including the owner.

### C1. One-time repository setup (Settings → Branches → rule for `main`)
- Require a pull request before merging.
- Require status checks to pass. Select the validator and test jobs. Enable "Require branches to be up to date before merging."
- Require conversation resolution.
- Require linear history.
- Block force pushes and branch deletion.
- Approvals: **1** if a second maintainer exists. If solo, **0**, relying on required checks plus a recorded challenge review. GitHub does not let an author approve their own PR.
- Optional: `CODEOWNERS` entry for `governance-pack/`; signed commits.

Emergency bypass, if ever needed, uses the pack's merge gate (skill 07) and is logged. Do not invent a new path.

### C2. Per-change workflow
1. Branch from up-to-date `main`.
2. Conventional commits (`docs:`, `fix:`, `chore:`).
3. Draft PR early so CI runs.
4. Ready for review when Part C4 is satisfied.
5. Review (human, or recorded challenge review if solo).
6. Squash-merge. Delete the branch, or record the session-workspace exception (skill 04).
7. Pull `main` locally and confirm the result.

### C3. Releases are separate
Version bump, changelog, and tag go in their own PR after this one merges.

### C4. Merge gate (use GitHub's state, not pasted logs)
Merge only when all are true:
```bash
# REST: lowercase mergeable_state. Expect "clean".
gh api repos/beripalliquarterssachivalayam-ctrl/governance/pulls/<N> --jq '.mergeable_state'

# GraphQL: uppercase mergeStateStatus. Expect "CLEAN".
gh pr view <N> --json mergeStateStatus,reviewDecision,isDraft
```
- `mergeable_state` / `mergeStateStatus` is `clean` / `CLEAN`.
- `isDraft` is false.
- `reviewDecision` satisfies the approval rule in C1.
- Required checks are green (the state above already reflects this).

If the value is `unknown`, wait briefly and query again. Do not read logs to decide.
If the value is `blocked`, `behind`, `dirty`, or `unstable`, act on that specific state: update the branch, resolve conflicts, or fix the failing required check. Read the single failing check's summary only, then link its run.

Caution: `clean` reflects branch protection, not the quality of our evidence. Part F still applies.

### C5. Things never to do
- Force-push to `main` or a shared branch.
- Commit a secret, even temporarily. If it happens: rotate first (skill 12), then rewrite history only with explicit owner approval.
- Merge with failing or skipped required checks.
- Edit a manifest or test to make it pass.

---

## Part D — Pull request body (if no template exists)

```
## Summary
Closes 8 evidenced gaps across governance-pack skills. No gate, count, format, version, or tag changed.

## Changes
- 00: F8 readability foundation row
- 03: idea-stage discovery (I0), accessibility criterion for UI work, steps renumbered 1–8
- 04: session-workspace exception records owner and deletion date
- 05: screenshot evidence requires alt text
- 08: failing check before behaviour change
- 10: accessibility row in plausible-but-wrong table
- 13: bug-diagnosis trigger
- 16: provider-switch procedure (step 9)
- docs/audits: harness audit report

## Evidence (one line per check; CI run links)
- validate_pack.py: PASS — 18 skills, 3 truth-table copies, 2 licences
- unittest: PASS — <N> tests, 0 failures — <run link>
- check_doc_paths.py: PASS — <N> paths
- check_prompt_index.py: PASS — <N> rows
- check_blackboard.py: PASS
- check_release_manifest.py --strict: PASS — <N> releases
- Scope: <N> files changed, all in expected set
- Cross-reference (03 steps, 16 steps, I0): PASS — <details>

## Review status
- Author self-review: done
- Independent challenge review: <pending | done — link>

## Open decisions (not in this PR)
- Standalone accessibility skill (18→19; needs ADR)
- Release version bump and tag (separate PR)
- Automated nine-heading contract check (separate PR; changes a gate)

## Risk and rollback
Prose-only changes plus one audit file. Rollback: revert the squash commit.

## Session outcome
Finish | Stop — Next step: <one line>
```

---

## Part E — Owner decisions needed

1. Approve the branch-and-PR path and enable the C1 protection rule.
2. Choose the approval count: 1 with a second maintainer, or 0 for solo plus challenge review.
3. Decide on the standalone accessibility skill (ADR and 18→19 change) or defer it.
4. Confirm the audit file location (`governance-pack/` or `docs/audits/`).
5. Authorise the release PR separately, when ready.

---

## Part F — Done means

- Every B2 check passes and is summarised in the PR with a CI link.
- Every claim in the audit report is either reproduced or marked unverified.
- No commit touches `main` directly. The change reaches `main` only by a squash-merged PR that satisfies C4.
- The session ended in an explicit Finish or Stop state, with no half-applied changes.
- Open decisions are listed in the PR, not silently closed.
