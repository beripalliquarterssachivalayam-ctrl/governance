# Ruleset and repository-settings snapshot

**Verified:** 2026-12-25 · **Plan/visibility:** GitHub Free · **private** · **Repository:** `beripalliquarterssachivalayam-ctrl/governance`

This file is the record `templates/ruleset-snapshot.md` exists to produce. It states what GitHub enforces here today — verified against the API in this session, not remembered — and what covers the gaps. If a line changes, update this file in the same change and date it.

## Verified state (GitHub API, 2026-12-25)

| Setting | Verified value | Source |
|---|---|---|
| Visibility | `private` | `gh api repos/…/governance` → `"visibility": "private"` |
| Rulesets | unavailable — API returns 403 *"Upgrade to GitHub Pro or make this repository public to enable this feature"* | `gh api repos/…/rulesets` |
| Branch protection | not readable by the agent integration (API 403); on a private Free personal repository it is unavailable in any case | `gh api …/branches/main/protection` + free-tier truth table |
| Merge methods | merge commit **allowed**, squash **allowed**, rebase **allowed** | repository settings response |
| Delete head branch on merge | **off** (deliberate deviation, `GOVERNANCE.md` §5: the branch is the agent session's workspace) | repository settings response |
| Default branch | `main` | repository settings response |

Earlier revisions of this snapshot's predecessors (`GOVERNANCE.md`, release manifests v1.5.0–v1.6.1) described this repository as public. It is private. The free-tier truth table is unaffected (it states what each plan/visibility combination enforces); the repository-specific claims were wrong and are corrected in v1.7.0.

## What enforces what, while rulesets are unavailable

| Control | Enforced by GitHub? | Compensating control | Human who checks |
|---|---|---|---|
| Required status checks | no (private Free) | CI workflow `validate-pack` on every push and pull request; a red run is visible on the PR before merge | Owner (merge decision) |
| Required human review | no | `CODEOWNERS` names the owner for the evidence mechanism; class-3 approval is the owner's recorded grant plus a challenge review (`ADR-0005`, `docs/reviews/`) | Owner |
| Merge strategy = merge commit only | **no — squash/rebase still enabled in settings** | merges executed as `gh pr merge --merge`; PR template states the rule; accepted risk #6 in `GOVERNANCE.md` §6 | Owner |
| Secret scanning / code scanning | no (private Free) | `validate_pack.py` secret scan in CI (pattern-based, in-repo) | CI + Owner |
| Default token permissions | workflow-level `contents: read` in `.github/workflows/validate-pack.yml` | — | CI configuration itself |

## Owner actions pending (agent token cannot perform these)

The agent integration receives API 403 for repository updates ("Resource not accessible by integration", verified 2026-12-25). These are recorded here instead of claimed:

1. **Disable squash and rebase merges** in Settings → General → Merge pull request, leaving merge commits only. Until done, accepted risk #6 (`GOVERNANCE.md` §6) stands.
2. **Decide visibility deliberately.** Public on Free would gain enforced rulesets, secret scanning, code scanning and unmetered standard runners — and publish every file and the full history. Private keeps the manual gate described above. Either is defensible; drifting between what the docs claim and what the settings say is not. Record the decision as an ADR in `docs/decisions/`.

## Re-verification

Re-run the three API calls above before each release (or when the plan changes), update the dates and values, and note the change in `docs/evidence/INDEX.md`. A snapshot older than its re-verify date is a claim, not evidence.
