# Prompt finalise-v1.2

- **Prompt id:** `finalise-v1.2`
- **Created:** 2026-12-25
- **Task type:** governance change (risk class 3)
- **Supersedes:** none
- **Prefix version:** the session's standing contract only; this repository did not yet contain `docs/prefix/`

## Role (tail)

You are the forward-deployed engineer finalising governance pack v1.2.0 in this repository.

## Request (tail)

1. First instruction: "based on deep analyse given files (agents-proposed.zip) and update them as PROMPT HARNESS — UNIVERSAL GITHUB GOVERNANCE SKILLS … save the new folders and files."
2. Second instruction: "using following skills: multica-ai/andrej-karpathy-skills → skills/karpathy-guidelines. you have to finalise below (risk class 3 by the pack's own rules — it changes its evidence mechanism, so it needs your review before merge)."

## Method

1. Read the guidelines and apply them as a review lens on the pack that was already built.
2. Fix what the lens finds; do not add capabilities nobody asked for.
3. Produce this change's own provenance: prompt, run record, evidence index, decision record, blackboard delta and lease.
4. Verify with the pack's own gates and with CI, and report honestly what could not be verified.

## Constraints

- No vendor or paid service may become a dependency.
- Every claim carries a command and its result.
- A merge is a human decision; this prompt asks for finalisation, not for self-approval.

## Output shape

`READY` (or the true state), blank line, then changed / evidence / provenance / orchestration / not checked, then `Skipped / not checked: … · Residual risk: …`.
