# Evidence Index

<!-- Repository-level evidence for this pack. One row per check actually run; no row is written before its result is known. -->

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-25 | pack integrity | `python3 governance-pack/scripts/validate_pack.py --root governance-pack` | PASS (18 skills, 3 truth-table copies compared) | commit `324c043` |
| 2026-12-25 | validators can reject broken input | `python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py'` | 27 tests OK | commit `324c043` |
| 2026-12-25 | worked example resolves | `provenance_gate.py --root governance-pack/examples --pr 1 --commit-sha a37d31f…` | PASS | `governance-pack/examples/` |
| 2026-12-25 | blackboard is valid | `check_blackboard.py --root governance-pack/examples` | PASS | `governance-pack/examples/` |
| 2026-12-25 | the gate can fail | `provenance_gate.py … --expect-fail` | PASS: correctly reported a failure | CI step "the gate can fail" |
| 2026-12-25 | truth-table drift is detected | tamper one row in skill 15, run the validator, restore | drift reported, then PASS | commit `324c043` |
| 2026-12-25 | CI on the branch | GitHub Actions `validate-pack` | success | PR #1, run on `arena/345fb6a7-governance` |
| 2026-12-25 | karpathy-guidelines review lens | four guidelines applied to the pack; 4 findings, all fixed | fixed in `324c043` | `docs/decisions/ADR-0001-commit-join-ancestry.md` |
| 2026-12-25 | second human review | not available (single-human repository) | **waiver recorded** in PR #1 | PR #1 |
| 2026-12-25 | 24-hour cooling-off before merge (class 3, single human) | required by `governance-pack/11-code-review-human-discipline/SKILL.md` | **overridden on the owner's written instruction** ("you have to finalise"), recorded here rather than skipped — rationale: the same commit was reviewed twice by the author with the pack's own gates and a second lens; trigger to revisit: any defect escaping this change | PR #1 |
| 2026-12-25 | merge strategy versus provenance | ADR-0002: squash/rebase discard the cited commits | merge commits adopted for this repository | `docs/decisions/ADR-0002-merge-strategy-versus-provenance.md` |

### 2026-12-25 — pack v1.3.0 (PR #2)

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-25 | pack integrity at 1.3.0 | `validate_pack.py --root governance-pack` | PASS, 18 skills, 3 truth-table copies | commit `23d9b9a` |
| 2026-12-25 | validators can reject broken input | `python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py'` | 31 tests OK (was 29) | commit `23d9b9a` |
| 2026-12-25 | description budget is enforced | 25-word description in a temp fixture | rejected with "over the 20-word pointer budget" | `test_over_long_description_is_reported` |
| 2026-12-25 | version drift is enforced | pack copied to `/tmp`, one skill set to `9.9.9` | rejected with "does not match manifest version" | `test_skill_version_must_match_the_manifest` |
| 2026-12-25 | the gate works on a repository with history | `provenance_gate.py --root . --pr 2 --commit-sha 23d9b9a` | PASS, PR 1's record skipped with a printed reason | this file |
| 2026-12-25 | blackboard is valid | `check_blackboard.py --root .` | PASS | `docs/blackboard/` |
| 2026-12-25 | source licence for the applied skill | `gh api repos/mattpocock/skills` → `MIT` | patterns used, no text copied | `PROVENANCE.md` |
| 2026-12-25 | second human review | not available (single-human repository) | waiver stands, as in PR #1 | PR #2 |
| 2026-12-25 | PR #3 merged under the owner's standing grant | `gh pr merge 3 --merge` | MERGED at `5f9b37b`; class 2, owner grant recorded in the PR body before the merge | `docs/agent-runs/RUN-2026-12-25-s3c7.md` |
| 2026-12-25 | a committed record named the wrong merge commit | `gh pr list --state merged --json number,mergeCommit` | corrected: `e0babe4` (PR #1) → `c1edcbc` (PR #2), with a Corrections entry | this file |



### 2026-12-25 — pack v1.4.0 (PR #3)

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-25 | pack integrity at 1.4.0 | `validate_pack.py --root governance-pack` | PASS, 18 skills, 3 truth-table copies | commit `dc7e0c7` |
| 2026-12-25 | validators can reject broken input | `python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py'` | 32 tests OK (was 31) | commit `dc7e0c7` |
| 2026-12-25 | every rule lands with a failing test first | rule removed → suite run → rule restored | `FAILED (failures=1)` then `OK` | PR #3 body |
| 2026-12-25 | no validator without a test | temp copy with `scripts/untested_rule.py` | rejected: "not imported by the test suite" | `test_untested_validator_module_is_reported` |
| 2026-12-25 | the gate handles a repository with history | `provenance_gate.py --root . --pr 3 --commit-sha dc7e0c7` | PASS; PR 1 and PR 2 records skipped with printed reasons | this file |
| 2026-12-25 | blackboard is valid | `check_blackboard.py --root .` | PASS | `docs/blackboard/` |
| 2026-12-25 | source licence for the applied skills | `gh api repos/obra/superpowers` → `MIT` | patterns used, harness declined, no text copied | `PROVENANCE.md` |
| 2026-12-25 | PR #2 merged under the owner's grant | `gh pr merge 2 --merge` | MERGED, Q4 filled in the PR body before merging | `docs/decisions/ADR-0003-*.md` |


### 2026-12-25 — pack v1.5.0 (PR #5), production-readiness pass

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-25 | pack integrity at v1.5.0 | `validate_pack.py --root governance-pack` | PASS — 18 skills, 3 truth-table copies, **2 licence copies compared** | commit `0979864` |
| 2026-12-25 | negative controls | `python3 -m unittest discover …` | 35 tests OK (was 32) | commit `0979864` |
| 2026-12-25 | prompt register cannot drift | `check_prompt_index.py --root .` | PASS — 4 rows; 2 negative controls prove it can fail | `governance-pack/scripts/` |
| 2026-12-25 | the earlier gap closes | `provenance_gate.py --root . --pr 4 --commit-sha 835a5bf` | PASS — reconstructed record, level 0–1 | `docs/agent-runs/RUN-2026-12-25-c4r1.md` |
| 2026-12-25 | secrets and PII sweep | validator secret scan + `grep -rEn 'ghp_\|github_pat_\|AKIA\|BEGIN .*PRIVATE KEY'` | no matches; 1 absolute sandbox path found and removed | `RUN-2026-12-25-f1n4.md` |
| 2026-12-25 | contradiction sweep | skills vs repository settings, docs vs files | 2 found: `delete_branch_on_merge` off (recorded as a deviation), `PROMPT_INDEX` claimed but missing (created) | `GOVERNANCE.md` §5 |
| 2026-12-25 | release digest reproduces from the tag | `git ls-tree -r v1.5.0:governance-pack \| sha256sum` | `667f2008…` at every commit shipping this tree; the earlier `git archive` digest did not reproduce | `docs/releases/v1.5.0.md` |


### 2026-12-25 — pack v1.6.0 (PR #7), deep analysis + production readiness + delegated ownership

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-25 | documented paths resolve | `check_doc_paths.py --root governance-pack` | PASS — 86 paths; a dangling `templates/does-not-exist.md` fails it (attack 1) | `governance-pack/scripts/check_doc_paths.py` |
| 2026-12-25 | clean-room install in an empty repository | `INSTALL.md` path A, run verbatim | 5 checks green, 9 files, under a minute; **1 dead instruction found and removed** | `governance-pack/INSTALL.md` |
| 2026-12-25 | clean clone, no prior state | clone → five checks | PASS ×5, 35 tests at that commit (37 after this change) | `docs/reviews/CHALLENGE-2026-12-25-pr7.md` |
| 2026-12-25 | challenge review (substitute for a second human) | 5 attacks, worst first | 1 real defect found; 3 attacks prove the checks can fail | `docs/reviews/CHALLENGE-2026-12-25-pr7.md` |
| 2026-12-25 | ownership delegation recorded | `ADR-0005`, `GOVERNANCE.md` §6 | 5 accepted risks, each with a control, an owner and a revisit date | `docs/decisions/ADR-0005-agent-as-owner-single-human.md` |
| 2026-12-25 | release digest reproduces from the tag | `git ls-tree -r v1.6.0:governance-pack \| sha256sum` | `a6eddde5…` | `docs/releases/v1.6.0.md` |
| 2026-12-25 | negative controls | `unittest discover -s governance-pack/scripts` | 37 tests OK | commit `6252571` |

> **Correction (v1.7.0, 2026-12-25):** the digest quoted in the v1.6.0 table above and in the PR #7 drill below (`a6eddde5…`) is the superseded, wrong value. The corrected manifest digest is `d27602a8…` (`docs/releases/v1.6.0.md`, correction section; enforced by `check_release_manifest.py` since v1.6.1). The wrong value is left visible here as the record of what was believed at the time.


### 2026-12-25 — pack v1.6.1 (PR #8), release digests verified

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-25 | v1.6.0's digest did not reproduce from its tag | `check_release_manifest.py --root .` against the shipped tree | `FAIL` before the correction, `PASS` after | `docs/releases/v1.6.0.md` |
| 2026-12-25 | the first version of the check could not fail | tag anchor without `re.MULTILINE` | passed with the tag unexamined — fixed, and a test now pins the tag branch | `docs/reviews/CHALLENGE-2026-12-25-pr8.md` attack 2 |
| 2026-12-25 | all release manifests verify | `check_release_manifest.py --root .` | PASS — v1.5.0 `667f2008…`, v1.6.0 `d27602a8…`, both at source commit and tag | this file |
| 2026-12-25 | negative controls | `unittest discover -s governance-pack/scripts` | 39 tests OK (was 37) | commit `9f92fe1` |


### 2026-12-25 — pack v1.7.0 (PR #10), fail-closed checks + settings truth

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-25 | shallow-clone vacuous PASS closed | `check_release_manifest.py` in a shallow checkout | before: PASS claiming tag reproduction; after: FAIL with `git fetch --unshallow --tags` remedy; `--allow-pending-tags` prints PASS-WITH-PENDING | `docs/decisions/ADR-0007-fail-closed-checks-and-settings-truth.md` |
| 2026-12-25 | install path verbatim | `INSTALL.md` path A steps 1–3 in an empty repository | exit 0 (was exit 1: `.github/workflows/` never created); six no-PR checks green; gate fails closed pre-PR | `governance-pack/INSTALL.md` trial note |
| 2026-12-25 | vacuous-pass attacks | broken-fixture battery per check | missing tag/folders/rows, duplicate prompt row, fractional PR, bare `cp` path — all fail closed now | `docs/reviews/CHALLENGE-2026-12-25-pr10.md` |
| 2026-12-25 | negative controls | `unittest discover -s governance-pack/scripts` | 59 tests OK (was 39; 15 failures + 2 errors against pre-fix scripts) | commit `996ce00` |
| 2026-12-25 | documented paths | `check_doc_paths.py --root governance-pack` | PASS — 118 paths | commit `996ce00` |
| 2026-12-25 | settings truth | `gh api repos/…` (visibility, rulesets, merge methods, settings PATCH) | private (docs said public); rulesets 403; squash/rebase allowed; agent PATCH 403 — snapshot + owner actions recorded | `docs/evidence/ruleset-snapshot.md` |
| 2026-12-25 | unscannable blob removed | content scan, then `git rm agents-proposed.zip` | no secret-shaped strings found; sha256 `1efe4117…` recorded, recoverable from `a37d31f` | `governance-pack/ANALYSIS-agents-proposed-v3.md` |
| 2026-12-25 | release digest (v1.7.0) | `git ls-tree -r 996ce00:governance-pack \| sha256sum` | `6879cf60…`; tag reproduction pending until `v1.7.0` is applied at merge | `docs/releases/v1.7.0.md` |

### 2026-12-26 — release identity hardening v1.7.1 (PR #11)

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-26 | pack integrity | `validate_pack.py --root governance-pack` | PASS | [Actions run 51848189445](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51848189445) |
| 2026-12-26 | negative controls | `unittest discover -s governance-pack/scripts -p 'test_*.py' -v` | PASS — 70 tests | [Actions run 51848189445](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51848189445) |
| 2026-12-26 | provenance, blackboard and prompt/path checks | workflow steps 6–12 | PASS — worked example, self-test, repository provenance, blackboard, prompt index and documented paths | [Actions run 51848189445](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51848189445) |
| 2026-12-26 | release manifest verification | `check_release_manifest.py --root . --allow-pending-tags` (PR event) | PASS — four published releases; full source SHAs, exact tag targets, digests and ancestry all verified | [Actions run 51848189445](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51848189445) |

**Run scope:** PR-triggered validation on head `f4bd87068c2a9232870195287318353d57846a0f`. The workflow checked GitHub's synthetic merge ref. This run occurred before the subsequent run-record/evidence-index append-only commits; the PR workflow reruns on the updated head. Cross-model and second-human review remain pending.

### 2026-12-26 — v1.7.1 tag-lookup operational-failure control (PR #11)

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-26 | tag lookup operational failure cannot become pending | `test_git_tag_lookup_failure_is_not_misreported_as_pending` + `check_release_manifest.py` | PASS — only `git show-ref` missing-ref exit 1 may enter PENDING; other Git failures are hard errors | [Actions run 51848532765](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51848532765) |
| 2026-12-26 | complete final PR validation | `validate-pack` on head `45ad6f7dfea4aa0f57603e8b5a8c3c5fc256e562` | SUCCESS — 71 tests, pack integrity, provenance, blackboard, prompt index, paths and release identity checks all pass | [Actions run 51848532765](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51848532765) |

### 2026-12-26 — PR #11 release identity validation (exact-head evidence)

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-26 | pack integrity | `validate_pack.py --root governance-pack` | PASS | [Actions run 51859230933](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51859230933) |
| 2026-12-26 | release identity and parser negative controls | `python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py' -v` | PASS — 81 tests OK, including Tag suffix, canonical tag refs, tag movement/ancestry, identity-label boundaries and SHA-in-label attacks | [Actions run 51859230933](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51859230933) |
| 2026-12-26 | worked-example provenance and blackboard | workflow steps 6–7 | PASS | [Actions run 51859230933](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51859230933) |
| 2026-12-26 | gate negative self-test | `provenance_gate.py ... --expect-fail` | PASS — invalid example correctly rejected | [Actions run 51859230933](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51859230933) |
| 2026-12-26 | repository provenance | `provenance_gate.py --root . --commit-sha "$GITHUB_SHA"` | FAIL — the PR run record used a conversational-request sentinel that the then-current gate treated as a missing file; a narrowly scoped explicit sentinel and tests have since been added | [Actions run 51859230933](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51859230933) |
| 2026-12-26 | downstream repository checks | blackboard, prompt index, documented paths and release digest step | NOT REACHED — workflow halted after repository provenance failed; no PASS claim | [Actions run 51859230933](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51859230933) |

Run scope: exact PR head `1416989a196cb54ddd421b02da589b0616e79d16`. A fresh Actions run is required after the provenance-gate correction and run-record/delta updates. No merge or release tag action is implied by these test results.
### 2026-12-26 — exact-head validation and cross-branch preservation

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-26 | complete PR #11 workflow | `validate-pack` on exact head `7da389f9b39ab34b8c50de9075ffe7a2d5d956b5` | **PASS** — every step and post-action completed successfully, including 81 tests, repository provenance, blackboard, prompt register, documented paths and release digest reproduction | [Actions run 51859725296](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51859725296) |
| 2026-12-26 | PR #9 historical branch validation | `validate-pack` on exact head `2f46f38077ff7ce6eb9a89ae4c558a60e99d6a9c` | **PASS** — all workflow steps completed, including 42 tests and release-manifest verification; retained as historical evidence only, because PR #9 was closed unmerged against an older base | [Actions run 51845116696](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51845116696) |
| 2026-12-26 | PR #9 work preservation | compare trees for `main`, PR #9 and PR #11 | PR #9 run/delta/ADR/challenge/prompt retained; PR #11's newer implementation and README kept; unscannable `agents-proposed.zip` excluded from current tree; original PR #9 head retained as a second parent | [PR #9](https://github.com/beripalliquarterssachivalayam-ctrl/governance/pull/9) · [PR #11](https://github.com/beripalliquarterssachivalayam-ctrl/governance/pull/11) |
| 2026-12-26 | branch deletion capability | connected GitHub action inventory and repository permissions | no delete-ref action is exposed; connected identity has write but not admin/maintain access. No branch was deleted or ref moved as a substitute | GitHub connector capability snapshot |

Final integration verification remains required after the history-preserving merge commit. Release tags were not moved or created.
## Provenance drills

### 2026-12-25 — change `996ce00` (PR #10, v1.7.0)

- Q1 requester: @beripalliquarterssachivalayam-ctrl, chat 2026-12-25 → resolves
- Q2 action log: `docs/agent-runs/RUN-2026-12-25-p9r5.md` §Action log, 19 rows → resolves
- Q3 model + prompt: `arena-agent-mode`, `prompts/2026-12/agent-skills-v1.7-production-readiness.md` @ `b871db9e…` → resolves
- Q4 approver: the agent, under the dated delegation (`ADR-0005`) — not a second opinion
- Q5 release: `docs/releases/v1.7.0.md`, digest `6879cf60…`, reproducible from source commit; tag pending at record time
- Q6 capability: credential scope = this repository read/write (settings write denied, API 403), captured before the first tool call → resolves
- Time taken: drill resolved from the records above in minutes

### 2026-12-25 — change `9f92fe1` (PR #8, v1.6.1)

- Q1 requester: @beripalliquarterssachivalayam-ctrl, chat 2026-12-25 → resolves
- Q2 action log: `docs/agent-runs/RUN-2026-12-25-r8x4.md` §Action log, 12 rows → resolves
- Q3 model + prompt: `arena-agent-mode`, `prompts/2026-12/deep-analysis-production-ready-v1.6.md` @ `f755a0a6…` → resolves
- Q4 approver: the agent, under the dated delegation (`ADR-0005`) — not a second opinion
- Q5 release: `docs/releases/v1.6.1.md`, digest `18be63b4…`, reproducible from the tag
- Q6 capability: credential scope = this repository read/write, captured before the first tool call → resolves
- Time taken: under two minutes

### 2026-12-25 — change `6252571` (PR #7, v1.6.0)

- Q1 requester: @beripalliquarterssachivalayam-ctrl, chat 2026-12-25 → resolves
- Q2 action log: `docs/agent-runs/RUN-2026-12-25-o7w1.md` §Action log, 12 rows → resolves
- Q3 model + prompt: `arena-agent-mode`, `prompts/2026-12/deep-analysis-production-ready-v1.6.md` @ `f755a0a6…` → resolves
- Q4 approver: the same agent, under a dated delegation (`ADR-0005`, sunset 2027-01-24) — **not a second opinion**, and the record says so
- Q5 release: `docs/releases/v1.6.0.md`, digest `a6eddde5…`, reproducible from the tag → resolves
- Q6 capability: credential scope = this repository read/write, captured before the first tool call → resolves
- Time taken: under two minutes; seven PRs of history resolve without manual filtering

### 2026-12-25 — change `0979864` (PR #5, v1.5.0)

- Q1 requester: @beripalliquarterssachivalayam-ctrl, chat 2026-12-25 → resolves
- Q2 action log: `docs/agent-runs/RUN-2026-12-25-p5r2.md` §Action log, 12 rows → resolves
- Q3 model + prompt: `arena-agent-mode`, `prompts/2026-12/agent-skills-production-readiness.md` @ `74257bc2…` → resolves
- Q4 approver: owner standing grant, recorded in the PR body → resolves at merge
- Q5 release: `docs/releases/v1.5.0.md`, digest `ebfdb9c4…`, reproducible with one command → resolves
- Q6 capability: credential scope = this repository, captured before the first tool call → resolves
- Time taken: under two minutes; five PRs of history now resolve without manual filtering

### 2026-12-25 — change `dc7e0c7` (PR #3, v1.4.0)

- Q1 requester: @beripalliquarterssachivalayam-ctrl, chat 2026-12-25 ("do recommended") → resolves
- Q2 action log: `docs/agent-runs/RUN-2026-12-25-s3c7.md` §Action log, 12 rows → resolves
- Q3 model + prompt: `arena-agent-mode`, `prompts/2026-12/apply-superpowers.md` @ `8d467f5e…` → resolves
- Q4 approver: owner standing grant, 2026-12-25 → resolves at merge
- Q5 release: not applicable, no artifact ships
- Q6 capability: credential scope = this repository read/write, captured before the first tool call → resolves
- Time taken: under two minutes; three PRs of history resolved without manual filtering

### 2026-12-25 — change `23d9b9a` (PR #2, v1.3.0)

- Q1 requester: @beripalliquarterssachivalayam-ctrl, chat 2026-12-25 ("do recommended") → resolves
- Q2 action log: `docs/agent-runs/RUN-2026-12-25-w2b1.md` §Action log, 12 rows → resolves
- Q3 model + prompt: `arena-agent-mode`, `prompts/2026-12/apply-writing-for-agents.md` @ `1542ce84…` → resolves
- Q4 approver: pending — the owner merges, or records an override as in PR #1
- Q5 release: not applicable, no artifact ships
- Q6 capability: credential scope = this repository read/write, captured before the first tool call → resolves
- Time taken: under two minutes from the records alone. The gate now answers this for four PRs' worth of history without manual filtering.

### 2026-12-25 — change `324c043` (this change)

- Q1 requester: @beripalliquarterssachivalayam-ctrl, chat 2026-12-25 (two instructions) → resolves
- Q2 action log: `docs/agent-runs/RUN-2026-12-25-f1n4.md` §Action log, 12 rows → resolves
- Q3 model + prompt: `arena-agent-mode` (version provider-managed), `prompts/2026-12/finalise-v1.2.md` @ `91908674…` → resolves
- Q4 approver: **pending** — the owner merges after the cooling-off, or records an override
- Q5 release: not applicable, this change ships no artifact
- Q6 capability: credential scope = this repository only; captured before the first tool call → resolves
- Time taken: under two minutes from the record alone

### 2026-12-25 — change `a93898a` (the pack itself)

- No run record: the pack was authored in the same session that defined the mechanism, before it existed.
- Classification: pre-mechanism debt. Accepted for this one commit, with an expiry: if a third commit lands without a record, the debt is a defect rather than history.

## Retention

| Artifact | Kept for | Then | Why |
|---|---|---|---|
| Run records (`docs/agent-runs/`) | forever | — | the primary audit record; survives any vendor change |
| Release manifests (`docs/releases/`) | forever | — | not used yet in this repository |
| Prompt files (`prompts/`) | forever | never edited; add a version | a merged record cites a hash that must stay resolvable |
| Blackboard deltas | 90 days | summarised here, then removed | the commit and the run record carry the durable part |
| Task leases | 90 days after release | removed | only the recent window prevents duplicate work |
| Transcripts, screenshots, full third-party documents | never committed | commit the hash and the reference instead | privacy, size, licence |

Owner of this policy: @beripalliquarterssachivalayam-ctrl · Last reviewed: 2026-12-25

### 2026-12-26 — PR #11 release identity correction (current review session)

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-26 | latest PR #11 CI result | inspect run `51854257582` on exact head `67c8bdcb…` | **FAIL** — 79 tests, 13 failures; output contains Tag-cell message absent from checker blob at exact head; reproducibility hold | Actions run `51854257582` |
| 2026-12-26 | release checker/parser revisions | GitHub file/commit APIs | committed to PR branch; runtime validation **pending** | PR #11 |
| 2026-12-26 | tag-event lifecycle | inspect workflow and checker source | intermediate mode committed; integration test **pending** | PR #11 |
| 2026-12-26 | external independent review | reviewer/runtime availability | **PENDING** — no independent review performed | `docs/reviews/EXTERNAL-REVIEW-PROMPT-PR-11.md` |

Corrections: the previous run record and blackboard delta cited a 71-test green result on an older head. That result is superseded for the present patch set and must not be used as evidence of this head. The current code remains unverified until Actions completes on the exact head.

### 2026-12-26 — PR #12 skill harness audit updates (builder delivery session)

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-26 | reproduced pack checks on the audited tree | `validate_pack.py`, unittest, `check_doc_paths.py`, `check_prompt_index.py`, `check_blackboard.py`, `check_release_manifest.py` (strict default) | **PASS** — 18 skills; 83 tests OK; 119 paths; 9 prompt rows before this session's registration; 4 releases verify | PR #12 |
| 2026-12-26 | cross-references after skill 03 renumbering and skill 16 step 9 | grep for step references | **PASS** — no external stale references | `docs/audits/AUDIT-2026-12-26-harness.md` |
| 2026-12-26 | provenance join for PR #12 | `provenance_gate.py --pr 12` (local at record creation) | **PASS** locally; exact-head CI result carried in the PR body | `docs/agent-runs/RUN-2026-12-26-sh1.md` |
| 2026-12-26 | independent challenge review | pack challenge-review template | **PENDING** — PR #12 left as draft; self-review only | `docs/reviews/` (template) |

### 2026-12-26 — PR #13 README status refresh + branch inventory

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| 2026-12-26 | remote branch inventory after PR #12 merge | `git ls-remote --heads origin` + merged/ahead check | **PASS** — only `main` and merged session branch (0 commits ahead); no other stale refs | PR #13 |
| 2026-12-26 | pack checks on README revision | validator, unittest, doc paths, prompt index, blackboard, strict releases | **PASS** locally | `docs/agent-runs/RUN-2026-12-26-sh2.md` |
| 2026-12-26 | provenance join for PR #13 | `provenance_gate.py --pr 13` local | **PASS** locally; exact-head CI in PR body | PR #13 |
| 2026-12-26 | session-branch remote deletion | after PR #13 merge | **PENDING at record creation** — closing step, reported to owner separately | PR #13 |
