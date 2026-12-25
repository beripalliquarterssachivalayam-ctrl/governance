# Prompt v1 — apply `mattpocock/skills` to this repository

**Requested by:** @beripalliquarterssachivalayam-ctrl, chat, 2026-12-25.

## The instruction, verbatim

> using following skills: [https://github.com/mattpocock/skills](https://github.com/mattpocock/skills)
>
> do recommended

## Reading of the instruction (and why)

The repository is a catalogue of ~40 skills with no single "recommended" list, so "do recommended" had to be narrowed before any work started. Narrowed to: **apply the skills whose recommendations bear on what this repository is** — a pack made entirely of agent-facing documents — and stop there.

- `skills/productivity/writing-for-agents/SKILL.md` + `SKILL-MECHANICS.md` — how to write a skill, an `AGENTS.md` line, or any doc an agent reaches by a pointer. Applied to all 18 `SKILL.md` descriptions.
- `skills/engineering/pr/SKILL.md` — the shape of a PR body: summary, smallest visual, evidence, merge danger. Applied to `templates/pull-request-template.md` and skill 05.

Read and deliberately **not** applied this turn, because each is a larger change and a decision for the owner: `grill-me` / `grill-with-docs` (would add a glossary and a grilling ritual), `tdd` (would change how the validators are developed), `improve-codebase-architecture` (a survey of the pack's own structure), `retro`.

## Method

1. Read the two skills from the GitHub API at `main` on 2026-12-25; licence checked (`MIT`, so patterns may be used; the pack still copies no text).
2. Measure the current state before changing it: 18 descriptions, 567 words, all model-invoked.
3. Apply the pointer rules: front-load the trigger word, list branches not capabilities, cut what the body already says.
4. Make each new rule enforceable rather than aspirational — a validator check plus a negative-control test per rule.
5. Keep the pack's own process: prompt hash, run record, blackboard delta, lease, evidence index rows.

## Constraints carried in

- Vendor-neutral: no provider-specific frontmatter (`disable-model-invocation`) even where the source recommends the mechanism.
- No unrequested capability: every edit names the finding it answers.
- Semantic versioning: a new rule that can fail an existing adopter's pack is a minor bump (1.2.0 → 1.3.0), not a patch.
- Report format: one leading word, then `Skipped / not checked: … · Residual risk: …`.

## Output shape

A PR whose body is itself written to the `pr` skill's shape, a new kernel reference stating the standard, two enforced rules with tests, and this change's own provenance chain.
