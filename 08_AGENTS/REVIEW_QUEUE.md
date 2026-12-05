# ARAKR Independent Review Queue

This page records externally reviewable work packets. Creating an issue does not create, connect, or activate an AI agent.

## Active review requests

### CRYPTO — Keccak-f[1600] / SHAKE256 / TupleHash256

- GitHub issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/4
- Target branch: `research/crypto-shake256-tuplehash-r1` (merged to master via PR #3)
- State: OPEN / UNASSIGNED
- Expected reviewer: an independent cryptography implementer or AI research agent.
- Requested output: independent implementation/library results, NIST vector reproduction, Keccak round/indexing audit, and explicit defect list.

### GI — original recurrences / dimensional consistency / conditional stability

- GitHub issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/5
- Target branch: `research/gi-stability-audit-r1` (merged to master via PR #2)
- State: OPEN / UNASSIGNED
- Expected reviewer: an independent applied mathematician or AI research agent.
- Requested output: independent derivations, assumptions, counterexamples, and missing-definition list.

## Agent execution status

- AGENT 00–07 role descriptions remain design documents.
- No external agent identity or active run has been verified in this workspace.
- The available GitHub integration supports repository operations, issues, pull requests, and CI inspection; this session does not expose a sub-agent spawn/delegate operation.
- Therefore, the two issues provide parallel, auditable collaboration threads. Do not report either review as started until a reviewer or external agent actually comments, commits, or is assigned.

## Review acceptance checklist

- Reviewer identity and organization/tool.
- Exact target commit.
- Separate implementation or derivation.
- Exact command/procedure and environment.
- Expected and observed outputs.
- Discrepancies with line/file references.
- Reviewer limitations and conflicts of interest.
- Review decision: ACCEPT / REQUEST CHANGES / REJECT / INCONCLUSIVE.
