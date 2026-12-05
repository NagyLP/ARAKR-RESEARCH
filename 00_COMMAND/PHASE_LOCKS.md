# ARAKR Phase Locks

**Authority:** Kapitány  
**Baseline:** MASTER-R1  
**Last recorded:** 2026-12-05

| Controlled item | State | Who may change it | Rule |
|---|---|---|---|
| SHA-03 | LOCKED | Kapitány only | No execution or phase opening without explicit authorization |
| ARAKR training | LOCKED | Kapitány only | Research preparation may continue; training may not begin |
| New agent creation | LOCKED / NOT AUTHORIZED | Kapitány only | Role descriptions are plans, not instantiated agents |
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
- Creating or activating additional agents.
- Declaring a final architecture accepted.
- Treating a proposed design as an approved research phase.

## Change record

A lock may be changed only by a dated, explicit Kapitány instruction. Record the exact instruction, affected lock, effective date, and resulting state in `COMMAND_LOG.md`. No inference from task completion, repository commits, or assistant recommendations may unlock a phase.
