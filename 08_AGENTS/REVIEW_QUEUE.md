# ARAKR Independent Review Queue

This page records externally reviewable work packets. An issue is not an active agent session until GitHub confirms the assignment or a reviewer contributes observable work.

## Open parallel review tracks

### SHA-02 — Bitcoin Core v27.0 Genesis SHA-256d / PoW

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/7
- Suggested custom agent: `sha02-source-auditor`
- Profile: `.github/agents/sha02-source-auditor.agent.md`
- Scope: exact pinned source, serialization, C2/C3, byte order, PoW integer conversion, missing full-header integration and 192-round record.

### Cryptography — Keccak-f[1600], SHAKE256, TupleHash256

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/4
- Suggested custom agent: `crypto-independent-verifier`
- Profile: `.github/agents/crypto-independent-verifier.agent.md`
- Scope: independent library/source, NIST samples, Keccak lane and round logic, fixed-output TupleHash and security level.

### GI — original recurrences and conditional stability

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/5
- Suggested custom agent: `gi-dynamics-mathematician`
- Profile: `.github/agents/gi-dynamics-mathematician.agent.md`
- Scope: independent symbolic derivations, dimensional consistency, counterexamples and missing definitions.

### Repository provenance — cross-workstream audit

- Profile: `research-archive-auditor`
- Profile file: `.github/agents/research-archive-auditor.agent.md`
- Scope: compare every status claim with commits, file blobs, CI runs and logs; report stale/conflicting records.

## Activation status

- Specialist agent profiles: PREPARED on `research/sha02-bitcoin-core-v27-r1`; not yet in master.
- Copilot assignment attempt using GitHub API on Issue #7: no assignment persisted; read-back showed `assignees: null`.
- No Copilot session is currently verified as active.
- GitHub documents assigning Copilot through the issue's **Assignees** UI, with a custom-agent profile selectable in the assignment dialog. This UI route is required for activation in this repository.
- The Copilot cloud-agent feature depends on a paid Copilot plan and repository/account policy settings.

## Review acceptance checklist

- Reviewer/agent identity and tool/model.
- Exact target commit.
- Separate implementation or derivation.
- Exact command/procedure and environment.
- Expected and observed outputs.
- Discrepancies with source line references.
- Reviewer limitations and independence statement.
- Review decision: ACCEPT / REQUEST CHANGES / REJECT / INCONCLUSIVE.
- A separate pull request or signed review record.

## Governance

All review tracks must respect `00_COMMAND/PHASE_LOCKS.md`. Agents cannot unlock SHA-03, begin ARAKR training, create further agents, or accept a final architecture.
