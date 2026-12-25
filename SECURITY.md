# Security policy

## What this repository is

A documentation and script pack. Its scripts read files and print results; they make no network calls, run no user code, and hold no credentials. The realistic security concerns are therefore about **what the pack tells an adopter to do**, not about remote code execution here.

## Supported versions

| Version | Supported |
|---|---|
| `1.7.x` | yes |
| older | no — the pack is documentation; use the current version |

## Reporting a vulnerability

**Do not open a public issue.** Use GitHub's *Report a vulnerability* button (Security → Advisories → Report a vulnerability) if private reporting is enabled on this repository; otherwise notify the owner (@beripalliquarterssachivalayam-ctrl) directly with a minimal description and no exploit details in the open. Never include a live credential in a report — describe its label and scope instead.

Useful reports name: the file and rule, what an adopter would do because of it, and the harm that follows. A governance pack's vulnerabilities are usually **false assurances** — a rule that claims to enforce something it does not, or a check that passes when it should fail. Those are in scope and are treated as the most serious class.

**Response times, stated honestly:** acknowledgement within 5 working days, an initial assessment within 10, and a fix or a written decision within 30. This is a zero-budget project; promising hours it cannot keep would be the exact failure it documents.

## Secrets

- A leaked credential is **rotated**, not deleted from history and hoped over.
- Secrets belong in GitHub Actions secrets or the environment — never in the repository, a test, a run record, or a prompt file.
- If a secret reaches a run record, treat the record as compromised: rotate first, then supersede it with a new record that cites the old one.

## What this pack does not defend against

- A malicious operator. It records capability scope and approvals; it cannot make a person honest.
- A compromised runner. Actions are SHA-pinned and the token is read-only, which limits blast radius, not intent.
- Prompt injection inside the repositories an adopter's agent reads. Skill 12 states the boundary; the pack does not sanitise third-party content.
