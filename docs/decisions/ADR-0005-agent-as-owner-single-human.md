# ADR-0005: an agent acts as owner, with compensating controls and a sunset

- **Status:** accepted, time-limited
- **Date:** 2026-12-25
- **Risk class:** 3 (it changes who decides, which is the one thing a governance pack exists to fix)
- **Deciders:** @beripalliquarterssachivalayam-ctrl — the human owner, by delegation in chat ("now you are the owner")
- **Prompt/run reference:** `docs/agent-runs/RUN-2026-12-25-o7w1.md`

## Context

The pack states, in the kernel and in skill 11, that an agent never approves or merges its own work, and that nobody may waive review for a class-3 change. This repository has one human. That human has delegated ownership of the repository to the agent session that writes it.

Those two facts cannot both be honoured by pretending. Every change in the last five pull requests was authored and merged by the same agent, under a recorded grant, with no second opinion. Left unstated, that is exactly the failure mode this pack is written against: a control that appears to work because nobody wrote down what it does not cover.

## Options

| Option | Consequence | Verdict |
|---|---|---|
| Refuse the delegation; stop until a second human exists | honest, and halts all maintenance of a pack whose whole purpose is to be usable by one person | rejected |
| Continue as now, with the grant implied | the pack's own rule is quietly void; the next reader cannot tell | rejected |
| Accept the delegation **in writing**, name the controls that replace the missing reviewer, cap what the delegation may touch, and set a date to revisit | the arrangement is visible, bounded, and auditable | **accepted** |

## Decision

1. **The agent acts as owner** for this repository: it may approve and merge its own changes when every gate in `GOVERNANCE.md` §3 is green and the grant is recorded in the PR body's Q4 row.
2. **Every class-3 change carries a challenge review** in `docs/reviews/` (template: `governance-pack/templates/challenge-review.md`): a separate pass briefed to break the change, with the attacks run, the results, and its own blind spots. It is weaker than a second human and the record says so.
3. **The delegation does not extend to**: accepting a secret exposure, deleting or rewriting evidence, editing a prompt file in place, changing the licence, or waiving the challenge review. Those stop and wait for a human.
4. **The grant is per change and dated.** A grant recorded for PR #5 does not authorise PR #9.
5. **Sunset: 2027-01-24**, or the arrival of a second human, whichever is first. At that point this ADR becomes `superseded` and the arrangement is re-decided.

## Consequences

- Positive: the repository keeps working with one person, and the single point of failure is a written, dated, bounded risk instead of an unstated one.
- Negative: **an agent reviewing its own work is systematically worse at finding its own errors** — the five defects in this pack's history were found by *using* the machinery, not by re-reading it. The challenge review is designed around that fact (attack the check, do not re-read the prose), and it still misses what the author cannot see.
- The next human to join inherits a readable record of what was decided alone, and where to look first.

## Threat note (class 3)

| Abuse case | Boundary | Detector |
|---|---|---|
| The agent treats the delegation as authority to skip a gate | gates are scripts, not prose; CI runs them on every push | `validate-pack` workflow, all steps required |
| The grant is stretched from one change to the next | grants are dated and per-change in Q4 | `RUN-*` records name the grant; the challenge review names the PR |
| A challenge review becomes a rubber stamp | it must name attacks run with commands and exit codes, plus its blind spots | the template's fields are checkable by a reader; an empty "what broke" is itself a finding |
| Evidence is edited to match a failure | records are append-only; corrections are new records citing the old | `docs/evidence/INDEX.md` retention rules; `check_prompt_index.py` catches a rewritten prompt |

## Reconsideration trigger

A second human joins; or an escaped defect is traced to a change this arrangement merged; or the sunset date arrives.
