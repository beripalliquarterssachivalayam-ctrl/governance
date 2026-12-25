# ADR-0004: a release manifest digests a subtree and the tag points at the merge

- **Status:** accepted
- **Date:** 2026-12-25
- **Risk class:** 3 (it defines how a release is proved)
- **Deciders:** @beripalliquarterssachivalayam-ctrl
- **Prompt/run reference:** `docs/agent-runs/RUN-2026-12-25-p5r2.md`

## Context

The release-manifest template asks for "tag, commit SHA, artifact digest" as three facts about one object. For a pack distributed by copying a directory, they cannot all be the same object:

- The digest must cover a tree that exists **before** the manifest is written, or the manifest would have to contain its own hash.
- The tag must point at a commit **on `main`**, which only exists after the merge — and the merge commit cannot be named by a file inside the change it merges.

This is the same shape as ADR-0001: a record cannot contain the hash of the thing that contains it. Writing the fields as if they were one value would have produced a manifest that is either circular or false.

## Decision

1. **The digest covers the distributed subtree**, `governance-pack`, at a named `source_commit` — the last commit that changed it.
2. **The tag points at the merge commit** of the pull request that ships the manifest and the tag.
3. The manifest states both SHAs and says why they differ. A reader can reproduce the digest with one command:

   ```bash
   git ls-tree -r <source_commit>:governance-pack | sha256sum
   ```

4. **`scripts/check_prompt_index.py`** joins this release: a prompt register that is not checked drifts on the first busy day, and the register is part of the evidence mechanism (risk-classes.md rule 4).

## Consequences

- Positive: every field is verifiable from the repository alone; the digest is reproducible without network access or a build system.
- Negative: two SHAs in one manifest invites "which one is the release?". Mitigated by naming the roles (`source_commit` is what was digested; the tag is what people check out) and by the reproduction command.
- Because the digest covers a subtree, a change to `docs/` after the source commit does not invalidate the release — which is correct: the released artifact is the pack.

## Threat note (class 3)

| Abuse case | Boundary | Detector |
|---|---|---|
| The tag is moved after publication | the manifest names the source commit and its digest; re-tagging cannot produce the same tree | `git archive <source_commit> governance-pack \| sha256sum` vs the manifest |
| A manifest is written from memory rather than measured | the digest is 64 hex characters that either match or do not | the same command, run by any reader |
| The register drifts from the prompt files | `check_prompt_index.py` in CI, with two negative controls | `test_prompt_index_catches_a_stale_hash` |

## Correction — same day

The decision as first written said "reproduce with `git ls-tree -r <source_commit>:governance-pack | sha256sum`". That command is **wrong for this purpose**: `git archive` writes a pax global header containing the commit id, so an identical tree digests differently at every commit, and a reader who runs it against the tag gets a mismatch on an untampered artifact.

Amended rule: digest the **tree listing**, not an archive.

```bash
git ls-tree -r <commit-or-tag>:governance-pack | sha256sum
```

It depends only on paths, modes and blob hashes, so it is identical at every commit that ships the same tree — verified at `0979864`, `27df37d`, the v1.5.0 merge commit, and through the tag itself. The finding goes in the threat note's own terms: a reproduction command that fails on a good artifact is worse than no command, because it trains readers to ignore the check.

## Reconsideration trigger

Revisit if the pack gains a build step that produces a single artifact file — then the digest should cover that file and the two-SHA split disappears.
