# AGENTS.md — standing contract for AI agents

<!-- Under 150 lines. Depth belongs in links, not here. Read order: GOVERNANCE.md → this file → SCOPE.md → the active issue → the matching skill. -->

## 1. What this repository is

A **governance pack for agent-written software**: eighteen skill files, a kernel, copy-ready artifacts, and six stdlib-only check scripts (seven checks with the negative-control suite) that check the artifacts. It is documentation plus validators — there is no application, no server, and no user data. "Working" means `validate_pack.py` passes, the tests pass, and a stranger can resolve a merged change's provenance from the repository alone.

| Path | What lives here | Read-only for agents? |
|---|---|---|
| `governance-pack/` | the shipped pack: 18 skills, templates, scripts, memory contract | no |
| `governance-pack/scripts/` | validators and their negative controls | no — every rule needs a test |
| `governance-pack/examples/` | one fully resolved provenance chain | **yes** (it is the fixture the gate runs against) |
| `docs/decisions/` | ADRs — the reasons behind load-bearing choices | append only |
| `docs/agent-runs/` | run records, one per PR | you write these |
| `docs/blackboard/` | deltas and leases | you write these |
| `docs/evidence/`, `docs/releases/` | evidence index, release manifests | append only |
| `prompts/` | versioned prompts + `PROMPT_INDEX.md` | **yes** — a change needs a new version |
| `agents-proposed.zip` | **removed in v1.7.0** (sha256 `1efe4117…`); the pre-v1.2 draft as a blob was unscannable | recoverable from git history: `git show a37d31f:agents-proposed.zip` |

## 2. Authority order

1. The owner's explicit instruction in the active session.
2. Accepted ADRs in `docs/decisions/` and `GOVERNANCE.md`.
3. This file.
4. The matching skill under `governance-pack/`.

Two sources disagree and you cannot tell which wins → stop and ask. Never pick silently, and never resolve a contradiction by editing the weaker document.

## 3. Session start, before any work

1. `git log --oneline -1` and `git status --short` — the baseline is what exists, not what you remember.
2. Read `GOVERNANCE.md`, then this file, then `SCOPE.md`.
3. Read the skill that matches the task and say which one you are using.
4. Read `docs/blackboard/leases/` for a live lease on the same task.

## 4. Hard stops

- Never commit secrets, tokens, personal data, or a full third-party document. Commit the hash and the reference.
- Never edit `prompts/*.md` in place: add a version and a row in `PROMPT_INDEX.md`.
- Never write a success claim (`done`, `fixed`, `passing`, `ready`) next to a command you did not run in this session.
- Never approve or merge your own work. Merge is the owner's decision; the owner's standing grant may authorise it, and the grant is recorded in the PR body.
- Never let a validator rule land without a test that failed first.
- Never change a gate, the join key, or a retention rule without a class-3 ADR.

## 5. Evidence contract

Every change ships: a prompt file, a run record (`docs/agent-runs/`), a delta, a released lease, and rows in `docs/evidence/INDEX.md`. `commit_sha` joins the record to the change by ancestry (head or ancestor). The checks:

```bash
python3 governance-pack/scripts/validate_pack.py --root governance-pack
python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py'
python3 governance-pack/scripts/check_prompt_index.py --root .
python3 governance-pack/scripts/provenance_gate.py --root . --pr <n> --commit-sha <sha>
python3 governance-pack/scripts/check_blackboard.py --root .
python3 governance-pack/scripts/check_doc_paths.py --root governance-pack
python3 governance-pack/scripts/check_release_manifest.py --root .
```

## 6. Report shape

One word first — `READY`, `UNVERIFIED`, `BLOCKED`, `HOTFIX` — then what changed, the evidence, the provenance fields, and last: `Skipped / not checked: … · Residual risk: …`. An empty "not checked" line is a claim that nothing was skipped; make sure it is true.
