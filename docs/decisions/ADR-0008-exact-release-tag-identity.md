# ADR-0008: bind release manifests to exact source and tag commits

- **Status:** proposed for owner acceptance
- **Date:** 2026-12-26
- **Risk class:** 3 (release identity and CI gate semantics)
- **Deciders:** repository owner; implementation prepared under the existing dated delegation in ADR-0005, with final approval reserved to the owner
- **Prompt/run reference:** `prompts/2026-12/governance-release-identity-audit-v1.7.1.md`; run record added with PR #11

## Context

A fresh review of the v1.7.0 mainline found that `check_release_manifest.py` still accepted 7–39 character `source_commit` abbreviations, did not pin the tag's exact commit target, and did not prove that the source commit was an ancestor of the release tag. It also appended a generic "checked against source and tag" note after entering the legitimate pending-tag branch. That wording could be read as evidence that the tag had actually been checked.

PR #9 had implemented parts of exact tag identity on a parallel v1.6.2 branch, but by the time this review ran, PR #10 had merged v1.7.0 to main. PR #9 was therefore three commits behind and diverged. Its code and successful CI results did not establish the safety of the new v1.7.0 mainline. This decision carries the necessary invariant forward on a clean branch from current main.

## Decision

1. Every release manifest has exactly one valid 64-character SHA-256 digest row, exactly one full 40-character `source_commit` row, and exactly one semver Tag row whose version matches the manifest filename.
2. Identity-label rows are counted before accepting parsed values. Duplicate or malformed rows fail; a later well-formed row cannot hide an earlier malformed duplicate.
3. Before the tag exists, a release PR may omit the `tag_commit` binding and use `--allow-pending-tags`. The result must be `PASS-WITH-PENDING` and must explicitly say the tag target and tagged-tree checks are still pending. It must not say the tag was checked.
4. Once a tag exists, a full 40-character `tag_commit` row is mandatory, including when the caller supplied `--allow-pending-tags`. Its value must exactly equal `git rev-parse refs/tags/<tag>^{commit}`.
5. When the tag exists, CI verifies all three release identity legs: the declared digest at `source_commit`, the same digest at the tagged tree, and `source_commit` as an ancestor of the tag target.
6. Git command failures and timeouts fail closed as validation errors; they do not produce a traceback or success-shaped output.
7. Published tags are never moved to make a check pass. Existing release manifests are bound to the exact tag targets currently returned by GitHub. No tag is created or changed by this PR.

## Two-stage release procedure

**Phase A — release PR:** prepare the manifest with its full source SHA and digest; leave `tag_commit` as `PENDING`. Pull-request CI may report only `PASS-WITH-PENDING` while that release tag does not exist.

**Phase B — after merge:** create the tag at the intended release commit. Immediately add its exact 40-character target SHA to the manifest in a docs-only follow-up commit. Strict push CI must then pass. If the tag exists but the exact binding is absent, malformed or different, validation fails.

This sequence avoids trying to put a merge commit's SHA inside a file that must be committed before that merge commit exists.

## Threat coverage

| Threat | Required detector |
|---|---|
| Abbreviated source SHA | full 40-character source field requirement |
| Duplicate or malformed identity row | count all labelled identity rows and reject ambiguity |
| Tag row names another release | Tag value must match manifest filename |
| Tag moved to a later descendant with identical pack tree | exact `tag_commit` mismatch |
| Tag moved to unrelated history with identical pack tree | exact target mismatch and source ancestry failure |
| Tag tree differs from declared artifact | tagged-tree digest mismatch |
| Source tree differs from declared artifact | source-tree digest mismatch |
| Tag absent during release PR | explicit `PENDING` only after Git's missing-ref exit code 1; not a verified result |
| Tag exists but manifest omits its target | hard failure, even in pending mode |
| Git invocation unavailable, times out, or returns an unexpected tag-lookup error | fail-closed error; only missing-ref exit 1 may be pending |

## Alternatives considered

| Option | Consequence | Decision |
|---|---|---|
| Keep source abbreviations and digest-only tag comparison | abbreviations are repository-context dependent; same-tree tag movement remains undetected | rejected |
| Require tag SHA before the release PR | impossible to know a future merge commit SHA before merge | rejected |
| Allow pending tags with no distinct output | a reader can mistake pending for verified | rejected |
| Explicit pending before tag, exact binding and strict verification after tag | a narrow pre-tag window remains, but it is visible and closed by the post-tag commit | accepted |

## Consequences and residual risk

- A manifest now identifies the full source commit, exact release tag target, and content digest as separate values.
- The checker proves identity and consistency; it does not prove that the artifact contents are correct or safe.
- The pre-tag PR window remains deliberate. It cannot prove the future tag target until the tag exists; strict push CI is the post-tag gate.
- Git tags are mutable refs. The exact `tag_commit` makes a move detectable on the next verification, but it does not itself prevent a user with direct write permission from moving a tag.
- This repository is private on GitHub Free and repository rulesets return HTTP 403. CI is not a server-enforced protection against direct writes. The limitation and compensating controls remain in `GOVERNANCE.md` and `docs/evidence/ruleset-snapshot.md`.
- No second human or independent model is available in this review environment. The accompanying challenge record is a same-model adversarial pass, not independent approval.

## Reconsideration

Revisit if GitHub provides immutable release-tag enforcement for this repository, if the artifact boundary changes, or if a different release identity model is adopted. Until then, exact `source_commit`, `tag_commit`, digest and ancestry are mandatory.
