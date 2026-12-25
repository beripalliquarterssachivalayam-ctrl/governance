# ADR-0001: join a run record to a commit by ancestry, not equality

- **Status:** accepted
- **Date:** 2026-12-25
- **Risk class:** 3 (it changes the pack's evidence mechanism)
- **Deciders:** @beripalliquarterssachivalayam-ctrl (owner), on a finding raised during the v1.2.0 review
- **Prompt/run reference:** `docs/agent-runs/RUN-2026-12-25-f1n4.md`

## Context

The pack's v1.2.0 gate required a run record's `commit_sha` to equal the pull request's head SHA. That rule is impossible to satisfy: the run record is committed **inside** the change it describes, so committing the record moves the head. A conforming record could therefore never be written for the commit that contains it, and the only ways to pass were to (a) commit the record afterwards (which the pack calls a compensating control, not evidence) or (b) write a false SHA.

The defect was found by applying a review lens to the pack itself, not by a user report. Left in place it would have taught every adopter to falsify a field on their first change.

## Options considered

| Option | Cost | Benefit | Verdict |
|---|---|---|---|
| A. Require equality with the head | none to implement | trivially checkable | **rejected** — unsatisfiable; invites a false field |
| B. Record committed after the merge | none | works mechanically | **rejected** — the pack's own rule says a reconstructed record is a compensating control at level 0–1, and it cannot gate the merge |
| C. Join by ancestry: the record names a commit that is the head or an ancestor of it, proved with `git merge-base --is-ancestor` | one function, three tests | satisfiable, still tight (a record cannot cite a commit outside the change), works unchanged in CI with full history | **accepted** |
| D. Drop `commit_sha` and join on the PR number only | small | simple | **rejected** — the PR number is mutable history under force-push and rebase; the SHA is the only stable key |

## Decision

A run record's `commit_sha` must name a commit that is either the head SHA under test or an ancestor of it. `provenance_gate.py` proves this with git and fails closed: when git history is unavailable it does not silently pass, it reports that the join could not be verified unless the two values share a prefix.

CI checks out with `fetch-depth: 0` so the ancestry check has the history it needs.

## Consequences

- Positive: the field becomes writable and truthful; the join stays tight; the rule is now mechanically checkable in the same CI job that already verifies the prompt hash.
- Negative: a shallow checkout silently weakens the check to a prefix comparison. Mitigated by an explicit `fetch-depth: 0` and by an error message that says the join was unverified rather than passed.
- The eight documentation statements that asserted equality were corrected in the same commit; a rule and its text drifting apart is how a gate becomes theatre.

## Threat note (class 3)

| Abuse case | Boundary that stops it | Test or monitor that proves the boundary |
|---|---|---|
| An agent cites any old commit it did reach to make its record "join" | ancestry is relative to the change under test, so an unrelated commit fails | `TestCommitJoin.test_record_pointing_outside_the_change_fails` |
| A shallow clone makes the check pass by default | `is_ancestor` returns `None` (not `True`) without history, and the gate then requires a prefix match | explicit `fetch-depth: 0` in `validate-pack.yml` |
| The rule is changed quietly to keep a red PR green | this ADR plus the tests; the mechanism is a class-3 path in `CODEOWNERS` terms | `provenance_gate.py --expect-fail` in CI, which fails if the gate stops being able to fail |

## Reconsideration trigger

Revisit if GitHub exposes an immutable per-push identifier in the pull request payload that survives rebase (then option D becomes safe), or if adoption shows records routinely spanning more than one commit such that ancestry becomes ambiguous.
