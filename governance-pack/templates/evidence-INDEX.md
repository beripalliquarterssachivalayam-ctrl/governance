# Evidence Index

<!-- Place at docs/evidence/INDEX.md. One row per release and per gate result. Append-only. -->

| Date | What | Command / check | Result | Link |
|---|---|---|---|---|
| <yyyy-mm-dd> | clean-checkout test | `<install && test>` | exit 0 | `<commit sha>` |
| <yyyy-mm-dd> | settings evidence | plan + visibility + which controls are enforced | recorded | `docs/decisions/ADR-0001-repository-visibility.md` |
| <yyyy-mm-dd> | release v<semver> | `sha256sum <artifact>` | `<digest>` | `docs/releases/v<semver>.md` |
| <yyyy-mm-dd> | provenance drill | Q1–Q6 answered for `<merge sha>` in <n> minutes | pass/fail | `<answers below>` |

## Provenance drill log

### <yyyy-mm-dd> — merge `<sha>`

- Q1 requester: @<handle>, issue #<n>
- Q2 action log: `docs/agent-runs/RUN-….md`
- Q3 model + prompt: `<model/version>`, `<prompt path>` @ `<hash>`
- Q4 approver: @<handle>, `<review date>`
- Q5 release: `docs/releases/v<semver>.md`, digest `<sha256>`
- Q6 capability: `credential_scope` = `<summary>`
- Time taken: `<minutes>`
