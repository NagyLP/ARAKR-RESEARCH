# ARAKR Project State

**Snapshot date:** 2026-12-05 (Europe/Budapest)  
**Governance baseline:** MASTER-R1, dated 2026-12-04  
**Project lead:** Kapitány  
**Execution role:** Elsőtiszt

## Repository audit

- Repository: [NagyLP/ARAKR-RESEARCH](https://github.com/NagyLP/ARAKR-RESEARCH)
- Visibility: PUBLIC — deliberately retained by the Kapitány so other authorized research agents can discover and read the shared archive.
- Default branch: `master`
- Working branch created for this bootstrap: `research/bootstrap-r1`
- Connector-reported permissions: admin, maintain, push, pull.
- Existing history at audit: five commits; do not reinitialize or rewrite this history.

## Existing baseline files observed on master

- `README.md`
- `docs/RESEARCH_STATUS.md`
- `docs/EXPERIMENT_TEMPLATE.md`
- `research/GI/ORIGINAL_MODEL.md`
- `research/cryptography/SHA02_GENESIS_BASELINE.md`

The five existing commits were inspected through GitHub commit search and commit diffs. The latest observed master commit at audit was:

`188630213b6b25f3d7d84879f44cd6438b0a8772`

The initial repository bootstrap commit was:

`008befa9ed2c4d213c3631ad6a4a833a5915f537`

## Research status inherited from MASTER-R1

| Workstream | Status |
|---|---|
| SHA-02 Bitcoin Core v27.0 source audit | PARTIALLY DOCUMENTED |
| SHA-02 mathematical model | DOCUMENTED in handover; derivation audit remains open |
| SHA-02 native C++ validation | PLANNED / NOT EXECUTED |
| SHA-02 independent implementation | PLANNED / NOT EXECUTED |
| SHA-02 192-round archive | MISSING |
| Original GI equations | PARTIALLY TRANSCRIBED; E/I/D recurrence must be included; gamma(t) remains incomplete |
| GI stability | NOT PROVEN |
| SHAKE256 / TupleHash prototype | NOT IMPLEMENTED in this archive |
| GI-WIDEPIPE-1024 | HYPOTHESIS / UNSPECIFIED |
| AI parameter serialization | PLANNED |
| Benchmarks | NOT EXECUTED |
| Independent verification | NOT ESTABLISHED |

## Phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agent creation: REQUIRES explicit Kapitány authorization.
- Final architecture acceptance: RESERVED to Kapitány.

See [PHASE_LOCKS.md](PHASE_LOCKS.md).

## Evidence discipline

Repository presence is not proof of execution. A source file is not proof of a successful test. A connector permission is not proof that an external agent has connected. A public repository is not proof that every agent can access it; each external integration must be tested separately.

## Immediate execution sequence

1. Preserve existing master history.
2. Maintain development on a non-main branch.
3. Establish project governance and directory indexes.
4. Correct incomplete transcription of the original GI recurrences without inventing gamma(t) or H9.
5. Define canonical GI serialization before implementing a digest pipeline.
6. Define and execute SHA-02 native validation only after source, inputs, and expected outputs are pinned.
7. Require independent evidence before marking any result VERIFIED.
