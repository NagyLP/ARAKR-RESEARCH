# ARAKR Agent Roles — Planned Only

**Status:** ROLE DESIGN ONLY. No additional agents are declared created or active.

| ID | Proposed role | Responsibility |
|---|---|---|
| AGENT 00 | NAVIGATOR | Project coordination and task routing |
| AGENT 01 | SHA AUDITOR | Mathematical and algorithmic review |
| AGENT 02 | C++ REFERENCE EXECUTOR | Native C++ builds and reproducible execution |
| AGENT 03 | CPU ARCHITECT | CPU microarchitecture analysis |
| AGENT 04 | ISA ANALYST | Instruction-set and extension analysis |
| AGENT 05 | BENCHMARK ENGINEER | Controlled performance measurement |
| AGENT 06 | INDEPENDENT VERIFIER | Separate reproduction and challenge |
| AGENT 07 | ARCHIVIST | Version control, checksums, and research logs |

## Activation rule

Creating, connecting, or activating additional agents requires explicit Kapitány authorization. A role description, public repository, MCP server, or available connector does not create an agent.

## Separation of duties

The author of a result must not be its sole independent verifier. The verifier must have enough source, inputs, parameters, and environment detail to reproduce the claim.


## GitHub Copilot specialist profile mapping

The following custom agent profiles are prepared under `.github/agents/`:

- `sha02-source-auditor` — SHA-02 source and consensus audit.
- `crypto-independent-verifier` — separate cryptographic implementation and NIST vector checks.
- `gi-dynamics-mathematician` — original GI derivations, dimensional audit, and stability review.
- `research-archive-auditor` — provenance, workflow, and evidence classification audit.

**State:** PROFILE DEFINED; NOT ACTIVE. Profiles become selectable in GitHub Copilot after they are merged into the repository's default branch. Each task must be explicitly assigned to Copilot and the corresponding profile. No actual agent session is claimed until GitHub records the assignment/session and resulting branch or PR.
