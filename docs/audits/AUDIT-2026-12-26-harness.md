# Foundation-first skill harness audit — 2026-12-26

Auditor: single agent session on branch `arena/bb5eac81-governance`, base commit
`d5fa729ba4d950ee30aea02e76c98cf0b1f0f2a8`. Access mode: full local checkout with
shell. Review performed: self-review only (one model, one session) — **not**
independent review. Commands below were run in this session; anything marked
NOT RUN was not run.

## 1. Access and scope

- Repository: `beripalliquarterssachivalayam-ctrl/governance` (local checkout).
- Discovered skills: 18, all under `governance-pack/00-…` to `17-…`, each one
  `SKILL.md` with identical frontmatter shape and 11 required sections
  (validator-enforced). No skills found elsewhere; no `.agents/skills` or
  vendor folders exist.
- Applied this session: 8 skill files updated (local edits on the session
  branch only). Not performed: push, pull request, merge, tag, version bump,
  validator/test edits, repository settings changes. Those remain owner
  decisions (see §7).
- Out of scope honoured: no application code touched (this repository has
  none), no unrelated files changed. `git diff --stat` at verification:
  8 skill files, +24/−12 lines before this audit file was added.

## 2. Inventory and disposition of every discovered skill

Contract checked per skill (harness §8): (1) name, purpose, triggers,
exclusions; (2) inputs, prerequisites, defaults; (3) safety/non-negotiables;
(4) ordered steps with stop behaviour; (5) outputs and handoff; (6) runnable
verification with expected result; (7) failure modes and recovery where
relevant; (8) plain-language owner explanation; (9) traceability without
requiring unavailable tools. Pack-level traceability for borrowed ideas lives
in the pack provenance and analysis documents; per-skill references point at
templates, scripts, and reference files that ship with the pack.

| Skill | Disposition | Evidence (all sections present unless noted) | Change applied |
|---|---|---|---|
| 00-governance-kernel | UPDATE | 1–9 present; length 238 lines justified: it carries the byte-compared free-tier table and the gate vocabulary every other skill inherits. Gap: foundation table silent on who must be able to read outputs. | Added foundation row F8 (readability/accessibility of artefacts; product-UI conformance is the adopter's recorded decision). |
| 01-agent-ready-engineering-culture | KEEP — evidence-backed | 1–9 present in 122 lines; cold-reader test and ratchet log are its verification and recovery story. Accessibility of documents is owned by kernel F8, so its absence here is not a gap. | None. |
| 02-repository-setup-for-agents | KEEP — evidence-backed | 1–9 present; clean-checkout test is a runnable level-2 gate. Template references give traceability. | None. |
| 03-issues-agents-can-solve | UPDATE | Strong on bounding (Q1, binary criteria, file fence). Gap: procedure assumed a formed request existed; idea-stage discovery had no home, despite the manifest trigger mentioning vague tasks. | Added foundation row I0 and discovery step 1 (problem, beneficiary, observable outcome, rejected alternatives; stop if outcome unstated); steps renumbered 1–8 with the internal step reference fixed; step 3 now requires a binary accessibility criterion when a user interface ships. |
| 04-branches-and-integration | UPDATE | 1–9 present; rollback is native (one change, one revert). Gap: auto-delete-head-branches advice contradicted this repository's recorded session-workspace exception without naming the exception path. | Merge-settings rule now states the recorded-exception form: keep, record owner and deletion date in the governing document, delete by hand at session end. |
| 05-pull-requests-as-collaboration | UPDATE | 1–9 present; evidence/provenance/orchestration blocks complete. Gap: visual evidence required a producing command but no text alternative. | Evidence section now requires alt text on screenshots used as evidence. |
| 06-github-actions-quality-gate | KEEP — evidence-backed | 1–9 present; test-first rule for validator rules (step 6), SHA pinning, fail-closed provenance job. Rollback for workflow changes is the ordinary revert owned by skills 04/16. | None. |
| 07-branch-protection-merge-gate | KEEP — evidence-backed | 1–9 present; emergency path with 24h backfill is its recovery rule; private-Free manual record honestly labelled weaker. | None. |
| 08-ai-coding-agents-in-the-loop | UPDATE | 1–9 present; five-step verification gate is the pack's strongest anti-overclaim control. Gap: verification happened only after building; no red-first requirement for behaviour changes in product code (skill 06 required it only for validator rules). | Step four now requires a failing check first for behaviour changes, with both outputs kept. |
| 09-github-agentic-workflows | KEEP — evidence-backed | 1–9 present; stop condition plus owner header is its recovery and safety story; availability must be re-verified before use. | None. |
| 10-reviewing-ai-generated-code | KEEP substance, UPDATE checklist | 1–9 present in substance (foundation row V3 is the safety rule). Gap: plausible-but-wrong table had no accessibility trap, so a UI change could pass review with no accessibility evidence. | Added one trap row: missing accessibility evidence blocks until the issue criterion is re-run by the reviewer. |
| 11-code-review-human-discipline | KEEP — evidence-backed | 1–9 present; four accountability items plus fresh-evidence item; challenge-review substitute honestly labelled as not equivalent. | None. |
| 12-security-secrets-and-guardrails | KEEP — evidence-backed | 1–9 present; rotation-first, credential reach, dependency-at-the-door, injection and memory-poisoning defences. | None. |
| 13-running-the-project-day-to-day | UPDATE | Procedure step six already contained the pack's systematic-debugging loop, but no trigger named a bug, so the loop was undiscoverable when needed. | Added debugging trigger to frontmatter and a pointer sentence in the when-to-use section naming step six as the debugging home. |
| 14-measuring-and-improving-the-workflow | KEEP — evidence-backed | 1–9 present; anti-vanity rule (delete metrics that change no decision) and sample-size honesty. | None. |
| 15-free-tier-and-sandbox-adaptation | KEEP — evidence-backed | 1–9 present; capability matrix and evidence ceilings; duplicated truth table is deliberate and drift-checked. | None. |
| 16-evidence-retention-and-attribution | UPDATE | 1–9 present; retention and digest rules complete. Gap: provider switching was a trigger with no procedure, although handoff continuity depends on it. | Added step nine: move records byte-for-byte, recompute hashes after the move, never edit old records to name the new provider, mark unverifiable hashes honestly. |
| 17-memory-and-orchestration | KEEP — evidence-backed | 1–9 present in 246 lines. Length is justified, not drift: the embedded delta/lease schemas make the skill self-contained for chat-only use (skill 15 path C), where template files are unavailable. Splitting would break that path. | None. |

KEEP concrete examples (added 2026-12-26 at builder request A2.8 — one observable per kept skill, so KEEP rests on more than heading presence):

| Skill | Concrete example observed in the file |
|---|---|
| 01 | Step three requires five cold-reader questions answered from the repository alone, recorded with date and answers. |
| 02 | Step six clean-clone test: install and test commands pasted with exit codes; minimum evidence level 2. |
| 06 | Step four self-test: deliberately break a prompt hash, watch the provenance job fail, restore, watch it pass. |
| 07 | Step four: merge attempt with a broken run record is blocked (public) or the manual record cannot be completed truthfully (private). |
| 09 | Header convention requires owner, allowed outputs, cost cap, stop condition, and a dated verified URL before the workflow ships. |
| 11 | Step four requires five answered bullets including a fresh-evidence re-run the author did not hand over. |
| 12 | Step four rotation entry requires what leaked, where, revoked at, reissued at, and the new scope — in that order. |
| 14 | Step five: a metric with no decision row is deleted that month; every number states its sample size. |
| 15 | Section 5.3 names three installation paths with different evidence ceilings (chat-only caps at level 2). |
| 17 | Foundation row O4 caps retrieval at 5 memories or 1,500 tokens; section 5.2 sets unknown tier to N=1. |

Merge and retire proposals: **none proposed.** Every plausible merge pair was
evaluated and rejected on evidence: skills 10 and 11 split technical review
from human accountability (different gates, different Q4 contribution);
skills 00 and 17 split vocabulary from orchestration economics. Retiring any
skill would break the validator's fixed 18-skill invariant and orphan its
gate, with no redundancy evidenced.

## 3. Foundation decision register (recorded before drafting, harness §7)

| Topic | Current evidence | Options and trade-offs | Decision | Owner approval needed? | Verification gate | Status |
|---|---|---|---|---|---|---|
| Requirements, value, scope, acceptance | Scope document; six gates in the governing document | Application work was explicitly out of scope for this task | Skills only; acceptance = all pack checks pass and a stranger can resolve Q1–Q6 from the repository alone | No (already owner-signed) | Validator + tests + provenance gate on the worked example | VERIFIED |
| Stack, tools, compatibility | Markdown/YAML frontmatter; standard-library Python validators; pointer-budget rules in the kernel references | Vendor-specific skill formats rejected: they would lock the pack to one agent | Keep existing format and fields; descriptions stay within the 20-word budget | No | Validator frontmatter and section checks | VERIFIED |
| Hosting/deployment, free-tier limits | Free-tier truth table verified 2026-12-25, re-verify date recorded; this repository is private on the free plan, so server-side rulesets are unavailable and compensated by a manual record | Public visibility would gain enforcement but publish everything — owner's call, not this task's | Keep private + manual compensating control; record the weakness instead of hiding it | Yes for any visibility change (not proposed here) | Truth-table drift check (3 copies byte-compared) | SOURCE |
| Budget and cost ceilings | Zero-budget owner profile in the manifest; included compute is a hard monthly cap on private repositories | Any paid prerequisite would silently break the zero-budget promise | No paid dependency may be introduced; if a gate becomes paid, downgrade the evidence level and record it (skill 15) | No | Free-tier table rows; skill 15 ceilings | VERIFIED |
| Compute efficiency, context use | Description word budget; retrieval budget in skill 17 (at most 5 memories or 1,500 tokens) | Larger always-loaded descriptions cost context on every turn | Keep budgets as existing rules | No | Validator word-budget check | VERIFIED |
| Caching strategy and invalidation | Immutable prefix layout in skill 17; cache reuse recorded as a measured number or the literal unverified | Claiming reuse numbers without provider metrics would fabricate savings | Byte-stable prefix; changed prefix hash mid-run is a defect; unverified is an acceptable recorded answer | No | Run-record fields; skill 17 checks | SOURCE (provider support varies; treated as UNKNOWN per provider) |
| Resilience, recovery, rollback | One-change-one-revert branches; emergency path with backfill in skill 07; reconstructed records capped at low evidence in skill 16 | Silent degradation of gates during incidents was rejected | Fail closed; incidents get labelled compensating controls, backfilled within 24 hours | No | Provenance gate ancestry check; release-manifest check | VERIFIED |
| Traffic/load assumptions | This repository ships no service | Forcing product traffic numbers onto a document pack would invent evidence | N/A — reason: no runtime in scope. Future adopter builds must record load assumptions before building (skills 00/06/17 gates) | No | N/A gate is the foundation table in skill 03 intake | N/A — reason recorded |
| Open-source choices, licences, exit | MIT licence in two copies, byte-compared; zero third-party Python dependencies; optional memory prior art is never a dependency | Duplicated licence files are deliberate duplication with a drift check | Keep MIT + standard library only; exit cost is a file copy | No | Validator licence and vendor scans | VERIFIED |
| Governance, permissions, deterministic boundary | Six gates with named owners; scripts decide presence/format/joins, humans decide truthfulness and risk | Treating script passes as proof of correctness was rejected (known weakness, recorded in the pack audit) | Deterministic checks where possible; prose rules carry a named human and a drill | No | All checks in §6 below | SOURCE |

## 4. Coverage matrix (156 cells, no blanks)

Owner code = skill number that owns the cell; its verification section is the
gate. `N1` = no user interface ships from this repository (scope excludes any
application); the adopter-side owner is named. `N3` = no runtime exists in
this repository. High-risk intersections are flagged.

| Lifecycle row | Product value | Correctness | Security | Privacy | Accessibility | Performance | Cost | Reliability | Observability | Maintainability | Legal/License | Human learning |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Idea | 03 discovery | 03 discovery | 12 data class | 12 / 16 exclusions | 03 if UI ships, else N1 | N3 recorded at intake | 15 zero-budget screen | N3 | 03 observable outcome | 01 scope fit | 12 licence screen | 01 |
| Discovery | 03 | 03 verbatim/restated | 12 | 12 step 1 | 00 F8 | N3 | 15 | N3 | 03 | 01 | 12 | 01 cold-reader |
| Spec | 03 | 03 binary criteria | 12 threat note | 12 | 03 UI criterion | 06 budget / N3 product | 04 size budget | 03 boundary | 03 verification command | 02 layout | 12 | 01 |
| Design | 00 gate G2 | 00 ADR alternatives | 12 ★ | 12 | 00 F8 | 00 capability plan / N3 | 15 | 00 stop rule | 16 evidence design | 00 append-only ADR | 12 | 01 ratchet |
| Plan | 03 | 03 split rule | 17 lease scope | 16 exclusions | 03 | 17 budget | 17 + 15 | 04 lease | 17 delta schema | 02 | 12 | 13 |
| Build | 08 | 08 red-first + 06 | 12 + 08 prohibitions | 12 secrets out | 08 / N1 product UI checked at 10 | 06 runtime budget | 17 budget cap | 08 boundary stop | 08 action log | 01 + 02 | 12 dependency gate | 01 |
| Verify | 16 | 06 fail-closed | 06 + 12 ★ | 16 | 10 re-run / N1 | 06 measure step | 15 compute cap ★ | 06 self-test | 06 summary + artifact | 06 stable job names | 12 | 13 step 6 |
| Review | 11 | 10 criterion verdicts | 10 + 12 | 10 data-flow check | 10 trap row | 05 size budget | 05 split rule | 11 fresh evidence | 10 review record | 11 versioned checklist | 10 dependency trap | 11 ratchet |
| Integrate | 04 | 07 provenance condition | 07 bypass audit ★ | 16 | N1 (gate at 10) | 04 serialized merge | 06 concurrency cap | 04 + 07 strict checks | 07 snapshot export | 04 naming | 12 pre-merge gate | 13 |
| Release | 16 | 16 digest recompute | 12 blocker list ★ HIGH | 16 privacy exclusions | 00 F8 readable notes / N1 | N3 | 15 + 16 | 16 rollback note + 07 emergency | 16 manifest + index | 16 | 12 + 16 SBOM reference | 14 |
| Operate | 13 | 13 two-minute test | 12 | 16 retention | 00 F8 documents / N1 product | 14 runtime metric / N3 | 14 + 15 ★ HIGH | 13 first-red-gate rule | 13 + 14 | 13 weekly controls | 15 re-verification | 14 |
| Maintain/Deprecate | 01 | 13 | 15 stale-truth check | 16 retention expiry | 00 F8 | 14 | 15 | 16 | 14 | 01 ratchet log | 15 licence copies | 01 |
| Learn | 14 | 14 sample honesty | 12 incident ratchet | 16 | 01 cold-reader | 14 | 14 anti-vanity deletion | 13 step 6 | 14 | 01 | N1 no new legal artefact; gate at 12 | 14 + 01 ★ |

Token legend: `N1` = no user interface ships from this repository (adopter gate named in the cell); `N3` = no runtime exists in this repository; `A+B` = joint ownership by both skills; `A→B` = owned here, enforced downstream by skill B; `★` = high-risk intersection flagged for owner attention. A token cell is therefore distinguishable from ownership: N1/N3 are recorded exclusions with a named adopter-side gate, never silent blanks.

Reading notes: Security × Release is the highest-risk cell — a release must
not ship with a live secret, a critical dependency flaw, or a poisoned memory
entry (skill 12 step nine; gate = release-manifest blocker statement).
Cost × Operate is second: runaway automation spend is capped by skill 09
guards and measured by skill 14. Product-runtime cells marked N3/N1 are not
blank — they are owned exclusions with an adopter-side gate, per the scope
document.

## 5. Change plan and proposals

Applied: the eight UPDATEs in §2. Rationale per item is stated there; each
closes one evidenced gap (discovery, red-first building, debugging
discoverability, provider-swap procedure, branch-exception wording,
screenshot text alternative, review accessibility trap, readability
foundation) with the smallest edit that closes it. No gate, join key,
retention rule, format, name, or skill count changed.

Proposal only (not applied) — CREATE a standalone accessibility skill for
adopters that ship user interfaces. Why not applied: the pack validator and
its test suite hard-code exactly 18 skills, so creation requires changing
the gate itself, which under this repository's own rules needs a class-3
record (ADR) plus a version decision. That is an owner decision, not an
edit to slip in. The full proposed text is in Appendix A so the owner can
approve it as-is. Until then, accessibility is owned by kernel F8 + skill 03
criteria + skill 10 review for this repository's document scope.

Proposal only (not applied) — release mechanics: bump the pack version,
add a changelog entry, and tag. Release identity is ADR-governed in this
repository; version and tag changes are release acts for the owner at
release time, not side effects of a skills edit.

## 6. Verification actually run (this session, 2026-12-26)

| Command / check | Result |
|---|---|
| Pack validator on the pack root | PASS (18 skills, 3 truth-table copies, 2 licence copies) |
| Unit-test suite (negative controls) | Ran 83 tests, OK |
| Documented-paths check | PASS, 119 documented paths resolve |
| Prompt-index check | PASS, 9 rows, every hash matches |
| Blackboard check | PASS, deltas resolve, no duplicate active leases |
| Provenance gate on the worked example | PASS (record joins to its commit) |
| Provenance gate negative control (expect-fail) | PASS (gate correctly reported failure) |
| Release-manifest check, strict | PASS after fetching full history and tags (4 manifests: source commit, exact tag target, tree digest, ancestry). First run in the shallow clone failed only because the objects were absent; that failure was environmental, was diagnosed as shallow-clone absence, and was resolved by fetching history — not by editing any manifest. |
| Stateless walk test | Manual walkthrough only (no second agent available): from a fresh reading of skills 00, 03, 08, 16 alone, a new session can determine when to load each, what to produce, how to verify, and when to stop. Labelled manual, not independent. |
| Independent review | NOT RUN — reason: single session available; challenge-review template exists in the pack for the owner's separate pass. |

Residual risks: script passes prove presence, format, and joins — not
truthfulness of action logs or snapshot timestamps (already recorded as
known weaknesses in the pack audit). The eight updates are prose-level and
covered by the pack validator's structural checks; no new validator rule was
added, so no new negative-control test was required by skill 06 step six —
note this explicitly rather than claiming test-first coverage for prose.

## 7. Decisions needed from the owner

1. Approve the standalone accessibility skill (Appendix A) as a class-3
   change: ADR + validator count 18→19 + test update + version bump + tag.
   Or leave accessibility owned by F8/03/10 for the document pack.
2. At next release: version bump and changelog entry covering these eight
   updates.
3. Optional separate pass: challenge review of this diff (template in the
   pack) before merge, since this audit is self-review.

## Appendix A — Proposed (not applied): accessibility skill for UI-shipping adopters

Full proposed text for a future `18-accessibility` skill directory. Frontmatter
fields mirror the existing pack format. Requires the class-3 change in §7.1
before it can exist on disk.

```markdown
---
name: 18-accessibility
description: "Accessibility: keyboard, focus, contrast, and text alternatives as binary criteria with a re-runnable check."
license: MIT
version: "1.7.1"
triggers:
  - a change ships or alters a user interface
  - a screenshot or image is used as evidence
  - a reviewer cannot operate the change by keyboard
inputs:
  - the issue acceptance criteria from skill 03
  - the interface change under review
outputs:
  - a binary accessibility criterion per interface change
  - reviewer evidence that the criterion was re-run
requires:
  - 03-issues-agents-can-solve
  - 10-reviewing-ai-generated-code
free_tier: full
min_evidence_level: 2
---

# Accessibility

## 1. Purpose

This skill makes one thing true: **a user interface change is operable and
understandable without sighted-mouse-only assumptions, and the claim is a
re-runnable check rather than an adjective.** It exists for adopter projects
that ship interfaces; a document-only repository satisfies it through the
kernel foundation row F8 and the screenshot alt-text rule in skill 05.

## 2. When to use

Use it whenever a change adds or alters any user-visible interface, image,
or media. Use the screenshot part for every pull request that uses an image
as evidence.

**Do not use this skill to** certify legal conformance — no check in a
markdown file can do that. Do not use it to design the interface (skill 03);
this skill only makes its accessibility observable and reviewable.

## 3. Foundation decisions

| # | Question | Safe default | Owner | Evidence |
|---|---|---|---|---|
| A1 | What is the accessibility observable? | one binary criterion in the issue (keyboard path completes, focus visible, text alternative present) | Requester | issue criterion contains the observable |
| A2 | Who re-runs it? | the reviewer, not the author | Owner | review quotes the re-run result (skill 10) |
| A3 | What standard is cited? | the current public guideline the project adopts, named with a date in the issue | Owner | guideline name and access date in the issue |

## 4. Procedure

1. **Write the criterion before building.** Add one binary acceptance
   criterion naming the keyboard path, focus behaviour, contrast intent, or
   text alternative the change must satisfy.
2. **Build to the criterion, then run it yourself.** Operate the changed
   flow by keyboard only; confirm focus is visible at each stop; confirm
   every informative image carries a text alternative.
3. **Give evidence images alt text.** A screenshot in a pull request states
   in alt text what it shows and what result it proves.
4. **Hand the criterion to review.** The reviewer re-runs the same path and
   quotes the result; an unrun criterion blocks like any other (skill 10).

*Plain language:* you are proving a person who cannot use a mouse can still
finish the task, and writing down the proof. Success is a quoted result,
not the word accessible.

## 5. GitHub mechanics

- Keep the criterion in the issue form acceptance-criteria field (skill 03);
  do not invent a second form.
- Automated checkers may supplement, never replace, the keyboard walk:
  a clean scan with an inoperable flow is still a blocking finding.
- Screenshot alt text lives in the image markdown at the point of use.

## 6. Verification

```bash
# reviewer evidence shape: criterion id + action taken + result, quoted in review
grep -n "alt=" <changed-files>   # informative images carry text alternatives
```

Minimum evidence level: **2**. First failed condition: an interface change
whose criterion was never re-run by a non-author. Named human who accepts
residual risk: the **Owner**.

## 7. Free-tier and sandbox fallback

- No automated checker available: the manual keyboard walk is the check;
  record each stop and result in the review.
- No interface in this repository: this skill is dormant; kernel F8 and
  skill 05 alt text are the whole obligation.

## 8. Failure modes and ratchet rules

| Failure mode | Symptom | Permanent check |
|---|---|---|
| Adjective compliance | "accessible" claimed with no path walked | criterion must name the path and result |
| Scan-only assurance | checker green, keyboard flow broken | reviewer keyboard walk required (skill 10) |
| Silent images | evidence screenshots with no alt text | skill 10 trap row blocks |

## 8a. Provenance contributions

| Question | Produced by this skill? | Artifact and location |
|---|---|---|
| Q1 Requester | no (skill 03) | — |
| Q2 Agent action log | no (skill 08) | — |
| Q3 Model and prompt version | no (skill 08) | — |
| Q4 Merge approval | partly | reviewer re-run quoted in the review record |
| Q5 Release provenance | no (skill 16) | — |
| Q6 Capability snapshot | no (skill 08) | — |

## 8b. Memory and orchestration contributions

Reads: the issue criterion. Writes: nothing durable beyond the review
record; a repeated accessibility escape becomes a checklist row (skill 11),
not a memory entry.

## 9. Handoff

Hand to skill 10: criteria a reviewer can re-run. A criterion nobody re-runs
is a hope, and hopes do not merge.
```
