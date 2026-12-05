# ARAKR Agent Roles — Planned and Profiled, Not Yet Active

**Governance:** MASTER-R1. Activation of new agents remains reserved to the Kapitány.  
**Current state:** specialist profile files prepared; no new agent session is verified as active.

| ID | Proposed role | GitHub Copilot profile | Responsibility |
|---|---|---|---|
| AGENT 00 | NAVIGATOR | Not automated | Project coordination and task routing |
| AGENT 01 | SHA AUDITOR | `sha02-source-auditor` | SHA-02 source and consensus-path audit |
| AGENT 02 | C++ REFERENCE EXECUTOR | Not yet profiled | Native C++ builds and reproducible execution |
| AGENT 03 | CPU ARCHITECT | Not yet profiled | CPU microarchitecture analysis |
| AGENT 04 | ISA ANALYST | Not yet profiled | Instruction-set and extension analysis |
| AGENT 05 | BENCHMARK ENGINEER | Not yet profiled | Controlled performance measurement |
| AGENT 06 | INDEPENDENT VERIFIER | `crypto-independent-verifier` / `gi-dynamics-mathematician` | Independent cryptographic and mathematical reproduction |
| AGENT 07 | ARCHIVIST | `research-archive-auditor` | Version control, checksums, and research provenance |

## Prepared custom profiles

Located under `.github/agents/`:

- `sha02-source-auditor.agent.md`
- `crypto-independent-verifier.agent.md`
- `gi-dynamics-mathematician.agent.md`
- `research-archive-auditor.agent.md`

Index: `08_AGENTS/COPILOT_AGENT_PROFILES.md`.

## Activation rule

A role definition or profile file does not create an agent. The profiles have been merged into the repository's default branch via PR #9 and should now appear in GitHub Copilot's custom-agent selector. The Kapitány must then assign Copilot to a GitHub issue and select the intended profile. An agent is considered active only after a real session, assignment, branch, comment, commit, or pull request can be observed.

The GitHub API assignment attempt on Issue #7 did not persist; a subsequent read showed no assignees. Therefore no Copilot agent is currently claimed active.

## Separation of duties

The author of a result must not be its sole independent verifier. The verifier must use a separate implementation or derivation and must record exact source, version, commands, outputs, and limitations.

All agents remain bound by `00_COMMAND/PHASE_LOCKS.md`. No agent may unlock SHA-03 or ARAKR training, create further agents, or accept a final architecture.
