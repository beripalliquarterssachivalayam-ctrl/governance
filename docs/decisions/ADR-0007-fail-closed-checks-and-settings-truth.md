# ADR-0007: checks fail closed, and documented settings match verified settings

- **Status:** accepted
- **Date:** 2026-12-25
- **Risk class:** 3 (changes gates and validator rules)
- **Deciders:** @beripalliquarterssachivalayam-ctrl — owner instruction in chat 2026-12-25 ("make it production ready ensuring without any gaps, leaks, contradicts…"), recorded as the Q4 grant in PR #10; agent acting under `ADR-0005`
- **Prompt/run reference:** `docs/agent-runs/RUN-2026-12-25-p9r5.md`

> Numbering note: PR #9 (open in parallel, `fix/v1.6.2-integrity-audit`) carries its own ADR-0006 on release-tag identity. This ADR therefore takes the next free number, 0007, so the two changes can land in either order without colliding.

## Context

The v1.7.0 sweep attacked every checker with a broken fixture instead of re-reading it. Six checks passed states they existed to reject:

1. `check_release_manifest.py` printed a note and then PASS when a tag was absent locally — the PASS line claimed tag reproduction that never happened. (The v1.6.1 run record named this exact weakness as unresolved.)
2. `check_blackboard.py` and `check_doc_paths.py` passed on empty/missing structures: zero deltas, zero paths, PASS.
3. `check_doc_paths.py` only saw backticked paths, missing the install code blocks where both historical dead instructions lived.
4. `provenance_gate.py` accepted a snapshot with no `captured_at` row, an empty Verification table, `pr_number: 7.5` as PR 7, and crashed with a traceback on a missing `--record` file.
5. `check_prompt_index.py` silently overwrote duplicate register rows, hiding a stale hash behind a correct one.
6. The shipped CI template swallowed failures (`|| true`) and passed placeholder steps (`echo "no linter configured yet"`), while skills claimed a validator grepped for exactly that. No validator did.

Separately, the documents contradicted the live repository: `GOVERNANCE.md` said the repository is public; the API says private (and returns 403 for rulesets, which is why none are enforced). The ruleset template required linear history, forbidding the merge commits the provenance join depends on. Five documents gave four different counts of the checks.

## Decision

1. **Absence is a failure, with the remedy named.** Missing blackboard folders, a markdown-free doc-paths root, and a missing release tag are errors. For the release check, the one legitimate absence — a pull request whose manifest precedes its tag — is an explicit `--allow-pending-tags` mode that prints `PASS-WITH-PENDING` and is used only by pull-request CI; pushes to `main` verify strict.
2. **No caller-asserted bypasses in the gate.** `--allow-missing-record-if-docs-only` is removed from `provenance_gate.py`. It was wired into the shipped CI template unconditionally, so the provenance job passed changes with no run record at all. Every change ships a record; class 1 is not an exemption.
3. **Install instructions are code the check reads.** `check_doc_paths.py` sweeps bare `templates/…` paths anywhere in a document, not only in backticks. Historical documents (changelog, v3 analysis) are excluded by name, case-insensitively — the old exclusion never matched `CHANGELOG.md`.
4. **Claims in skills must name a mechanism that exists.** Where skill 06 said "validator greps for it", `validate_pack.py` now actually scans workflow templates for failure-swallowing and installed workflows for unpinned actions. Where a document lists the checks, the validator enforces the list (`scripts/README.md`) and the version (`README.md` files).
5. **Settings truth is a snapshot, re-verified, dated.** `docs/evidence/ruleset-snapshot.md` records the API-verified values (private visibility, rulesets unavailable, squash/rebase enabled) and the owner actions the agent token cannot perform. Documentation that contradicted the snapshot is corrected; the snapshot is what gets re-checked each release.
6. **The ruleset template must not forbid the pack's own merge strategy.** `required_linear_history` is removed; `non_fast_forward` remains.

## Alternatives considered

| Option | Consequence | Verdict |
|---|---|---|
| Keep missing-tag as a note, fix only the PASS wording | a shallow clone still reports success-shaped output for a check it did not run; the v1.6.1 vacuous-check lesson was precisely that success-shaped output is the hazard | rejected |
| Fail closed everywhere with no pending mode | the PR that introduces a release manifest can never go green: its tag cannot exist before merge | rejected |
| Fail closed + `--allow-pending-tags` for pull requests only, distinct PASS wording | pre-merge window is explicit and noisy; post-merge pushes are strict, so an untagged release is a red build | **accepted** |
| Delete the docs-only bypass only from the template, keep the flag | the hazard remains one template edit away for every adopter | rejected |
| Make the repository public to gain rulesets | gains enforcement, publishes all history; the owner's call, not the agent's | recorded as owner action, not decided here |

## Consequences

- Positive: every check in the pack can now demonstrably fail on the state it exists to reject, and a fresh shallow clone fails loudly with instructions instead of reporting verified releases.
- Positive: template CI cannot report green until a human adapts it (pre-pinned actions, fail-closed REPLACE steps).
- Negative: stricter checks will fail adopter repositories that were previously passing vacuously — e.g. a missing blackboard folder is now an install defect with a named fix, not a pass. That is the intended migration, noted in the changelog.
- Negative: `--allow-pending-tags` is a real (if narrow) hole in the pre-merge window: a manifest could merge with a digest that does not reproduce from its eventual tag, and only the post-merge strict run catches it. The mitigation is that the tag itself is then checked on every push; the residual risk is accepted and recorded here rather than hidden.
