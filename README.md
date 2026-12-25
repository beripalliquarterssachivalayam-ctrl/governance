# Governance pack for agent-written software

**Version 1.6.1** · MIT · vendor-neutral · free-tier-first

A merged change should be explainable from the repository alone — who asked, what the agent did, which model and prompt, who approved, what shipped, and what the agent could reach — by someone who was not there, after the AI vendor's logs are gone.

That sentence is what this repository ships the machinery for: **eighteen skill files**, a kernel, copy-ready artifacts, and seven stdlib-only checks. The checks comprise pack validation, negative-control tests, documented-path validation, prompt-index validation, blackboard validation, release-manifest validation, and the provenance gate. Start at [`governance-pack/README.md`](governance-pack/README.md).

| If you want to… | Read |
|---|---|
| see what the pack is in 60 seconds | [`governance-pack/README.md`](governance-pack/README.md) |
| install it in your repository | [`governance-pack/INSTALL.md`](governance-pack/INSTALL.md) |
| know what an agent may do here | [`AGENTS.md`](AGENTS.md) |
| know who decides and what a merge requires | [`GOVERNANCE.md`](GOVERNANCE.md) |
| see whether the pack works | [`governance-pack/examples/`](governance-pack/examples) and [`docs/evidence/INDEX.md`](docs/evidence/INDEX.md) |
| know why it is built this way | [`docs/decisions/`](docs/decisions) |

## Run the checks

```bash
python3 governance-pack/scripts/validate_pack.py --root governance-pack
python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py' -v
python3 governance-pack/scripts/check_doc_paths.py --root governance-pack
python3 governance-pack/scripts/check_prompt_index.py --root .
python3 governance-pack/scripts/check_blackboard.py --root .
python3 governance-pack/scripts/check_release_manifest.py --root .
python3 governance-pack/scripts/provenance_gate.py --root . --pr <n> --commit-sha <sha>
```

No third-party Python dependencies are needed. The checks require Python 3.10+ and, for provenance/release verification, a Git checkout containing the commits and release tags being checked. CI fetches full history and tags. A missing required release tag fails closed.

## How this repository is governed

By the pack it contains, installed on itself: `GOVERNANCE.md` (rules, gates, risk classes), `AGENTS.md` (agent boundaries), a run record per change in `docs/agent-runs/`, ADRs in `docs/decisions/`, and a release manifest per version in `docs/releases/`.

## Licence

MIT — see [`LICENSE`](LICENSE).
