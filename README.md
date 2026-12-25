# Governance pack for agent-written software

**Version 1.7.1** · MIT · vendor-neutral · free-tier-first

A practical governance system for software changes written or assisted by AI agents. It makes the work auditable from repository evidence: who requested it, which model and prompt were used, what the agent could access, what changed, what was tested, who accepted the risk, and what was released.

The pack includes **18 versioned skills**, reusable templates, policy and decision records, provenance tooling, blackboard controls, release manifests, and a standard-library Python validation suite. It is designed to be adopted by an existing repository without depending on a particular AI vendor.

Start with [`governance-pack/README.md`](governance-pack/README.md), then read the repository's operating rules in [`GOVERNANCE.md`](GOVERNANCE.md) and [`AGENTS.md`](AGENTS.md).

## Foundation-first operating principle

Production readiness starts with sound foundations, not a promise to maintain a fragile system later. Before implementation, record and challenge the decisions that determine whether the project can be built, shipped, and operated responsibly:

- **Requirements and decision rights:** scope, acceptance criteria, owners, risk classification, approval authority, and rollback authority.
- **Architecture and technology:** system boundaries, data model, interfaces, dependencies, build/release pipeline, and open-source suitability.
- **Hosting and capacity:** deployment target, traffic assumptions, concurrency, compute and storage limits, caching, latency, and scaling path.
- **Budget and resilience:** zero/low-budget constraints, rate limits, service dependencies, backup/recovery, observability, failure modes, and operational fallback.
- **Security and supply chain:** least privilege, secret handling, dependency provenance, reproducible artifacts, tag identity, and release integrity.
- **Verification:** measurable tests, negative controls, independent review where required, and evidence recorded against the exact commit.

An agent must not silently invent missing infrastructure assumptions. Unknowns stay marked unknown until measured or accepted by an accountable decision-maker.

## Navigate

| If you want to… | Read |
|---|---|
| understand the pack and its components | [`governance-pack/README.md`](governance-pack/README.md) |
| install it in another repository | [`governance-pack/INSTALL.md`](governance-pack/INSTALL.md) |
| understand agent boundaries and permitted actions | [`AGENTS.md`](AGENTS.md) |
| understand approvals, risk gates and merge authority | [`GOVERNANCE.md`](GOVERNANCE.md) |
| inspect skills and reusable templates | [`governance-pack/`](governance-pack/) |
| inspect decision history and rationale | [`docs/decisions/`](docs/decisions/) |
| inspect agent run and prompt provenance | [`docs/agent-runs/`](docs/agent-runs/), [`prompts/`](prompts/) |
| inspect validation evidence | [`docs/evidence/INDEX.md`](docs/evidence/INDEX.md) |
| inspect release identity and artifact digests | [`docs/releases/`](docs/releases/) |

## Install

Follow [`governance-pack/INSTALL.md`](governance-pack/INSTALL.md) in the target repository. Review the files it copies, adapt decision-rights and risk policies to the target team, and verify the installation before allowing agent-written changes through the normal merge path.

Do not copy repository-specific owner identities, branch assumptions, credentials, or release tags into another project without review.

## Run validation

From the repository root, using Python 3.10+ and no third-party Python dependencies:

```bash
python3 governance-pack/scripts/validate_pack.py --root governance-pack
python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py' -v
python3 governance-pack/scripts/provenance_gate.py --root . --pr 11 --commit-sha "$(git rev-parse HEAD)"
python3 governance-pack/scripts/check_blackboard.py --root .
python3 governance-pack/scripts/check_prompt_index.py --root .
python3 governance-pack/scripts/check_doc_paths.py --root governance-pack
python3 governance-pack/scripts/check_release_manifest.py --root .
```

For a different pull request, replace `--pr 11` with that PR number. Run the commands in a complete clone with the required Git history and tags. The release-manifest check intentionally fails closed when required commit objects or tags are missing; do not interpret a shallow-clone skip as release verification.

GitHub Actions runs the repository workflow on supported events. A green Actions result is evidence for the exact commit and workflow steps that actually ran; skipped steps are not passes.

## Governance and authority

This repository governs itself using its own policies, run records, prompt register, decision records, blackboard, tests, and release manifests. A change should have:

1. a traceable request and run record;
2. an identified risk class and responsible decision-maker;
3. a reviewed diff and passing checks on the exact head;
4. explicit acceptance of any required ADR or risk exception; and
5. reproducible release identity and artifact digest evidence where a release is created.

The connected GitHub integration used for automated work may have write access without repository administration rights. CI is not equivalent to GitHub branch protection. Settings, rulesets, protected branches, tag restrictions, and branch deletion require the appropriate repository permissions and must be verified independently.

## Current limitations

- Server-enforced branch and tag protections are not established by this README; check the live repository settings and evidence before relying on them.
- A repository-level CI pass does not replace independent review, owner acceptance, production deployment validation, or an adopter trial when governance requires them.
- Release identity checks prove commit/tag/tree consistency, not the quality, security, or correctness of the shipped software.
- Tag-event and post-tag workflows must be exercised end-to-end in a disposable repository before they are relied on for a production release.
- Any unavailable platform capability or unmeasured budget/capacity assumption must remain explicit rather than being represented as complete.

## Karpathy engineering lens

The repository uses the four working principles in [`karpathy-guidelines`](https://github.com/multica-ai/andrej-karpathy-skills/blob/main/skills/karpathy-guidelines/SKILL.md): think before coding, simplicity first, surgical changes, and goal-driven execution. They guide the implementation method; they do not override the repository's approval, security, or evidence gates.

## Licence

MIT — see [`LICENSE`](LICENSE).
