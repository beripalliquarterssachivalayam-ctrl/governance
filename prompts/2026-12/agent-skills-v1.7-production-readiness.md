# Prompt v1 — production-readiness pass with `addyosmani/agent-skills` (v1.7.0)

**Requested by:** @beripalliquarterssachivalayam-ctrl, chat, 2026-12-25.

## The instruction, verbatim

> use the following skills: [https://github.com/addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
>
> and make it production ready ensuring without any gaps, leaks, contradicts, confusions, darks pots, bugs, lacks.... include what really required

## Reading of the instruction

Concrete acceptance criteria, taken literally and applied to the whole pack, not only to the code a reader sees first:

| Criterion | What was checked |
|---|---|
| **no gaps** | artefacts the pack demands but does not ship or does not list as required; checks named in one document but missing from another; a repository settings snapshot that is/template-described but absent |
| **no leaks** | secret-shaped strings, absolute sandbox paths, and opaque binary blobs that no scanner in the pack can read |
| **no contradictions** | version strings across manifest, skills and READMEs; check/script counts across five documents; documented visibility and merge settings versus the live repository; a ruleset template that forbids the merge strategy the pack mandates |
| **no dark spots / bugs** | every checker attacked with a deliberately broken fixture: missing tags, missing folders, duplicate register rows, unbackticked install paths, a missing `captured_at` row, a fractional PR number |
| **include what really required** | each fix lands as a script rule with a negative-control test in the same change, or is recorded as an owned risk with a control — not as prose |

## Skills used, and what they contributed

Source inspected 2026-12-25 by cloning `addyosmani/agent-skills` at commit `702dac3bb2282d8c88c003acb15070e21331cd08` (MIT, verified from its `LICENSE`). Patterns only; no upstream text is copied into this pack (see `governance-pack/PROVENANCE.md`).

- `shipping-and-launch` → the pre-launch checklist shape (code quality, security, documentation, reversible/observable/incremental), applied as the structure of the final verification sweep and the release manifest.
- `security-and-hardening` → threat-model-first: name the trust boundary before the control. Applied to the unscannable `agents-proposed.zip` blob (a boundary no check could read) and to workflow templates whose steps passed unconditionally.
- `constraint-driven-development` → a constraint that is not enforced drifts; every new rule landed tests-first, and several existing "enforced" claims were found to have no mechanism behind them and were given one.
- `code-review-and-quality` → the five-axis review (correctness, readability, architecture, security, performance) plus dead-code hygiene: the sweep found unreachable code in the test suite and a template CI gate that could not fail.
- `documentation-and-adrs` → the governing decision recorded as `ADR-0006` in the repository's existing ADR format, matching the convention already in `docs/decisions/`.
- `doubt-driven-development` → the challenge-review discipline already required by `ADR-0005`, restated as: attack the artifact claim by claim and reconcile findings before declaring readiness.
- `test-driven-development` → red first: each validator change was preceded by a failing negative-control test run in this session.
- `debugging-and-error-recovery` → reproduce → minimise → fix root cause → guard against recurrence, for each defect found by attack.
- `ci-cd-and-automation` → quality-gate pipeline shape (pinned actions, fail-closed steps, no interpolated event data) applied to the shipped workflow template.
- `deprecation-and-migration` → removal done loudly: the zip blob is removed with its hash and recovery commit recorded, not silently deleted.

## Constraints carried in

- The pack's own rules bind this change (ADR-0005 delegation, sunset 2027-01-24): prompt version, run record, delta, released lease, evidence rows, challenge review, version bump, one PR.
- Class 3 (gates and validators change), so an ADR and a challenge review are required; the owner instruction is this chat message, recorded in the PR body.
- No vendor dependency, no new runtime, no network at test time (stdlib only, Python 3.10+).
- Historical evidence (past release manifests, changelog entries, run records) is not rewritten; corrections are appended visibly, per the v1.6.0/v1.6.1 precedent.
- Repository settings this agent's token cannot change (visibility, squash/rebase toggles) are recorded with the exact owner action, never claimed as done.

## Output shape

Pack v1.7.0: fail-closed checks with tests, a correct install path, contradiction-free current-state documents, and a release manifest whose digest reproduces from its tag; evidence rows and a challenge review in the PR; closing line in the mandated shape.
