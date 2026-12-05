# ARAKR GitHub Copilot Custom Agent Profiles

**Status:** PROFILE DEFINITIONS PREPARED; not yet confirmed active.  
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

GitHub's documented cloud-agent flow is issue assignment:

1. Open one of the linked issues on GitHub.
2. In the issue sidebar, open **Assignees** and choose **Copilot**.
3. In the assignment dialog, open the agent dropdown and select the corresponding specialist profile.
4. Keep each agent on its own issue and let it produce its own branch and pull request.
5. Review each pull request independently; do not merge one agent's changes merely because another agent passed.

The three research tracks are deliberately separated:
- SHA-02: exact Bitcoin Core source path and consensus byte order.
- Crypto: independent SHAKE256 / TupleHash implementation and NIST vector reproduction.
- GI: independent symbolic derivation and falsification of conditional stability claims.

## Availability and activation caveats

- GitHub documents Copilot cloud agents as available on paid Copilot plans; repository, account, organization, and policy settings can still disable access.
- The connected GitHub API integration did not persist the attempted `copilot` assignee on Issue #7; a subsequent read showed `assignees: null`.
- Therefore no Copilot agent is reported as assigned or running from this workspace.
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
