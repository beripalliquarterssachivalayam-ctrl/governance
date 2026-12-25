# Challenge review — PR #7 (v1.6.0 production-readiness pass)

**What this is.** A second pass over this change, briefed to break it rather than confirm it, because this repository has one human and that human delegated ownership (ADR-0005). It is not a second opinion: the same author can be wrong twice, and one context cannot see its own blind spot.

## The change under attack

- PR: `#7` · risk class: `3`
- Claim under test: *the pack now ships everything it demands of an adopter, and every path it tells a reader to use resolves.*

## Attacks run, worst first

| # | Attack | Result | What it proves |
|---|---|---|---|
| 1 | Insert `templates/does-not-exist.md` into skill 00 and run the new path check | `FAIL: 00-governance-kernel/SKILL.md: `templates/does-not-exist.md` does not exist` · exit 1 | the dangling-reference class is now detected, not hand-checked |
| 2 | Append a byte to a cited prompt in a clean clone, run the register check | `FAIL: registered hash 8d467f5e0b32… != actual bab7f6a0fdd0…` · exit 1 | a prompt cannot be edited in place without a red check |
| 3 | Set one skill's `version` to `0.0.1` in a clean clone | `FAIL: frontmatter version '0.0.1' does not match manifest version '1.5.0'` | version drift is caught, and the message names both values |
| 4 | Clone from scratch and run all five checks with no prior state | `PASS` ×5, 35 tests OK | the checks need nothing but a clone: no network, no cache, no setup |
| 5 | Read INSTALL as a hostile adopter and follow it verbatim in an empty repository | 22 placeholder hits (expected, the check catches them) **and one dead instruction** — `cp -r governance-pack/.github ./` copied nothing, because the pack ships workflows as templates | found a real defect: the line was removed and the trial result recorded in INSTALL |

## What survived

- The install path: nine files plus the pack, five checks green in under a minute, from a clean repository.
- The digest rule: `git ls-tree -r <tag>:governance-pack | sha256sum` reproduces at every commit shipping the tree.
- The licence and the register: both enforced by scripts with negative controls, not by intention.

## What broke

The dead `cp -r governance-pack/.github` instruction. Fixed in this change, and the fix is the trial itself being written into INSTALL so the next reader sees why the line is gone.

## Blind spots of this review

- **The scanner's scope is narrower than the claim.** `check_doc_paths.py` checks `templates/`, `references/`, `scripts/` and `memory/` — not `docs/`, `prompts/` or `.github/`, because those are adopter-side and may legitimately not exist in the pack. The claim in this review is scoped to match; a reader who reads it as "every path anywhere" is reading it wrong, and the docstring says so.
- **I cannot see my own assumptions.** The five defects in this pack's history were found by *using* the machinery, not by re-reading it. This review attacks the checks; it cannot attack what I did not think to check.
- **No second human, no hosted product trial.** The clean-room install is real; it is not a team adopting the pack under deadline.

## Verdict

`holds with the noted fix` — accepted by the agent as owner under ADR-0005, dated 2026-12-25, sunset 2027-01-24, recorded in the PR body's Q4 row.
