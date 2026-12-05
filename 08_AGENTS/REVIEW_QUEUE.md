# ARAKR Independent Review Queue

This page records externally reviewable work packets. An issue is not an active agent session until GitHub confirms the assignment or a reviewer contributes observable work.

## Open parallel review tracks

### SHA-02 — Bitcoin Core v27.0 Genesis SHA-256d / PoW

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/7
- Suggested custom agent: `sha02-source-auditor`
- Profile file: `.github/agents/sha02-source-auditor.agent.md`
- Scope: exact pinned source, serialization, C2/C3, byte order, PoW integer conversion, missing full-header integration and 192-round record.

### Cryptography — Keccak-f[1600], SHAKE256, TupleHash256

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/4
- Suggested custom agent: `crypto-independent-verifier`
- Profile file: `.github/agents/crypto-independent-verifier.agent.md`
- Scope: separate vetted implementation/library, NIST samples, Keccak lane and round logic, fixed-output TupleHash and security level.

### GI — original recurrences and conditional stability

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/5
- Suggested custom agent: `gi-dynamics-mathematician`
- Profile file: `.github/agents/gi-dynamics-mathematician.agent.md`
- Scope: independent symbolic derivations, dimensional consistency, counterexamples and missing definitions.

### Repository provenance — cross-workstream audit

- Suggested custom agent: `research-archive-auditor`
- Profile file: `.github/agents/research-archive-auditor.agent.md`
- Scope: compare every status claim with commits, file blobs, CI runs and logs.

## Activation status

- Specialist agent profiles: MERGED into `master` via PR #9; available for selection, but not assigned.
- Copilot assignment attempt using GitHub API on Issue #7: no assignment persisted; read-back showed `assignees: null`.
- No Copilot session is currently verified as active.
- GitHub documents Copilot assignment via the issue's **Assignees** UI; select Copilot and then the intended custom profile.
- Copilot cloud-agent availability depends on the user's Copilot plan and repository/account policy settings.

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


### SHA-02 — 192-round Genesis trace archive

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/13
- Suggested custom agent: `research-archive-auditor` for artifact provenance/round-count/checksum review; `sha02-source-auditor` for algorithmic source review.
- Profile files: `.github/agents/research-archive-auditor.agent.md`, `.github/agents/sha02-source-auditor.agent.md`.
- Scope: review the new 192-row trace, its round-state transitions, W/K/T1/T2 values, SHA padding, C1/C2/C3 checkpoints and the JSONL checksum. Confirm that it is correctly described as a new trace, not historic session recovery or Core-internal instrumentation.
- Current evidence: Actions run #47561716037 passed 30 tests. This is the author's execution evidence, not independent review.

## 2026-12-05 — Activation status update

- Copilot assignment API attempts returned 403 and did not add assignees.
- Browser connector is currently unavailable.
- The four custom profiles remain definitions only; no external agent has been confirmed active.
- Parallel work continues through isolated issues and branches. Do not mark any work packet independently reviewed until a separate reviewer/session supplies evidence.
