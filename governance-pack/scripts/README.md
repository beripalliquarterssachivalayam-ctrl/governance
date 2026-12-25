# Scripts

Stdlib only. No network, no third-party packages, no installation step. Python 3.10+.

| Script | Question it answers | Exit codes |
|---|---|---|
| `validate_pack.py` | is the pack complete, consistent, and vendor-neutral? | 0 pass · 1 fail · 2 usage |
| `provenance_gate.py` | can this change answer Q1–Q6 from durable records? | 0 pass · 1 fail · 2 usage |
| `check_blackboard.py` | do deltas resolve, and is any lease duplicated? | 0 pass · 1 fail · 2 usage |
| `test_validators.py` | can these validators actually reject something? | unittest conventions |

## Use

```bash
# pack integrity (run before you trust the pack)
python3 governance-pack/scripts/validate_pack.py --root governance-pack

# one change's provenance (run in CI and before a merge)
python3 governance-pack/scripts/provenance_gate.py --root . --pr 57 --commit-sha <head-sha>

# blackboard health (run on every push)
python3 governance-pack/scripts/check_blackboard.py --root .

# prove the gate can fail (run after any change to the gate)
python3 governance-pack/scripts/provenance_gate.py --root . --pr 0 --commit-sha deadbeef --expect-fail

# the negative-control suite
python3 -m unittest discover -s governance-pack/scripts -p 'test_*.py' -v
```

## What each check refuses

`validate_pack.py`

- a manifest whose skill list does not match the directories on disk, or that requires an unknown skill;
- a skill missing a required frontmatter field, with a name that does not match its directory, or with an unknown `free_tier`;
- a skill missing one of the eleven required sections, including 8a and 8b;
- a provenance table with a missing question or an empty verdict;
- a free-tier truth table that has drifted between its three copies;
- a vendor or product name inside a skill, template, or memory policy;
- a broken relative link, or a secret-shaped string.

`provenance_gate.py`

- a missing run record for a change (unless the caller asserts docs-only);
- any missing Q-field, or a field still holding a `<placeholder>`;
- a `commit_sha` that is not hexadecimal or does not match the head SHA under test;
- a `pr_number` that does not match the PR under test;
- a prompt file that does not exist, or whose hash differs from `prompt_hash`;
- a missing capability snapshot, an empty or placeholder `credential scope`, or a placeholder `captured_at`;
- a reconstructed record claiming risk class 2 or 3;
- no action log, or no numbered action rows.

`check_blackboard.py`

- a delta missing a required field, or with a placeholder verification command or result;
- a delta whose `evidence_link` does not resolve to a real file;
- a delta containing raw reasoning, or larger than 4,000 characters (that is a dump, not a delta);
- two active leases sharing a `dedupe_key` (duplicate work);
- an active lease past its expiry that was never released.

## Wiring into CI

`templates/ci-quality-gate.yml` calls all three. The provenance job passes event data through `env:` and quotes it — never interpolate `${{ github.event.* }}` into a `run:` block, or issue titles become shell input.

## Extending

The scripts are deliberately small and boring. If you add a check, add a negative-control test in `test_validators.py` in the same change — a check with no test that can fail is a decoration, and this pack's own ratchet rule applies to it.
