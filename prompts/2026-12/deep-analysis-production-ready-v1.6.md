# Prompt v1 — deep analysis of the previous report, make it production ready

**Requested by:** @beripalliquarterssachivalayam-ctrl, chat, 2026-12-25.
**Authority:** the same message delegated ownership of the repository to the agent ("now you are the owner"), recorded as `docs/decisions/ADR-0005`.

## The instruction, verbatim

> using following skills: [https://github.com/mattpocock/skills](https://github.com/mattpocock/skills)
>
> deep analyse the report and make it production ready. now you are the owner
>
> [the closing `Skipped / not checked` and `Residual risk` lines of the previous report, quoted in full]

## Reading of the instruction

Three parts:

1. **"deep analyse the report"** — treat my own closing lines as a bug list, not as a disclaimer. Four specific gaps were named: a single human and therefore no second opinion; `INSTALL.md` not mentioning `check_prompt_index.py`; no end-to-end trial on a real product repository; no sweep of every command in the 18 skills.
2. **"make it production ready"** — close what can be closed, and convert what cannot be closed into a recorded, owned, dated risk with a control and a sunset. "Production ready" is not "no risks"; it is "no unnamed risks".
3. **"now you are the owner"** — accept the delegation, which the pack forbids in its own rules. That conflict is written up (ADR-0005) rather than resolved by silence.

## Skills used (`mattpocock/skills`, MIT, read 2026-12-25)

- `engineering/code-review` — the two-axis structure (Standards vs Spec) used as the grid for the deep analysis: does the repository obey its own rules, and does it do what it claims?
- `productivity/writing-for-agents` (already adopted in v1.3.0) — applied to the three new templates: pointer rules, completion criteria, no negation without a redirect.
- `engineering/pr` (already adopted) — this PR body's shape: summary, smallest visual, evidence, merge danger.
- The repo's own `grill-me` / `brainstorming` equivalents were not used: a single-session owner-author has nobody to interview, and pretending otherwise would be theatre.

## Method

| Report gap | What was done | Where the evidence is |
|---|---|---|
| no second opinion | a **challenge review** was written and actually executed: five attacks, including a clean clone, a tampered prompt and a version drift | `docs/reviews/CHALLENGE-2026-12-25-pr7.md` |
| `INSTALL.md` silent about the register | six checks named with what each catches; the register check is step 5 | `governance-pack/INSTALL.md` |
| no end-to-end trial | a **clean-room install**: empty repository, install block run verbatim, five checks green in under a minute — and it found a dead instruction | `governance-pack/INSTALL.md` (trial result) |
| commands never swept | a sweep of all 336 backticked paths in the pack, then a **script that owns the class** with negative controls | `governance-pack/scripts/check_doc_paths.py` |

## Constraints carried in

- Every new rule ships with a test that can fail (v1.4.0 rule).
- No new dependency, no network at test time.
- The delegation may not be used to accept a secret exposure, rewrite evidence, edit a prompt in place, change the licence, or skip the challenge review (ADR-0005 §3).

## Output shape

A PR whose Q4 row names the delegation and its sunset, a release manifest with a content-only digest, and the mandated closing line — with the remaining gaps stated as owned risks rather than as a disclaimer.
