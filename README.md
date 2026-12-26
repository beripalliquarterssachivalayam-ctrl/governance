# Governance pack for agent-written software

**Version 1.7.1** · MIT · vendor-neutral · free-tier-first

A practical, evidence-driven governance system for software built or changed with AI coding agents. It makes each material change traceable: who requested it, which model and prompt were used, what the agent could access, what changed, what was verified, who accepted the risk, and what was released.

The pack contains **18 versioned skills**, a governance kernel, reusable templates, policy and decision records, provenance tooling, blackboard controls, release manifests, and standard-library Python validators. It is designed to be adopted by an existing repository without depending on a specific AI vendor.

Start with the [pack overview](governance-pack/README.md), then read [repository governance](GOVERNANCE.md), [agent instructions](AGENTS.md), and [scope](SCOPE.md).

## Foundation-first principle

Production readiness begins with sound foundations. Before implementation, deliberately record and challenge the decisions that determine whether the project can be built, shipped, secured, afforded, and operated responsibly.

| Foundation | Questions that must have evidence or an explicit accepted unknown |
|---|---|
| Requirements and decision rights | What problem is being solved? What is in/out of scope? Who owns acceptance, risk, release and rollback? |
| Architecture and technology | What are the system boundaries, data model, interfaces, dependencies and failure modes? Why is this stack appropriate? |
| Hosting and capacity | Where will it run? What traffic, concurrency, latency, storage and scaling assumptions apply? |
| Budget and compute | What are the actual recurring costs, free-tier limits, compute constraints, rate limits and cost controls? |
| Resilience and operations | How are backups, recovery, caching, observability, incident handling and degraded operation handled? |
| Security and supply chain | How are permissions, secrets, dependencies, provenance, build integrity and release identity controlled? |
| Verification | Which measurable tests, negative controls, independent reviews and acceptance records prove the claims? |

Do not silently invent infrastructure assumptions. Unknowns remain unknown until measured or accepted by an accountable decision-maker. Maintenance is not a substitute for a sound architecture or a viable operating model.

## Navigate the repository

| Purpose | Start here |
|---|---|
| Understand the governance product | [governance-pack/README.md](governance-pack/README.md) |
| Install the pack in another repository | [governance-pack/INSTALL.md](governance-pack/INSTALL.md) |
| Understand agent boundaries | [AGENTS.md](AGENTS.md) |
| Understand authority, risk classes and merge gates | [GOVERNANCE.md](GOVERNANCE.md) |
| Understand project boundaries | [SCOPE.md](SCOPE.md) |
| Browse skills, templates and validators | [governance-pack/](governance-pack/) |
| Read architectural and policy decisions | [docs/decisions/](docs/decisions/) |
| Inspect agent runs and prompts | [docs/agent-runs/](docs/agent-runs/) · [prompts/](prompts/) |
| Inspect validation and operational evidence | [docs/evidence/INDEX.md](docs/evidence/INDEX.md) |
| Inspect releases and release identity | [docs/releases/](docs/releases/) |
| Review known weaknesses and residual risks | [governance-pack/AUDIT.md](governance-pack/AUDIT.md) |

## Install

Follow [governance-pack/INSTALL.md](governance-pack/INSTALL.md) in the target repository. Review every copied file, adapt owners and decision rights, risk classes, retention and security policies, and verify the installation before routing agent-written changes through it.

Do not copy this repository's owner identity, branch assumptions, credentials, release tags or risk acceptances into another project without an explicit review. The pack is a starting governance system, not a substitute for project-specific engineering decisions.

## Validate this repository

Requirements: **Python 3.10+**. The validators use the Python standard library; no third-party Python package installation is required.

Run from the repository root in a complete clone with the Git history and tags required by the release checks:

```bash
python3 governance-pack/scripts/validate_pack.py --root governance-pack
python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py' -v
python3 governance-pack/scripts/provenance_gate.py --root . --pr <PR_NUMBER> --commit-sha <FULL_HEAD_SHA>
python3 governance-pack/scripts/check_blackboard.py --root .
python3 governance-pack/scripts/check_prompt_index.py --root .
python3 governance-pack/scripts/check_doc_paths.py --root governance-pack
python3 governance-pack/scripts/check_release_manifest.py --root .
```

Replace the provenance placeholders with the actual pull-request number and full head SHA being checked. A shallow clone may not contain the objects or tags needed for release verification; fetch complete history and tags rather than treating a skipped or unavailable check as a pass.

GitHub Actions runs the repository workflow on supported events. A successful run is evidence only for its exact commit and steps. Inspect the run and job steps; skipped steps are not passes. Local checks and hosted CI should both be used where the environment permits.

## Governance and change lifecycle

Material changes should carry a traceable request, risk classification, responsible decision-maker, immutable prompt/run provenance, reviewed diff, exact-head verification, accepted ADRs or exceptions, and release evidence when applicable.

The repository's operating contract defines the authority order, approval model, evidence requirements, risk classes and merge strategy. Read [GOVERNANCE.md](GOVERNANCE.md) before making changes. Historical evidence is retained; superseded records must be explicitly identified rather than silently erased.

## Current repository status

This repository's default branch is `main`. On 2026-12-26, PR #12 (foundation-first skill harness updates: eight skill files plus audit and evidence records) merged into `main` as merge commit `c74a44d20f37bb107da93d2dcdf7cb05dee99b66`. The `validate-pack` workflow succeeded on the exact PR head and again on the post-merge `main` commit: [Actions run 51956644176](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51956644176) · [Actions run 51956992736](https://github.com/beripalliquarterssachivalayam-ctrl/governance/actions/runs/51956992736).

After that merge only two remote branch refs existed — `main` and the merged session branch, with zero commits ahead of `main` — and no stale branch refs from earlier work remained. Standing practice: a session branch is deleted by hand once its pull request has merged. This is a dated snapshot, not a promise that the repository will remain unchanged.

## Known limitations and residual risks

- **GitHub enforcement:** the repository is private on GitHub Free. The connected integration has repository push access, not Admin/Maintain rights. The ruleset API returned HTTP 403. Do not infer that branch protection, rulesets, tag restrictions or required reviews are server-enforced.
- **Branch cleanup:** branch deletion requires an authorized delete-ref operation and sufficient permission. Merged session branches are deleted by hand after merge (for example `git push origin --delete <branch>`) whenever the connected token holds that permission; where it does not, stale remote refs remain until an administrator removes them. Verify with the branch list before assuming a ref is gone.
- **Independent review:** the recorded challenge review is same-model review. It is not an independent second-human or cross-model review.
- **Release lifecycle:** the tag-event and strict post-tag documentation-binding sequence still needs a complete rehearsal in a disposable repository.
- **Adoption:** a successful repository CI run does not prove that a separate team can install and operate the pack under real delivery pressure.
- **Security and quality:** a matching digest proves identity/integrity of the declared tree, not that its contents are correct, safe or secure.
- **Capacity and cost:** project-specific hosting, compute, traffic, budget, rate-limit and recovery assumptions must be measured for each adopter; this documentation does not claim those values have been established for every deployment.
- **Connected capability:** the permissions of an automated GitHub integration may be narrower than the authority explicitly delegated by a repository owner. Delegation does not create GitHub API permissions.

## Engineering principles

This repository applies the four working principles in the requested [Karpathy guidelines](https://github.com/multica-ai/andrej-karpathy-skills/blob/main/CLAUDE.md):

1. **Think before coding:** state assumptions and uncertainties, surface alternatives and trade-offs, and resolve ambiguity before implementation.
2. **Simplicity first:** prefer the minimum solution that satisfies the verified requirement.
3. **Surgical changes:** change only what the task requires and avoid unrelated cleanup.
4. **Goal-driven execution:** define observable acceptance criteria, test them, inspect results and report gaps.

These principles guide execution; they do not override the repository's authority, security, evidence, review or release gates.

## Licence

MIT — see [LICENSE](LICENSE).
