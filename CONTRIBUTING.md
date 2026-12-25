# Contributing

## The loop

1. **A prompt or an issue with a boundary**: acceptance criteria, non-goals, the files in scope, the command that proves it works, and a risk class. `GOVERNANCE.md` §4 defines the classes.
2. **A branch from `main`**, one change per branch, with a lease in `docs/blackboard/leases/` while an agent is working.
3. **A pull request from `.github/pull_request_template.md`**, every section filled or marked not-applicable *with a reason*.
4. **Evidence run in this session**: a command and its exit code. `should pass` is not a result; anything unrun goes in `Skipped / not checked`.
5. **A merge commit**, by someone who is not the author. Records join on commit ancestry and squash discards the commits they cite (`docs/decisions/ADR-0002`).

## What gets a change sent back

- Evidence not run, or run against a different revision.
- Files outside the declared scope without a `SCOPE-CHANGE` note.
- A run record whose `commit_sha` is not inside the change.
- A new rule with no test that can fail.
- Secrets, personal data, or a whole third-party document in the diff.
- A prompt file edited in place instead of versioned.

## Where things live

| Path | What |
|---|---|
| `governance-pack/` | the shipped pack: 18 skills, templates, seven checks, memory contract |
| `docs/agent-runs/` | one run record per PR |
| `docs/blackboard/` | deltas (results) and leases (who is working) |
| `docs/evidence/INDEX.md` | gate results, retention rules, provenance drills |
| `docs/decisions/` | ADRs |
| `docs/releases/` | release manifests with a reproducible digest |
| `prompts/` + `PROMPT_INDEX.md` | versioned prompts; immutable once cited |

## Reporting a security problem

See [`SECURITY.md`](SECURITY.md). Do not open a public issue for a vulnerability.
