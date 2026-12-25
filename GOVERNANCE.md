# GOVERNANCE.md — operating model

**Owner:** @beripalliquarterssachivalayam-ctrl · **Adopted:** 2026-12-25 · **Plan/visibility:** GitHub Free · **private** (verified via the GitHub API 2026-12-25; earlier revisions of this file said public — that was wrong) · **Re-verify:** 2027-06-23 (180 days)

## 1. Source of truth

The repository at a specific commit SHA is the only source of truth. Chat history, vendor sandboxes, CI logs and any memory layer are supporting evidence. A memory entry that conflicts with a committed ADR, run record or line of text loses.

> **Attribution rule.** Every merged change answers six questions from durable records — requester, action log, model and prompt version, approver, release artifact, capability at run time — joined by the commit SHA. Missing link: unmergeable for class 2 and 3.

> **Universal rule.** No implementation claim without evidence. *Done, fixed, passing, ready* appear only beside the command that proves them and its exit code.

## 2. Roles

| Role | Who | May decide | May not |
|---|---|---|---|
| Owner | @beripalliquarterssachivalayam-ctrl | scope, risk acceptance, merge, release, credential scope, rule changes | delegate accountability |
| Implementer | human or agent | how to build inside the boundary | approve or merge its own work |
| Reviewer | a human other than the author | approve / request changes | approve without running anything |

## 3. Gates

| Gate | Exit artifact | Stop condition | Owner |
|---|---|---|---|
| G1 Definition | issue or prompt file with criteria and risk class | missing requester or criteria | Requester |
| G2 Design | ADR for any class-3 change | unverified capability is load-bearing | Owner |
| G3 Build | branch + PR with evidence block | work outside the file boundary | Implementer |
| G4 Verify | fresh command output + run record | any claim without output | Reviewer |
| G5 Merge | approved PR + complete provenance | author is the approver, or chain broken | Owner |
| G6 Release | release manifest with digest + index row | no digest or no rollback note | Owner |

## 4. Risk classes

| Class | Test | Required evidence |
|---|---|---|
| 1 | text and comments; one command reverts it | PR + revert command |
| 2 | docs, templates, additive validator rules | plus run record, prompt hash, delta |
| 3 | gates, join key, retention, merge strategy, release artefacts | plus ADR, capability snapshot, owner approval |

## 5. Integration rules (repo-specific, recorded so they are not folklore)

- **Merge with a merge commit, never squash or rebase.** Records join by commit ancestry; squash and rebase discard the commits they cite (`docs/decisions/ADR-0002`). A change that lands squashed closes its chain at the pull request, which this repository does not accept.
- **The head branch is kept after merge.** `delete_branch_on_merge` is off, because the branch is the agent session's workspace. This is a documented deviation from skill 04's default, not an oversight; the branch is deleted by hand when the session ends.
- **The repository is private on Free, so GitHub does not enforce rulesets or branch protection here** (`gh api …/rulesets` returns 403: upgrade or make public). The compensating control is `docs/evidence/ruleset-snapshot.md` — the verified settings, dated — plus CI `validate-pack` and the owner's merge. Making the repository public is the owner's decision; it gains rulesets, secret scanning and unmetered runners, and publishes everything in it.
- **Squash and rebase merges are still enabled in repository settings**, contrary to the merge-commit rule above. The agent's token cannot change repository settings (API 403, verified 2026-12-25); the owner action is recorded as accepted risk #6 below. Until it is done, the control is procedural: merges happen with `gh pr merge --merge` and the PR template names the merge-commit requirement.
- **No second human exists.** Class-3 approval is the owner's written instruction in chat, recorded in the PR body and in `docs/evidence/INDEX.md`. The 24-hour cooling-off may be waived in writing; the waiver and its rationale are recorded, never assumed.

## 6. Accepted risks (owner-signed)

| # | Risk | Compensating control | Owner | Revisit |
|---|---|---|---|---|
| 1 | **One human, so no second opinion on any merge** | challenge review for every class-3 change, recorded in `docs/reviews/` (`ADR-0005`) | @beripalliquarterssachivalayam-ctrl | 2027-01-24 |
| 2 | **The agent acts as owner** — an author approving its own work, which the pack forbids | delegation is per-change, dated, and limited; gates are scripts run by CI, not prose; challenge review required | @beripalliquarterssachivalayam-ctrl | 2027-01-24 |
| 3 | A release tag can be moved after publication | manifest pins the full source SHA and exact `tag_commit`; CI verifies source digest, tagged digest and source-to-tag ancestry (`ADR-0008`) | @beripalliquarterssachivalayam-ctrl | each release |
| 4 | Prose rules (fresh evidence, root cause first) have no detector | one mechanical backstop per rule where possible; the rest is named in `governance-pack/AUDIT.md` §Known weaknesses | @beripalliquarterssachivalayam-ctrl | each release |
| 5 | The pack has never been adopted by a real team under deadline | clean-room install trial recorded in `INSTALL.md`; the first adopter is the real test | @beripalliquarterssachivalayam-ctrl | at first adoption |
| 6 | **Repository settings still allow squash/rebase merges**, which would discard the commits run records cite | merges use `--merge` and the PR template states the rule; owner to disable squash/rebase in Settings (agent token receives API 403 — verified 2026-12-25, `docs/evidence/ruleset-snapshot.md`) | @beripalliquarterssachivalayam-ctrl | 2027-01-24 |

A risk accepted here is a decision, not an absence. If a row has no control, it is not ready for production — fix it or delete the row and say why.

## 7. Evidence locations

`docs/agent-runs/` run records · `docs/blackboard/` deltas and leases · `docs/evidence/INDEX.md` gate results, retention and drills · `docs/releases/` manifests · `docs/decisions/` ADRs · `prompts/PROMPT_INDEX.md` the prompt register.
