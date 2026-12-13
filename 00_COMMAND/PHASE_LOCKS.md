# ARAKR Phase Locks

**Authority:** Kapitány  
**Baseline:** MASTER-R1  
**Last recorded:** 2026-12-07

| Controlled item | State | Who may change it | Rule |
|---|---|---|---|
| SHA-03 | LOCKED | Kapitány only | No execution or phase opening without explicit authorization |
| ARAKR training | LOCKED | Kapitány only | Research preparation may continue; training may not begin |
| New agent profile creation | LOCKED / NOT AUTHORIZED | Kapitány only | No additional custom-agent profiles may be created under this scoped authorization |
| Existing Copilot review assignments | AUTHORIZED — scoped (2026-12-05) | Kapitány authorization; Elsőtiszt may prepare task packets | Existing profiles only: GI mathematician → Issue #5; SHA-02 auditor → Issue #7; Crypto verifier → Issue #4. Separate branches and PRs only; no direct master writes or automatic acceptance |
| Final architecture acceptance | NOT ACCEPTED | Kapitány only | Technical proposals do not constitute acceptance |
| Research phase opening / closure | RESERVED | Kapitány only | Assistant may recommend; may not decide |

## Permitted while locked

- Source reading and citation.
- Mathematical analysis and falsifiable hypothesis development.
- Documentation and archival work.
- Reference implementations and tests that do not constitute SHA-03 or ARAKR training.
- Preparation of independent verification plans.
- Public repository maintenance on a dedicated working branch.

## Prohibited without explicit Kapitány authorization

- Opening SHA-03.
- Starting ARAKR training.
- Creating new agent profiles, or activating any agent outside the three specifically authorized existing profiles.
- Declaring a final architecture accepted.
- Treating a proposed design as an approved research phase.

## Change record

A lock may be changed only by a dated, explicit Kapitány instruction. Record the exact instruction, affected lock, effective date, and resulting state in `COMMAND_LOG.md`. No inference from task completion, repository commits, or assistant recommendations may unlock a phase.


## Scoped Copilot activation authorization — 2026-12-05

**Exact Kapitány instruction:** “Copilot-ot, ügynököt bekapcsolhatsz.”

**Operational interpretation:** authorization is granted to start the three existing specialist profiles already stored in `.github/agents/`, limited to these review issues:

- `gi-dynamics-mathematician` → Issue #5.
- `sha02-source-auditor` → Issue #7.
- `crypto-independent-verifier` → Issue #4.

This authorizes assignment/activation of those existing profiles only. It does not authorize creation of new profiles, additional agents, SHA-03, ARAKR training, phase opening, or final architecture acceptance. Each agent must work independently on its own branch and PR. The Kapitány retains final review and merge authority. No agent may merge its own work or another agent's work.

**Activation dependency:** repository/account Cloud Agent access must be enabled by the Kapitány in GitHub settings, and each issue must be assigned to Copilot with the named custom profile selected. API assignment is not considered successful unless a subsequent read confirms the actual Copilot session/assignment.


## Status reconfirmation — 2026-12-07

Repository status was reread at master commit `7abafab2525dec9873071928687a59370c2f0a86`. No phase lock was changed by the current documentation or CPU-timing analysis work. SHA-03 remains LOCKED; ARAKR training remains LOCKED; no additional agent profile was created; final architecture acceptance remains reserved to the Kapitány. Existing scoped authorization for the three named Copilot review profiles remains unchanged, but no active agent session is claimed.


## Repository synchronization — 2026-12-07

PR #54 was merged into master at `b0a6b6c1feaa80115b51187006e0e866410c1466`. The timing analyzer and associated tests are ordinary research/validation tooling and do not open a controlled project phase. No lock state, agent authorization or final-architecture decision changed. PR #55 is a documentation-only synchronization and remains subject to review.


## Repository state reconfirmation — 2026-12-07 (PR #56)

PR #56's CPU analyzer metadata-integrity changes are research/validation tooling only. The merge did not open SHA-03 or ARAKR training, did not create or activate new agent profiles, and did not accept the final architecture. All existing locks and the scoped reviewer-profile authorization remain unchanged. Documentation-only PR #57 preserves these controls.


## PR #57 merge status — 2026-12-07

PR #57 merged the documentation baseline at `d3afbd712d79558a8db9eeae476dd4952907ee6b`. No phase lock, agent authorization or final-architecture decision changed. SHA-03 and ARAKR training remain LOCKED; no additional agent profiles were created or activated. PR #58 is documentation-only and does not change those controls.


## PR #58 post-merge reconfirmation — 2026-12-07

PR #58 merged as `b404cd59812246f8159900668a76063a59162151` and changed documentation only. It did not open SHA-03, start ARAKR training, create or activate an agent, or accept the final architecture. SHA-03 remains LOCKED; ARAKR training remains LOCKED; final architecture acceptance remains reserved to the Kapitány. The five longer-horizon research directions remain proposals under the existing governance controls.


## SHA-02 C1 verification update — 2026-12-07

PR #61 adds and verifies a test-only native readback of Bitcoin Core v27.0's internal C1 chaining state. This is permitted research/validation work under the current locks. No phase was opened, no agent profile was created, no Copilot session is claimed active, and final architecture acceptance remains reserved to the Kapitány. SHA-03 and ARAKR training remain LOCKED.


## PR #61 merge reconfirmation — 2026-12-07

PR #61 merged at `7a5d7df7f710898b56000cf084efbde30723f9c1`. Its test-only Core C1 instrumentation and audit updates do not open a new research phase. SHA-03 and ARAKR training remain LOCKED; final architecture acceptance remains reserved to the Kapitány. The Copilot review profile was requested in two waves, but no active agent session or independent review is claimed.


## Mandatory negative-results archive rule — 2026-12-13

Kapitány explicitly directed that the existing 10_RESEARCH_NEGATIVES/ archive become mandatory and project-wide. The single canonical rule is 00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md; the single canonical archive remains 10_RESEARCH_NEGATIVES/. No duplicate archive, parallel register or substitute template may be created.

This is a documentation/governance rule, not a phase-opening authorization. It does not change:
- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agent profile creation: LOCKED / NOT AUTHORIZED.
- Final architecture acceptance: reserved to Kapitány.
- Research phase opening/closure: reserved to Kapitány.

The rule requires complete file paths, exact commits, commands, workflow IDs and logs/checksums. It separately classifies SCIENTIFIC_RESULT, TECHNICAL_FAILURE, INCONCLUSIVE and NOT_A_RESULT. A solver UNKNOWN or missing dependency must not be re-labelled as a scientific conclusion.

## Scoped CL-007 development authorization — 2026-12-13

**Exact Kapitány authorization:** the user explicitly approved implementation and documentation of (1) a common solver result contract; (2) a fixed-point tracker; (3) a differential structure analyzer; (4) a two-way bijectivity/fiber search; (5) the r=3 96-bit reduced residual-fiber query; (6) continued r=64 global investigation; (7) complete preimage-fiber and mathematical-invariant tracking; and (8) documentation. The user also explicitly approved the project-wide gate that every new pattern-derived solver restriction must first be justified as a separate mathematical claim before it can narrow a search domain.

**Execution boundary:** permitted CL-007 research, mathematical modelling, implementation, tests, preregistration and archival work on a dedicated branch. No direct master write; PR review and merge remain separate.

**Unchanged locks:** SHA-03 remains LOCKED; ARAKR training remains LOCKED; no new agent profile is created and no agent is activated by this authorization; research-phase opening/closure and final architecture acceptance remain reserved to Kapitány. The scoped work does not imply any of those permissions.
