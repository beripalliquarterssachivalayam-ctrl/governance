# Governance integrity audit - v1.6.2

Audit the governance repository against its own policies and the supplied release close-out report. Work from live Git history and files, not memory. Treat release tags and main as immutable; use a dedicated branch and pull request. Load Addy Osmani's applicable Agent Skills: using-agent-skills, spec-driven-development, test-driven-development, doubt-driven-development, security-and-hardening, ci-cd-and-automation, code-review-and-quality, documentation-and-adrs, git-workflow-and-versioning, and shipping-and-launch.

Required sequence:
1. Establish exact repository/default-branch/head/tag/CI baseline and repository permissions.
2. Read the governance contract, relevant validators, tests, workflow, release manifests, templates, and evidence records.
3. Identify contradictions, fail-open checks, vacuous tests, stale claims, and limits the platform cannot enforce.
4. Write failing negative controls before changing validator behavior.
5. Make minimal corrections on an isolated branch; never move existing tags or write to main.
6. Keep historical evidence append-only. Add a run record, delta, ADR and adversarial challenge review where required.
7. Verify through CI and inspect logs. Never claim tests passed unless their actual output is available.
8. Open a reviewable PR; do not merge or create a release tag without owner review.

Do not claim that a digest proves the artifact is good; it proves identity and integrity only. Explicitly separate source commit, exact release tag target, and content digest. Fail closed on absent or malformed fields, absent tags, tag-target mismatches, digest mismatches, and source-to-tag ancestry failures. Report unverified work and platform limitations plainly.
