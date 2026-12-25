# ADR-0003: the provenance gate selects records by PR instead of blaming every record

- **Status:** accepted
- **Date:** 2026-12-25
- **Risk class:** 3 (it changes what the gate reads as evidence)
- **Deciders:** @beripalliquarterssachivalayam-ctrl
- **Prompt/run reference:** `docs/agent-runs/RUN-2026-12-25-w2b1.md`

## Context

`provenance_gate.py --pr N --commit-sha X` validated **every** record in `docs/agent-runs/` against PR N. With one record that is correct. With two it is not: the record for PR 1 fails with "pr_number 1 does not match the PR under test 2", even though that record is doing exactly what it should.

Unlike ADR-0001 this defect could not appear in the worked example — `examples/` ships one chain. It surfaced the first time the mechanism was used on a repository with history, which is the normal case for anyone adopting it.

## Options

| Option | Verdict |
|---|---|
| Keep one-record-per-repository semantics and document the limit | **rejected** — it converts a gate into a gate for repositories with exactly one change |
| Delete old records so the gate keeps passing | **rejected** — retention rules (skill 16) keep run records forever, on purpose |
| Select records that belong to the PR under test; skip the rest with a printed reason; fail if none match | **accepted** — the gate answers the question it is asked, and the skip is visible, not silent |

## Decision

1. When `--pr` is given, a record whose `pr_number` names a different PR is **skipped**, and the skip is printed (`skip: RUN-… is evidence for PR 1, not PR 2`).
2. A record with no `pr_number`, or a malformed one, stays selected — absence is not a claim about another PR, and `check_record` reports it.
3. If no record matches the PR under test, the gate **fails**: the skip is a filter, never an excuse.
4. When `--commit-sha` is given without `--pr`, ancestry selection is unchanged.

## Consequences

- Positive: the gate works on a repository with history; each change is judged by its own evidence.
- Negative: a record that is silently mislabelled with another PR's number would now be skipped rather than caught. The mitigation is that the skip line prints the number it claims, so the audit trail shows the mismatch.
- Two new negative controls: another PR's record is skipped and the gate still passes; with no record for the PR under test, the gate fails.

## Threat note (class 3)

| Abuse case | Boundary that stops it | Test or monitor |
|---|---|---|
| An agent mislabels its record with a later PR number so a failing chain is skipped | the skip line prints the claimed PR number next to the record name, in the same output a reviewer reads | `test_record_for_another_pr_is_skipped_not_failed` prints the reason |
| Skipping hides the absence of evidence entirely | selection failure is an error, not an empty pass | `test_no_record_for_this_pr_fails_closed` |

## Reconsideration trigger

Revisit if records begin to span multiple PRs (a stacked change), in which case `pr_number` becomes a list and selection must match any of them.
