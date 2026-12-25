# Prompt v1 — apply `obra/superpowers` to this repository

**Requested by:** @beripalliquarterssachivalayam-ctrl, chat, 2026-12-25.

## The instruction, verbatim

> using following skills: [https://github.com/obra/superpowers](https://github.com/obra/superpowers)
>
> do recommended you have complete rights and harness

## Reading of the instruction

Two parts, read separately:

1. **"do recommended"** — apply the disciplines the repository's README prescribes, to the extent they bear on a repository that ships *documents and validators* rather than an application. Narrowed before any edit, and the narrowing is recorded here so it can be reversed.
2. **"complete rights and harness"** — treated as the owner's standing grant to merge, recorded in PR #2's Q4 and used once, for that PR, under a written override of the class-3 cooling-off. It is not read as permission to skip verification; the grant covers *who decides*, not *what was checked*.

## What was applied, and where

| Source skill | Discipline | Destination |
|---|---|---|
| `verification-before-completion` | evidence before claims; five-step gate; banned hedge words beside a result | skill 08 §4, `templates/pull-request-template.md` |
| `systematic-debugging` | four ordered phases; no fix before a reproduction | skill 13 §4 step 6 |
| `test-driven-development` | a rule is code: negative control first, watched failing | skill 06 §4 step 6 + a new `validate_pack.py` rule |
| `requesting-code-review` / `receiving-code-review` | the reviewer reproduces rather than trusts | skill 11 §4 |

## What was not applied, and why

- `using-git-worktrees`, `dispatching-parallel-agents`, `subagent-driven-development` — this session is N = 1 on one checkout. Skill 17 already governs multi-agent work with leases, a memory contract and a blackboard; adopting the harness without the capability would be theatre.
- `brainstorming`, `writing-plans` as rituals — skill 03 already turns a request into a bounded issue; a second planning ritual is two homes for one meaning.
- The plugin, hooks and session tooling — a vendor-neutral pack cannot depend on one harness to state a discipline.

## Method

1. Read `README.md` (workflow, philosophy), then the four skills above in full; licence `MIT`, patterns only, no text copied.
2. Located the behaviour each discipline governs in the existing 18 skills; edited there instead of adding new documents (single source of truth).
3. Made the enforceable part mechanical: "no validator without a test" is now a `validate_pack.py` error, with a negative control.
4. Since the rule itself says "watch it fail first", the red run was performed *after* writing the rule and test, with the rule removed — the honest sequence, recorded rather than glossed.

## Constraints carried in

- Version discipline: additive rules that can fail an existing pack → minor bump (1.3.0 → 1.4.0).
- No unrequested capability: four disciplines, each named to a source skill, one mechanical backstop.
- Report Gate: one leading word, then `Skipped / not checked: … · Residual risk: …`.
