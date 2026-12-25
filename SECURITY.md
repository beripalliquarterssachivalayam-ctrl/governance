# Security policy

## What this repository is

A documentation and script pack. Its scripts read files and print results; they make no network calls, run no user code, and hold no credentials. The realistic security concerns are therefore about **what the pack tells an adopter to do**, not about remote code execution here.

## Supported versions

| Version | Supported |
|---|---|
| `1.6.x` | yes — current supported line |
| older | no — upgrade to the current supported line |

Security fixes are made on the current supported line. A fix for an older line is not implied unless a release note explicitly names it.

## Reporting a vulnerability

**Do not open a public issue.** This repository is private. Use the repository owner's private contact route or GitHub's private vulnerability-reporting facility if it is enabled for this repository. The GitHub UI setting must be verified by the owner; do not assume the public-repository *Report a vulnerability* control is available here. If neither private route is enabled, contact the owner directly before sharing exploit details.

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
