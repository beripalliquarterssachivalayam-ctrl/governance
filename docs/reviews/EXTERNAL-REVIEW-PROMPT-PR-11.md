# External independent review prompt — PR #11

You are a separate reviewer. Do not rely on the author's conclusions, previous chat, same-model challenge review, or CI green status as a substitute for inspecting the patch.

Review the current diff of `beripalliquarterssachivalayam-ctrl/governance` PR #11 against its exact base and head. Read ADR-0008, the release checker, all new negative-control tests, the release-manifest template, the four historical release manifests, CI workflow, and run record.

Independently attack these cases:
1. A source_commit abbreviated to 7–39 hex characters.
2. A duplicate or malformed source/digest/Tag/tag_commit row hidden beside a valid row.
3. A tag moved to a later descendant with unchanged governance-pack tree.
4. A tag moved to unrelated history with identical governance-pack tree.
5. A wrong tag_commit, missing tag_commit after tag exists, or tag-to-filename mismatch.
6. A source-tree digest and tagged-tree digest mismatch.
7. A pending-tag PR run that incorrectly claims the tag was checked.
8. Git invocation failure or timeout.

Review the two-stage process critically: a release manifest is committed before its future tag target SHA is known; after the tag is created, a docs-only follow-up commits the exact tag_commit. Check whether CI and written instructions enforce each phase without creating an ambiguous green state.

Use the five axes: correctness, readability, architecture, security, and performance. Start with blocking/high-severity findings, give file/line references and concrete reproductions, distinguish pre-existing behavior from new regressions, and state explicitly whether each added test would catch the attack. Return one of: APPROVE, REQUEST_CHANGES, or UNVERIFIED. Do not infer a second-human or independent-review result from this prompt itself.
