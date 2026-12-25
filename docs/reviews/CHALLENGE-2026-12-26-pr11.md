# Adversarial challenge review — release identity v1.7.1

**Review target:** branch `fix/v1.7.1-release-tag-identity`, based on current main `3eeae4b13dca70d9d92418b263a5de2809faa173`.

**Review method:** same-model, separate adversarial pass guided by Addy Osmani's `code-review-and-quality`, `doubt-driven-development`, `security-and-hardening`, `documentation-and-adrs`, and `ci-cd-and-automation` skills. This is not a second-human review or cross-model review. No Gemini, Codex, Claude, or other independent model runtime was available in this execution environment.

## Findings that motivated the patch

| Severity | Finding on the v1.7.0 mainline | Required correction |
|---|---|---|
| High | `source_commit` regex accepted abbreviated SHAs | Require a full 40-character SHA |
| High | No exact tag-target SHA was recorded or checked | Require a full `tag_commit` and compare to the resolved tag commit |
| High | No source-to-tag ancestry check | Require source commit to be an ancestor of tag target |
| Medium | A pending tag generated a generic note saying it was checked against source and tag | Emit an unambiguous `PENDING` note and no tag-checked language |
| Medium | Parser counted valid regex matches but could ignore a malformed duplicate beside a correct row | Count all identity-labelled table rows; reject duplicates/malformed rows |
| Medium | Git subprocess timeout could surface as a traceback | Convert OS/subprocess failures into a non-zero validation result |

## Adversarial cases added

| # | Attack | Negative control |
|---|---|---|
| 1 | Truncate the source SHA to seven characters | `test_release_manifest_requires_full_source_commit_sha` |
| 2 | Move tag to a docs-only descendant while pack subtree stays identical | `test_release_tag_moved_to_same_tree_descendant_is_reported` |
| 3 | Move tag to unrelated orphan history while pack subtree remains identical | `test_release_tag_moved_to_unrelated_history_with_same_tree_is_reported` |
| 4 | Omit a tag and ask for pending mode | `test_pending_tag_note_does_not_claim_tag_was_checked` |
| 5 | Duplicate an exact `tag_commit` row | `test_duplicate_tag_commit_row_is_rejected` |
| 6 | Add a malformed duplicate tag row beside a valid one | `test_malformed_duplicate_tag_commit_row_is_not_hidden_by_valid_row` |
| 7 | Add a malformed duplicate source row beside a valid one | `test_malformed_duplicate_source_row_is_not_hidden_by_valid_row` |
| 8 | Make Git time out during a verification command | `test_git_timeout_is_a_named_failure_not_a_traceback` |
| 9 | Make tag lookup fail operationally while pending mode is enabled | `test_git_tag_lookup_failure_is_not_misreported_as_pending` — only explicit missing-ref exit 1 is pending |

## Five-axis review

**Correctness:** source, tag target, tagged tree, and ancestry are separate assertions. Existing tags are pinned to their current refs. The pending path does not claim tag verification.

**Readability:** the release checker remains one small stdlib script; release steps are documented directly in the release template and ADR-0008.

**Architecture:** release identity remains in the release-manifest checker, not in provenance or general pack validation. The two-stage binding reflects that a merge commit cannot be named before it exists.

**Security:** moved tags and same-tree unrelated histories are detected. Git command errors fail closed. Server-side tag immutability and protected-branch enforcement remain unavailable on the current private Free plan.

**Performance:** bounded Git subprocess timeout is 20 seconds per invocation; the checker performs a small fixed number of Git operations per release manifest. No network or third-party Python dependency was added.

## Deliberate limits

- This review was not run by a second model or human. It must not be represented as cross-model approval.
- GitHub Actions is the only available executable environment for the repository checkout; the GitHub connector does not expose a local working tree or shell in that repository.
- The pre-tag PR window remains pending by design. The strict post-tag push run is required after tag creation and the manifest's docs-only binding commit.
- A digest can verify identity while the content itself is defective; content quality still requires tests and review.
- GitHub Free/private rulesets are unavailable (HTTP 403); CI cannot stop direct writes by a repository owner with write access.

## Verdict

**PASS FOR THE REVIEWED SCOPE, WITH LIMITATIONS.** Exact-head Actions run [51859725296](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51859725296) completed successfully on `7da389f9b39ab34b8c50de9075ffe7a2d5d956b5`; every workflow step passed, including 81 tests, repository provenance, blackboard, prompt register, documented paths and release-digest verification. This remains a same-model challenge, not independent review. The actual tag-event and strict post-tag lifecycle has not been exercised end-to-end in a disposable repository, so this is not a release-creation approval or a claim of server-enforced tag immutability.
