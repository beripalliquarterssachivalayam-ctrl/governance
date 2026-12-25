# Governance release identity audit - v1.7.1

Apply Addy Osmani Agent Skills: using-agent-skills, doubt-driven-development, test-driven-development, code-review-and-quality, security-and-hardening, documentation-and-adrs, ci-cd-and-automation, and git-workflow-and-versioning.

Audit the live repository from its exact current main commit. Do not trust stale branches, prior chat summaries, old CI outcomes, or a previous challenge review as evidence for the current tree.

Treat main and all published tags as immutable. Use a new branch based on current main. Review the release-manifest parser and tests first. Attack abbreviated or malformed source SHAs, duplicate identity rows, missing tags, tag movement to a same-tree descendant, tag movement to unrelated history with an identical subtree, wrong tag-to-filename binding, mismatched source/tag digests, and pending-tag output that looks like completed verification.

A release identity must bind three separate values: full source commit SHA, exact tag target commit SHA, and SHA-256 of the artifact tree. When a tag exists, require exact tag_commit equality, full SHA values, matching source and tagged tree digests, and source ancestry. A missing tag may be PENDING only in pull-request CI before tag creation; the output must not claim that the tag was checked. Once the tag exists, tag_commit is mandatory even in pending mode.

Document the two-stage release lifecycle: prepare the manifest in the release PR; after merge, create the tag at the intended release commit; then append the exact tag target SHA in a docs-only follow-up commit. Do not silently move or retag any published tag.

Write failing negative-control tests first, implement the minimal fix, update the release template and versioned documentation, and preserve historical evidence as append-only. Run the GitHub Actions workflow on the PR head and inspect logs. Do not claim tests passed unless the exact run proves it. Do not merge or publish a tag without owner approval.

This is a single-model review unless an actual separate model or human reviewer is available. Never describe a same-session review as independent. Record unverified items and platform enforcement limits plainly.
