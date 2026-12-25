# ADR-0002: merge strategy must preserve the commits that records cite

- **Status:** accepted
- **Date:** 2026-12-25
- **Risk class:** 3 (it changes what a merged change can prove)
- **Deciders:** @beripalliquarterssachivalayam-ctrl
- **Prompt/run reference:** `docs/agent-runs/RUN-2026-12-25-f1n4.md`

## Context

Skill 04 recommended squash-only merging ("one change, one SHA"). Skill 16 joins a run record to history by commit ancestry. The two rules contradict each other at the moment of merge:

- **Squash merge** replaces the branch's commits with one new commit. The `commit_sha` a record cites is no longer an ancestor of `main`, so the provenance check fails on `main` — the very place an auditor looks.
- **Rebase merge** rewrites every commit hash. Same result, for the same reason.
- **Merge commit** keeps the original commits reachable as ancestors of the merge commit. Ancestry holds; the record stays verifiable after merge, not just in the pull request.

This was found while preparing to merge the change that introduced the rule. A rule that only holds before merge is a rule that fails the first audit.

## Decision

1. **A repository that verifies provenance by commit ancestry after merge uses merge commits** (or fast-forward merges of already-linear history). Squash and rebase are allowed only when the record's join is verified against the pull request and the repository accepts that the chain is closed at the pull request, not on `main`.
2. **Skill 04 states the trade-off** instead of recommending squash unconditionally, and skill 16 states the post-merge requirement.
3. **This repository uses merge commits** for that reason. The cost is a busier history; the benefit is that every record stays resolvable on `main`.

## Consequences

- Positive: `provenance_gate.py` passes on `main` after every merge, not only in the PR.
- Negative: history is not linear; `git log --first-parent` is the readable view. Adopters who prefer squash must record the trade-off and accept a pull-request-scoped chain.
- The pack's own example repository is unaffected: it ships no merge history.

## Threat note (class 3)

| Abuse case | Boundary that stops it | Test or monitor that proves the boundary |
|---|---|---|
| Squash keeps a red provenance gate green before merge, then loses the link | the rule is written in two skills and in this ADR; the post-merge CI run is the proof | the `validate-pack` workflow runs the provenance step on `main` after merge |
| A record is rewritten after merge to match a squash commit | records are append-only; a changed record is a new record | review + `check_blackboard.py` on the delta that documents the change |
| An adopter copies the squash default and inherits the defect | skill 04 names the consequence next to the recommendation | `governance-pack/AUDIT.md` known weaknesses |

## Reconsideration trigger

Revisit if GitHub exposes a durable, immutable per-pull-request object id that survives squash and rebase and is available to a workflow without extra permissions (then the join could move to that id and squash could return as the default).
