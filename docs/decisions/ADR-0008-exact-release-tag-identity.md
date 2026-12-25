# ADR-0008: bind release manifests to exact source and tag commits

- **Status:** accepted (2026-12-26 under ADR-0005)
- **Date:** 2026-12-26
- **Risk class:** 3 (release identity and CI gate semantics)
- **Deciders:** @beripalliquarterssachivalayam-ctrl (repository owner), with per-change agent ownership delegated under ADR-0005; approval recorded in PR #11
- **Supersedes:** ADR-0006 (proposed v1.6.2 exact-tag-identity decision)
- **Prompt/run reference:** `prompts/2026-12/governance-release-identity-audit-v1.7.1.md`; `docs/agent-runs/RUN-2026-12-26-r171i.md` and `RUN-2026-12-26-r171x.md`

## Context

A fresh review of the v1.7.0 mainline found that `check_release_manifest.py` still accepted 7–39 character `source_commit` abbreviations, did not pin the tag's exact commit target, and did not prove that the source commit was an ancestor of the release tag. It also appended a generic "checked against source and tag" note after entering the legitimate pending-tag branch. That wording could be read as evidence that the tag had actually been checked.

PR #9 had implemented parts of exact tag identity on a parallel v1.6.2 branch, but by the time this review ran, PR #10 had merged v1.7.0 to main. PR #9 was therefore three commits behind and diverged. Its code and successful CI results did not establish the safety of the new v1.7.0 mainline. This decision carries the necessary invariant forward on a clean branch from current main.

## Decision

1. Every release manifest has exactly one valid 64-character SHA-256 digest row, exactly one full 40-character `source_commit` row, and exactly one semver Tag row whose version matches the manifest filename.
2. Identity-label rows are counted before accepting parsed values. Duplicate or malformed rows fail; a later well-formed row cannot hide an earlier malformed duplicate.
3. Before the tag exists, a release PR must contain one explicit `tag_commit` row with literal `PENDING`; `--allow-pending-tags` may report only `PASS-WITH-PENDING` after checking the source commit and source-tree digest. It must say the tag target and tagged-tree checks remain unverified.
4. Once a tag exists, ordinary strict validation requires a full 40-character `tag_commit` row equal to `git rev-parse refs/tags/<tag>^{commit}`. The one explicitly named `--allow-tag-event <tag>` mode is permitted only for the exact tag-push event while the manifest still says `PENDING`; it validates the actual tag target, tagged-tree digest, and source ancestry, and reports `PASS-TAG-EVENT`, never final release verification.
5. When the tag exists, CI verifies all three release identity legs: the declared digest at `source_commit`, the same digest at the tagged tree, and `source_commit` as an ancestor of the tag target.
6. Git command failures and timeouts fail closed as validation errors; they do not produce a traceback or success-shaped output.
7. Published tags are never moved to make a check pass. Existing release manifests are bound to the exact tag targets currently returned by GitHub. No tag is created or changed by this PR.

## Three-phase release procedure

**Phase A — release PR:** prepare the manifest with its full source SHA and digest and an explicit `tag_commit = PENDING` row. Pull-request CI may report only `PASS-WITH-PENDING` while that release tag does not exist.

**Phase B — tag event:** after the PR is merged, create the tag at the intended release commit. The `v*` tag-push workflow runs `--allow-tag-event <tag>`; it requires a matching manifest, confirms that the tag resolves to a commit, reproduces the declared digest from the tagged tree, and proves source ancestry. It reports `PASS-TAG-EVENT`, which is explicitly intermediate and not complete release binding.

**Phase C — binding push:** replace `PENDING` with the exact 40-character tag target SHA in a docs-only commit on `main`. The normal strict push workflow must pass with no pending exception. A missing or mismatched binding then fails. No published tag is moved to satisfy CI.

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
| Tag absent during release PR | explicit `PENDING` only after Git's missing-ref exit code 1; source-only `PASS-WITH-PENDING` |
| Tag just pushed, binding still pending | exact tag-event mode verifies resolved target, tagged digest and ancestry; `PASS-TAG-EVENT` only |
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
- The pre-tag PR window is source-only by design. Tag-event CI verifies the concrete tag and tagged tree; the following strict `main` push closes the lifecycle by checking the committed exact tag target.
- Git tags are mutable refs. The exact `tag_commit` makes a move detectable on the next verification, but it does not itself prevent a user with direct write permission from moving a tag.
- This repository is private on GitHub Free and repository rulesets return HTTP 403. CI is not a server-enforced protection against direct writes. The limitation and compensating controls remain in `GOVERNANCE.md` and `docs/evidence/ruleset-snapshot.md`.
- No second human or independent model is available in this review environment. The accompanying challenge record is a same-model adversarial pass, not independent approval.

## Reconsideration

Revisit if GitHub provides immutable release-tag enforcement for this repository, if the artifact boundary changes, or if a different release identity model is adopted. Until then, exact `source_commit`, `tag_commit`, digest and ancestry are mandatory.


## Owner acceptance (2026-12-26)

The repository owner delegated per-change ownership for this repository in the current chat instruction: **"now you are the owner = go ahead"**. Under ADR-0005, this is the dated grant for PR #11, risk class 3, limited to release-identity hardening, preservation of the PR #9 audit trail, and the associated README/evidence updates. The challenge review is recorded in `docs/reviews/CHALLENGE-2026-12-26-pr11.md`; it is a same-model adversarial challenge, not an independent second-human or cross-model review.

The instruction to proceed is recorded as the owner's waiver of the 24-hour cooling-off period for this specific PR. Rationale: exact-head validation passed, the challenge review and provenance trail are recorded, and the merge is a merge commit without changing release tags or repository settings. This grant does not authorize tag creation/movement, secret acceptance, evidence deletion, licence changes, or repository-settings changes.
