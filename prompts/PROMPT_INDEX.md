# Prompt register

One row per prompt version. A prompt file is immutable once a run record cites its hash: to change the wording, add `-v2` and a new row. `scripts/check_prompt_index.py` fails CI when a file is missing from this table or a hash is stale, so the register cannot drift from the files.

| hash | path | version | purpose | created | supersedes |
|---|---|---|---|---|---|
| `8d467f5e0b32705f1908ac227faee7857c4f3bb7f07decb9eaeefc9f1e118bb5` | `prompts/2026-12/apply-superpowers.md` | v1 | v1.4.0 — superpowers lens | 2026-12-25 | — |
| `1542ce840b87abd2736f2d69c9b8bf41a05fe4efa325d8e5c915a09a57bfde75` | `prompts/2026-12/apply-writing-for-agents.md` | v1 | v1.3.0 — writing-for-agents lens | 2026-12-25 | — |
| `91908674d7607cd06dd48b3d78c9665237cd9aa4aba5fa83209d33026e264831` | `prompts/2026-12/finalise-v1.2.md` | v1 | governance pack v1.2.0 + finalisation (karpathy lens) | 2026-12-25 | — |
| `74257bc2824447e41629a44866866728cedbe1709e44f9d95f9445a846ea254b` | `prompts/2026-12/agent-skills-production-readiness.md` | v1 | v1.5.0 — production-readiness pass | 2026-12-25 | — |
| `f755a0a6fd0c93df034d14e7911e6b25f05817f912944da8cc16a241078daae4` | `prompts/2026-12/deep-analysis-production-ready-v1.6.md` | v1 | v1.6.0 — deep analysis + production readiness + ownership | 2026-12-25 | — |
| `b871db9ebd11f3e897ac9c1413239f6d14bb495045cd5e6d31b6ccfa8fb60368` | `prompts/2026-12/agent-skills-v1.7-production-readiness.md` | v1 | v1.7.0 — fail-closed checks + production-readiness sweep (agent-skills lens) | 2026-12-25 | — |
| `63c8133d995d24b1253994a6600013b5962bca7b9db1425899fd5ace9b51d513` | `prompts/2026-12/governance-release-identity-audit-v1.7.1.md` | v1 | v1.7.1 exact release identity audit | 2026-12-26 | — |
| `ae4bcf52afaec63b762948d916eb6c7fe1c510b6e6d877538dab05888160833d` | `prompts/2026-12/governance-owner-audit-karpathy-consolidation.md` | v1 | branch audit, foundation-first governance, consolidation and safe cleanup (Karpathy lens) | 2026-12-26 | — |
| `f949b17dfe9c87e0050482d927f552544ad082dcf4c04eb08f958bb18da2b98b` | `prompts/2026-12/governance-integrity-audit-v1.6.2.md` | v1 | v1.6.2 release-integrity audit and PR #9 remediation | 2026-12-26 | — |
| `7c9d8000939d48bcb54315016a8783ca85f1079645e9d86b821745acc98f6a76` | `prompts/2026-12/governance-skill-harness-builder.md` | v1 | Foundation-first skill harness audit (8 skill updates) + builder instructions for branch-to-PR delivery | 2026-12-26 | — |
| `2cafc1d03144b127967772c7b1cd6000ce7206b21f3657873883bed146afdc29` | `prompts/2026-12/readme-status-update-2026-12-26.md` | v1 | README status refresh on main + extra-branch cleanup check | 2026-12-26 | — |
