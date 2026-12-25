# Challenge review — PR #8 (v1.6.1, release-digest verification)

**What this is.** A second pass briefed to break the change, required by `ADR-0005` for class-3 work. It is not a second opinion.

## The change under attack

- PR: `#8` · risk class: `3` (it touches `docs/releases/`, the CI workflow, and the evidence mechanism)
- Claim under test: *every release manifest's digest reproduces from its tag, and CI will notice when it does not.*

## Attacks run, worst first

| # | Attack | Result | What it proves |
|---|---|---|---|
| 1 | Run the new check against the repository **as it shipped in v1.6.0** | `FAIL: v1.6.0.md: the digest does not reproduce from tag v1.6.0 (d27602a895c2…)` · exit 1 | the check catches the real defect that motivated it |
| 2 | Drop `re.MULTILINE` from the tag regex — the version I wrote first — and re-run | `PASS`, with the tag silently unexamined | **the first version of this check could not fail.** Fixed, and a test now pins the tag branch |
| 3 | Move the tag to a commit whose pack tree differs, with the manifest unchanged | `FAIL: does not reproduce from tag` | the negative control is real, not decorative |
| 4 | Point `source_commit` at a commit where `governance-pack` does not exist | `FAIL: does not resolve to a governance-pack tree` | a fabricated source commit cannot pass by omitting the path |
| 5 | Reproduce v1.5.0's digest from its tag, one release and one correction later | `PASS` — `667f2008…` | the earlier release still verifies; corrections did not break it |

## What survived

The rule from ADR-0004, now enforced: a digest is worth what a reader can reproduce from the tag.

## What broke

Two things, both mine: v1.6.0's digest (the defect) and the **first version of the check**, which matched nothing on any line but the first because the anchor lacked `MULTILINE`. Attack 2 is the important one — it found a check that would have passed a manifest it was written to reject.

## Blind spots

- The check compares the manifest to a tree. It cannot say whether the tree is good, only that the digest is honest.
- The tag is looked up locally; in CI on a `push` event the tag may not be present, in which case the tag branch is skipped with a note rather than failed. That is a deliberate trade — a shallow checkout must not turn into a red herring — and it is exactly how attack 2's vacuous check stayed invisible for one commit.
- Same author. `ADR-0005` §Consequences.

## Verdict

`holds with the noted fix` — accepted by the agent as owner under `ADR-0005`, dated 2026-12-25, sunset 2027-01-24.
