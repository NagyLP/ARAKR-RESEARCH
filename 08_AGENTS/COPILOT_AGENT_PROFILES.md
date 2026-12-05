# ARAKR GitHub Copilot Custom Agent Profiles

**Status:** THREE EXISTING PROFILES AUTHORIZED FOR SCOPED ACTIVATION; sessions not yet confirmed.  
**Repository:** `NagyLP/ARAKR-RESEARCH`  
**Profiles are discovered after they are merged into the default branch.**

## Available specialist profiles

| Profile | File | Intended issue |
|---|---|---|
| SHA-02 Source Auditor | `.github/agents/sha02-source-auditor.agent.md` | [Issue #7](https://github.com/NagyLP/ARAKR-RESEARCH/issues/7) |
| Cryptography Independent Verifier | `.github/agents/crypto-independent-verifier.agent.md` | [Issue #4](https://github.com/NagyLP/ARAKR-RESEARCH/issues/4) |
| GI Dynamics Mathematician | `.github/agents/gi-dynamics-mathematician.agent.md` | [Issue #5](https://github.com/NagyLP/ARAKR-RESEARCH/issues/5) |
| Research Archive Auditor | `.github/agents/research-archive-auditor.agent.md` | Cross-project provenance review |

## Starting parallel GitHub Copilot tasks

The Kapitány has authorized these three existing profiles only:

| GitHub issue | Copilot custom profile | Assignment purpose |
|---|---|---|
| #5 | `gi-dynamics-mathematician` | GI mathematical falsification and dimensional audit |
| #7 | `sha02-source-auditor` | Bitcoin Core v27.0 SHA-256d / full header / PoW source audit |
| #4 | `crypto-independent-verifier` | Keccak-f[1600], SHAKE256 and TupleHash256 independent reproduction |

For each issue, use the GitHub UI:
1. Open the issue and the **Assignees** selector.
2. Choose **Copilot**.
3. In the custom-agent selector choose the matching profile in the table above.
4. Start the task; the agent should create its own branch and PR.
5. Review each output independently. No agent is authorized to merge its own PR or another reviewer's PR.

Cloud Agent access must first be enabled for `NagyLP/ARAKR-RESEARCH` in the user's GitHub Copilot settings. Each issue assignment is a separate action.

The three research tracks are deliberately separated:
- SHA-02: exact Bitcoin Core source path and consensus byte order.
- Crypto: independent SHAKE256 / TupleHash implementation and NIST vector reproduction.
- GI: independent symbolic derivation and falsification of conditional stability claims.

## Availability and activation caveats

- GitHub documents Copilot cloud agents as available on paid Copilot plans; repository, account, organization, and policy settings can still disable access.
- Earlier API assignment attempts did not persist the `copilot` assignee; a subsequent read showed `assignees: null`. The current GitHub connector does not expose a custom-agent session launch action.
- Therefore no Copilot agent is reported as assigned or running until GitHub UI assignment is completed and read-back confirms it.
- On personal Copilot plans, check the GitHub setting **Allow GitHub to use my data for AI model training** before sharing any non-public task content; repository visibility does not replace account data controls.
- GitHub account-level Cloud Agent access and repository access must be enabled separately from the presence of custom profile files.
- These files are custom-agent definitions, not proof of agent execution.
- A session is considered active only after GitHub shows a Copilot assignment/session, agent-created branch, comments, commits, or pull request.

## Governance

All specialist profiles must:
- respect `00_COMMAND/PHASE_LOCKS.md`;
- keep SHA-03 and ARAKR training locked;
- avoid direct writes to `master`;
- preserve original GI and SHA-02 reference data;
- archive exact commands, outputs and limitations;
- label independent verification only when a distinct implementation or reviewer actually reproduces the result.
