# ARAKR Agent Roles — Existing Profiles and Scoped Activation

**Governance:** MASTER-R1 plus explicit Kapitány authorization dated 2026-12-05.  
**Current state:** three existing specialist profiles are authorized for assignment; no running session is yet verified.

| ID | Proposed role | GitHub Copilot profile | Responsibility |
|---|---|---|---|
| AGENT 00 | NAVIGATOR | Not automated | Project coordination and task routing |
| AGENT 01 | SHA AUDITOR | `sha02-source-auditor` | Issue #7 — SHA-02 source, serialization, uint256 and Proof-of-Work audit; activation authorized |
| AGENT 02 | C++ REFERENCE EXECUTOR | Not yet profiled | Native C++ builds and reproducible execution |
| AGENT 03 | CPU ARCHITECT | Not yet profiled | CPU microarchitecture analysis |
| AGENT 04 | ISA ANALYST | Not yet profiled | Instruction-set and extension analysis |
| AGENT 05 | BENCHMARK ENGINEER | Not yet profiled | Controlled performance measurement |
| AGENT 06A | GI MATHEMATICIAN | `gi-dynamics-mathematician` | Issue #5 — independent GI recurrence, dimensional and counterexample review; activation authorized |
| AGENT 06B | CRYPTO VERIFIER | `crypto-independent-verifier` | Issue #4 — independent Keccak-f[1600], SHAKE256 and TupleHash256 review; activation authorized |
| AGENT 07 | ARCHIVIST | `research-archive-auditor` | Version control, checksums, and research provenance |

## Prepared custom profiles

Located under `.github/agents/`:

- `sha02-source-auditor.agent.md`
- `crypto-independent-verifier.agent.md`
- `gi-dynamics-mathematician.agent.md`
- `research-archive-auditor.agent.md`

Index: `08_AGENTS/COPILOT_AGENT_PROFILES.md`.

## Activation rule

A role definition or profile file does not create an agent. The three authorized profiles are already merged into `master` and should appear in GitHub Copilot's custom-agent selector after Cloud Agent access is enabled for this repository. The Kapitány must assign Copilot separately on Issues #5, #7 and #4, selecting the matching custom profile. An agent is considered active only after GitHub shows a Copilot session/assignment or an agent-created branch, comment, commit or PR.

The connected GitHub API has not persisted a Copilot assignee in earlier attempts. Therefore no activation is claimed until the Kapitány completes the UI assignment and the resulting session is observable.

**Authorization boundary:** this dated permission covers only the three existing specialist profiles and their named issues. The roles AGENT 02–05 and AGENT 07 remain plans, not active assignments.

## Separation of duties

The author of a result must not be its sole independent verifier. The verifier must use a separate implementation or derivation and must record exact source, version, commands, outputs, and limitations.

All agents remain bound by `00_COMMAND/PHASE_LOCKS.md`. No agent may unlock SHA-03 or ARAKR training, create further agents, or accept a final architecture.
