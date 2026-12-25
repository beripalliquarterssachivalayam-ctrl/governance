# Prompt v1 — production-readiness pass with `addyosmani/agent-skills`

**Requested by:** @beripalliquarterssachivalayam-ctrl, chat, 2026-12-25.

## The instruction, verbatim

> using following skills: [https://github.com/addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
>
> fix and finalize ensuring without gaps, leaks, contradicts and make sure production readiness

## Reading of the instruction

Four acceptance criteria, taken literally, applied to the repository as a whole rather than to the four skills alone:

| Criterion | What was checked |
|---|---|
| **no gaps** | artefacts the pack requires of adopters but does not ship (licence, prompt register, `AGENTS.md`, `GOVERNANCE.md`, `SCOPE.md`, PR template, status notes, release manifest); a merged PR with no run record; stale numbers in `AUDIT.md` |
| **no leaks** | secret-shaped strings, tokens, emails, absolute sandbox paths, third-party text in committed files |
| **no contradictions** | repository settings vs the pack's own rules; documents claiming artefacts that do not exist; historical counts presented as current |
| **production readiness** | licence present and consistent, version consistent across 18 skills + manifest + README + changelog, release manifest with a recomputable digest, a tag, CI covering every new check, tests for every rule |

## Skills used, and what they contributed

- `shipping-and-launch` → the pre-launch checklist shape: code quality, security, documentation, and the "every launch reversible, observable, incremental" test. Mapped onto a docs-and-validators repo.
- `security-and-hardening` → treat committed files as a trust boundary: no secrets, no PII, no absolute host paths; name the asset and the abuse case before adding a control.
- `code-review-and-quality` → the review grid used for the sweep (correctness, security, consistency, documentation).
- `documentation-and-adrs` → the licence, release manifest and prompt register as first-class artefacts, not afterthoughts.
- `constraint-driven-development` → a constraint that is not enforced drifts: each new rule lands as a script check with a negative control.

## Constraints carried in

- The pack's own rules bind this change: prompt version, run record, delta, released lease, evidence rows, version bump, one PR.
- No vendor dependency, no new runtime, no network at test time (stdlib only).
- The licence text is added once and byte-compared in two places, rather than typed twice and hoped over.

## Output shape

A PR that states each finding, the fix, and the check that now prevents the regression; a release manifest with a digest computed from the tagged tree; and the mandated closing line.
