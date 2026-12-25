# ADR-0006: release manifests pin the exact tag target

- **Status:** superseded by ADR-0008 (accepted 2026-12-26)
- **Date:** 2026-12-26
- **Risk class:** 3 (release provenance and CI verification)
- **Deciders:** repository owner; implementation prepared under the existing time-limited delegation in ADR-0005
- **Prompt/run reference:** `docs/agent-runs/RUN-2026-12-26-v162a.md`

## Context

ADR-0004 requires a release tag to identify the release merge commit and requires the distributed `governance-pack/` subtree digest to reproduce from that tag. The v1.6.1 verifier compared subtree digests but did not record the tag's expected commit SHA. Therefore a tag could move to a different descendant commit that retained the same subtree, and the digest check alone could not distinguish the move. The previous implementation also treated a missing local tag as a note rather than a failure.

The repository is private on GitHub Free. A direct ruleset API check returned HTTP 403, so the server-side protected-branch/ruleset control is not available here. The workflow is a verification mechanism, not an enforcement barrier against a user with direct write permission.

## Decision proposed

1. Release manifests must contain both `source_commit` (the pack tree being digested) and `tag_commit` (the exact commit the release tag is expected to identify).
2. The release verifier fails closed if either field or the tag is missing or malformed.
3. The verifier resolves the local tag to a commit, compares its SHA to `tag_commit`, compares the pack-tree digest at `source_commit` and at the tag, and verifies that `source_commit` is an ancestor of the tagged commit.
4. CI checks out full history and tags. A shallow or tagless checkout is not accepted as release verification evidence.
5. Existing release tags are not moved. Their manifests are amended with the tag targets currently returned by GitHub; subsequent runs verify the expected identity.
6. This check proves identity and consistency, not the quality, safety, or correctness of the shipped pack contents.

## Consequences

- A tag moved to another commit fails even when the pack subtree is unchanged.
- A missing tag or missing tag identity cannot degrade into a green result.
- Release manifests carry one additional SHA that readers can independently compare with GitHub.
- The check remains dependent on the local Git objects/tags being fetched; CI explicitly fetches full history and tags.

## Threat table

| Abuse or failure | Detector |
|---|---|
| Manifest omits the tag identity | `check_release_manifest.py` missing-field failure |
| Tag does not exist locally | exact `refs/tags/<tag>^{commit}` resolution fails |
| Tag moved to another commit with the same pack tree | `tag_commit` mismatch |
| Tagged tree differs from the declared digest | tagged-tree digest mismatch |
| Source commit is unrelated to release history | `git merge-base --is-ancestor` failure |
| Tree is consistently hashed but contains a defect | not covered; requires code/content review and tests |

## Supersession record

This proposal is retained as the historical origin of the exact `tag_commit` invariant. ADR-0008 supersedes and extends it with full source-SHA validation, duplicate/malformed identity-row rejection, explicit pre-tag/tag-event/post-tag phases, and fail-closed Git error handling. ADR-0008 was accepted for PR #11 under the repository owner's per-change delegation in ADR-0005. The v1.6.2 implementation branch was not merged; its run record, prompt, delta and challenge review remain preserved as historical evidence.

## Reconsideration

Revisit if the artifact boundary changes, if the release tag model changes, or if the repository gains server-side immutable release controls. The exact tag SHA remains mandatory unless a stronger independently verifiable release identity replaces it.
