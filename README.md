# governance

This repository holds the universal, vendor-neutral GitHub governance skill pack for taking a project from zero to shipment-ready — with the parts most packs skip: an auditable provenance chain and orchestration economics for multi-agent work.

| Path | What it is |
|---|---|
| [`governance-pack/`](governance-pack/README.md) | **the pack** — 18 skills, the kernel, copy-ready templates, stdlib validators, and a worked example (v1.2.0) |
| [`governance-pack/ANALYSIS-agents-proposed-v3.md`](governance-pack/ANALYSIS-agents-proposed-v3.md) | the deep analysis of the earlier scaffold: what was kept, what was fixed, what was dropped and why |
| [`governance-pack/AUDIT.md`](governance-pack/AUDIT.md) | the 26-item self-audit, answered with evidence, plus known weaknesses |
| [`governance-pack/PROVENANCE.md`](governance-pack/PROVENANCE.md) | prior art, licences verified, what was inspected and what was not |
| `agents-proposed.zip` | the earlier scaffold, kept unchanged as the baseline record this pack was derived from |

## Verify it in one command

```bash
python3 governance-pack/scripts/validate_pack.py --root governance-pack
```

Expected: `PASS: pack is complete and internally consistent`. The workflow in `.github/workflows/validate-pack.yml` runs the same check, the negative-control suite, and both gates against the worked example on every push.

## Install it in a project

Read [`governance-pack/INSTALL.md`](governance-pack/INSTALL.md). Three paths: full filesystem, repository read-only, and chat-only. The path you choose sets the evidence level you can honestly claim.

## The three rules the pack exists to enforce

1. **Attribution.** Every merged change answers six questions from durable records, joined by the commit SHA: who asked, what the agent did, which model and prompt, who approved, what shipped, what the agent could reach.
2. **Orchestration.** The repository is the source of truth and memory is an index; the immutable prefix is never rewritten; agents exchange compact deltas; verification is deterministic; parallel work requires a lease.
3. **Evidence.** No implementation claim without the command and exit code that prove it.

## Status

- Pack version 1.2.0, licence MIT.
- Free-tier facts verified against the official documentation on 2026-12-25, with the two unverifiable rows labelled as such.
- The pack has not yet been run end to end on a live product repository; its scripts, gates, and example chain pass. See `governance-pack/AUDIT.md` §Known weaknesses.
