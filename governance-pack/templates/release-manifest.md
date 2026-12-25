# Release v<semver> — <yyyy-mm-dd>

<!-- Place at docs/releases/v<semver>.md and commit it BEFORE pushing the tag. -->

## Identity

| Field | Value |
|---|---|
| Tag | `v<semver>` |
| `source_commit` (what the digest covers) | `<40-char sha of the last commit that changed the artifact>` |
| Artifact | `<dist/<name>-<version>.<ext>>` |
| Artifact digest (sha256) | `<sha256>` |
| Reproduce | `<one command a reader can run at the tag, e.g. git ls-tree -r <tag>:<path> \| sha256sum>` |
| Build identity | `<workflow run URL / local build command>` |
| Ruleset snapshot | `docs/evidence/ruleset-<yyyy-mm-dd>.json` (or "n/a — plan does not support rulesets") |
| SBOM reference | `<path or "not produced — reason">` |
| Evidence index row | `docs/evidence/INDEX.md#<anchor>` |

## Provenance join (Q5)

- Requester of the headline change: `@<handle>` (`issue #<n>`)
- Run records included: `docs/agent-runs/RUN-*.md` (`<count>`)
- Prompts used: `<paths + hashes>`
- Approving review: `<PR #n, reviewer handle, date>`

## What ships

- `<user-visible change, one line>`
- `<user-visible change, one line>`

## Verification performed

| Check | Command | Result |
|---|---|---|
| tests | `<command>` | <n> passed, exit 0 |
| provenance | `python3 governance-pack/scripts/provenance_gate.py ...` | exit 0 |
| secrets | `gitleaks ...` | exit 0 |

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
