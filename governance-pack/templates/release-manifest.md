# Release v<semver> — <yyyy-mm-dd>

<!-- Commit this manifest before pushing the release tag. -->

## Identity

| Field | Value |
|---|---|
| Tag | `v<semver>` |
| `tag_commit` (exact commit the tag must resolve to) | `<40-char commit SHA>` |
| `source_commit` (commit whose governance-pack subtree is digested) | `<40-char commit SHA>` |
| Artifact | `governance-pack/` |
| Artifact digest (sha256) | `<64-char sha256 of git ls-tree -r <source_commit>:governance-pack output>` |
| Reproduce | `git ls-tree -r <source_commit>:governance-pack | sha256sum` and verify the same digest at `<tag>` |
| Build identity | `<workflow run URL / local build command>` |
| Ruleset snapshot | `docs/evidence/ruleset-<yyyy-mm-dd>.json` (or `n/a — plan does not support rulesets`) |
| SBOM reference | `<path or "not produced — reason">` |
| Evidence index row | `docs/evidence/INDEX.md#<anchor>` |

The tag target SHA is recorded explicitly because a matching subtree alone does not prove release identity. CI requires the tag to exist, checks its exact target against `tag_commit`, verifies the tagged subtree digest, and verifies that `source_commit` is an ancestor of the tagged commit.

## Provenance join (Q5)

- Requester of the headline change: `@<handle>` (`issue #<n>`)
- Run records included: `docs/agent-runs/RUN-*.md` (`<count>`)
- Prompts used: `<paths + hashes>`
- Approving review: `<PR #n, reviewer handle, date>`

## What ships

- `<user-visible change, one line>`

## Verification performed

| Check | Command | Result |
|---|---|---|
| tests | `<command>` | <n> passed, exit 0 |
| provenance | `python3 scripts/provenance_gate.py ...` | exit 0 |
| release identity and digest | `python3 scripts/check_release_manifest.py --root .` | exit 0 |

## Known limitations

- `<what is deliberately not covered>`

## Rollback

```bash
<exact revert or redeploy command>
```

Irreversible effects: `<data migrations, external side effects, or "none">`

## Security blockers

- [ ] no known critical vulnerability in shipped dependencies
- [ ] no live secret in history
- [ ] no unauthorised data flow
- [ ] no unapproved trust boundary
- [ ] no poisoned memory entry that is load-bearing

`Skipped / not checked: <items or none> · Residual risk: <items or none>`
