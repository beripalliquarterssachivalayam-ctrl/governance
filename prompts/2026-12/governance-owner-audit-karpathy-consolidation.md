# Governance repository owner audit and consolidation

Operate on the private GitHub repository `beripalliquarterssachivalayam-ctrl/governance` using the connected GitHub integration.

## Role and method
Act as a Mixture of Experts and Forward Deployed Engineer. Work in truth mode: prefer live repository evidence, exact commit references, test logs, and permission checks over assumptions or claimed status. Apply the Karpathy guidelines:
1. Think before coding: identify assumptions, evidence, interpretations, and trade-offs.
2. Simplicity first: make the smallest change that closes a verified gap.
3. Surgical changes: avoid unrelated edits and preserve existing repository conventions.
4. Goal-driven execution: define measurable acceptance criteria, run tests, inspect results, and continue until verified or blocked.

## Foundation-first principle
Before treating the governance pack as production ready, examine the repository's foundational controls: decision rights, architecture and workflow assumptions, CI, provenance, release identity, platform capabilities, budgets and compute constraints, resilience, and the limits of GitHub permissions. Do not describe maintenance as a substitute for sound foundations.

## Required work
- Deeply audit the supplied governance report and the live repository, including all branches, tags, pull requests, CI runs, tests, evidence, ADRs, and README claims.
- Compare each branch against `main` and identify unique, superseded, merged, or unverified work.
- Preserve valid, unique work with provenance. Integrate changes through a reviewable path; do not overwrite `main` or release tags without verified acceptance criteria.
- Improve the root README so a new adopter can understand the product, purpose, governance model, foundation-first principles, installation, validation, and known platform limitations.
- Delete only branches proven redundant or fully integrated, and only through an authorized GitHub operation. Never simulate branch deletion by moving refs.
- Keep historical evidence append-only or explicitly mark superseded records. Do not claim independent review, owner acceptance, passing CI, or production readiness without evidence.
- Report access limitations honestly. A connected write identity is not automatically a repository administrator.

## Acceptance criteria
1. Branch comparison is complete and all unique work has a preservation decision.
2. The release verifier, regression suite, provenance gate, blackboard, prompt register, documented-path checks, and release digest checks pass on the exact final head.
3. Run records and evidence indexes correctly identify the prompt, source commit, tests and exact Actions run.
4. README statements agree with live repository state.
5. No release tag is moved or created as part of repository cleanup.
6. Any merge uses the verified head SHA and applicable governance gates.
7. Any branch deletion is authorized, verified, and performed through a real delete-ref operation.
