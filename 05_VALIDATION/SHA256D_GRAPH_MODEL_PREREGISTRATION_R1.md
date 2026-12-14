# SHA-256d Hierarchical Graph Model — Preregistration R1

**Experiment ID:** ARAKR-SHA256D-GRAPH-MODEL-20261214
**Experiment class:** CONFIRMATORY
**Research cycle stage:** Modell → Teszt; deterministic representation-conformance test
**Date/time (UTC or explicit timezone):** 2026-12-14 (Europe/Budapest)
**Responsible researcher:** Elsőtiszt, under explicit Kapitány authorization
**Authorization and phase-lock check:** Kapitány authorized the initial SHA-256d graph model on 2026-12-14. No SHA-03 phase is opened, no ARAKR training is authorized, no agent is created or activated, and no final architecture is accepted.

## Identity and classification

**Research line and claim ID(s):** SHA-02 / SHA-256d graph representation; bounded claim ARAKR-SHA256D-GRAPH-MODEL-R1.
**Claim class:** PROPOSED_ARCHITECTURE + DERIVATION + EXECUTED_TEST after CI evidence is archived; no cryptanalytic claim.
**Intended model:** A typed directed acyclic hierarchical data-flow graph for exact SHA-256d computation, with a local Boolean tensor-factor catalogue for primitive bit relations.
**Scope restriction:** The graph is a structural representation, not a new SHA-256 implementation, solver, attack, security proof, or claim that full tensor contraction is computationally feasible.

## Research question and model lineage

**Research question / falsifiable claim:** Does the constructed hierarchical graph for an arbitrary byte string encode the exact SHA-256d padding, block order, message-schedule dependencies, 64 round transitions per compression block, feed-forward boundaries, digest serialization, and outer-hash dependency, while remaining a directed acyclic graph? For the Bitcoin Genesis 80-byte header, does it produce exactly three compression modules and 192 round nodes, with a raw digest matching an independent hashlib double-SHA256 reference and the archived Bitcoin Core Genesis value?
**Hypothesis and version:** H-SHA256D-GRAPH-R1. A graph assembled from the specified module templates can faithfully represent SHA-256d data dependencies without flattening the two nested hashes into one opaque operation.
**Parent model ID:** SHA02-BITCOIN-CORE-V27-SHA256D-REFERENCE-R1
**Model/specification ID and version:** ARAKR-SHA256D-GRAPH-MODEL-R1
**Equations, variables, units and conventions:** Byte strings are finite sequences in {0,...,255}; SHA-256 words are 32-bit unsigned values; all word additions are modulo 2^32; rotations are fixed bit permutations; inner padding is M || 0x80 || 0^k || BE64(8|M|) to a 64-byte multiple; the inner digest serializes eight state words big-endian; the outer input is exactly 32 digest bytes and is padded independently; graph edges point from producer to consumer; each compression module has 64 message-schedule words, 64 round nodes, and one feed-forward node.
**Assumptions, domain and exclusions:** Standard SHA-256 with canonical constants; message input is an exact byte sequence; no keyed mode, salt, truncation, or custom schedule; the first model is hierarchical and operation-level, not a flattened bit-level SAT instance. Tensor factors are local 0/1 indicator relations for XOR, AND, NOT, Ch, Maj and full-adder constraints. Full tensor contraction and its complexity are not claimed as executed.
**Original evidence IDs that must remain linked:** SHA-02 pinned Bitcoin Core v27.0 source commit d82283950f5ff3b2116e705f931c6e89e5fdd0be; existing SHA-256 Python reference; existing 192-round Bitcoin Genesis Python/C++ trace; Genesis raw SHA-256d digest 6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000.
**Pattern currently inferred from the data:** SHA-256d is a composition of two independently padded SHA-256 computations. An 80-byte Bitcoin block header yields two inner compression blocks and one outer compression block: three compression modules and 192 round transitions.
**Alternative interpretations to be tested:** A graph may be structurally complete but have a missing dependency edge, incorrect padding byte, incorrect schedule recurrence, round ordering error, or incorrect feed-forward/digest byte order. Structural counts alone do not prove semantic correctness.
**Expected model change:** A first versioned graph builder and graph schema are added; no pre-existing SHA-02 implementation is replaced.

## Data provenance and separation

**Data source and provenance:** Deterministic test input is the Bitcoin Genesis 80-byte header serialized in network/display header field order exactly as archived in the repository. Formulae and K constants follow NIST FIPS 180-4 and the pinned Bitcoin Core v27.0 reference.
**Development/refinement data IDs and SHA-256:** NOT_APPLICABLE — no fitted parameters or training data; implementation is a deterministic specification translation.
**Validation data IDs and SHA-256:** SHA256D-GENESIS-HEADER-80B; expected raw digest and displayed hash are fixed public reference values. The test compares against Python hashlib and the archived Core result; no learned data.
**Post-refinement holdout/external data IDs and SHA-256:** NOT_APPLICABLE — deterministic structural representation, no statistical fitting or train/test partition.
**Data overlap/leakage statement:** NOT_APPLICABLE — fixed standards-based algorithm and public known-answer vector; there is no fitted model or statistical dataset.
**NOT_APPLICABLE rationale for data split, if relevant:** This is a deterministic model-conformance exercise. Substitute controls are exact padding-byte assertions, exact graph dependency checks, DAG validation, known-answer digest comparison, and the archived Bitcoin Core reference.
**Source provenance:** Current base master 051623a79ebb3a6621a03c86d1e79a69c7aa8318; implementation commit is assigned by the branch commit history.

## Initial and post-refinement test plan

**Initial tests, including differential/reference tests where applicable:** Verify padding for lengths 0, 1, 55, 56, 63, 64, 65 and 80 bytes; verify message schedule length and recurrence dependencies; verify exactly 64 ordered round nodes per compression; verify each round depends on its predecessor and its own W[t]; verify feed-forward depends on the initial state and round 63; verify all edges resolve and the graph is acyclic; for the Genesis 80-byte header verify inner block count 2, outer block count 1, total compression count 3, total round count 192, and raw/displayed digest parity with hashlib and the pinned Core vector.
**Post-refinement tests on fresh/holdout data or justified substitute:** No refinement is performed in this R1 initial model. Any correction creates R2 and repeats all fixed known-answer and structural tests; an additional independent message length or independently generated test vector must be added before claiming broader conformance.
**Regression, boundary and invalid-input tests:** Empty and padding-boundary messages; one- and two-block messages; wrong input type; duplicate node IDs; unresolved edge endpoints; cycle detection; incorrect module count; incorrect round count.
**Metrics, tolerances, measurement resolution and statistical power (if empirical):** Exact integer/byte equality; zero tolerance; graph node and edge counts; topological-sort success; raw digest equality. No statistical sampling.
**Independent implementation/oracle and comparison method:** Python hashlib.sha256 applied twice is the independent digest oracle. The known Bitcoin Genesis raw digest and displayed hash are compared with the archived Bitcoin Core v27.0 record. The graph builder's schedule generator is separately checked by exact recurrence and known schedule words from the existing reference implementation.
## Acceptance, rejection and stop conditions

**Acceptance criteria:** Every structural invariant passes; every padding block is byte-exact; Genesis graph has 3 compression modules and 192 round nodes; raw digest equals 6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000; displayed hash equals 000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f.
**Rejection criteria:** Any edge omission, cycle, invalid node reference, incorrect padding, wrong block/schedule/round order, digest mismatch, or ambiguous node/port semantics. A graph that only matches counts but not exact dependency rules is rejected.
**Stop conditions and technical-failure classification:** Stop if the graph schema cannot represent a dependency exactly or if an oracle comparison fails. Missing dependencies, CI infrastructure failures, or failed test invocation are TECHNICAL_FAILURE, not a scientific negative. Preserve failing artefacts.
**Rules for UNKNOWN, timeout, missing data and failed reproduction:** No solver search is part of this experiment. Missing oracle data or inability to reproduce is NOT_RECORDED / TECHNICAL_FAILURE; it is not a cryptographic result.
**What result would falsify the stated claim:** A valid test case where the constructed graph disagrees with the exact padding/schedule/round/feed-forward dependency or independent SHA-256d output.

## Reproducibility and environment

**Exact command/procedure:** python -m unittest -v 05_VALIDATION.test_sha256d_graph_model; CI also runs the repository's full Python research test suite.
**Random seed(s) or deterministic-input declaration:** Deterministic; no random seed. Genesis header bytes and all boundary-length inputs are fixed in the tests.
**Runtime environment and hardware:** GitHub Actions Ubuntu runner, with Python version captured in workflow output.
**Compiler/interpreter and exact version:** CPython 3.13.x in GitHub Actions.
**Dependencies and exact versions:** Python standard library only for graph builder and tests; no new runtime dependency.
**Expected outputs and oracle:** JSON-serializable graph model; DOT export; deterministic node/edge IDs; test summary; raw/displayed Genesis SHA-256d digest.
**Output/log/artifact paths:** 04_IMPLEMENTATIONS/Python/sha256d_graph_model.py; 05_VALIDATION/test_sha256d_graph_model.py; 02_CRYPTOGRAPHY/SHA256d/SHA256D_GRAPH_MODEL_R1.md; GitHub Actions Python research test log.
**Artifact SHA-256 after execution or NOT_RECORDED before execution:** NOT_RECORDED before CI execution; source commit SHA and workflow run are authoritative identities.
**Owner and authorization / phase-lock check:** Elsőtiszt, under Kapitány authorization 2026-12-14; SHA-03 remains LOCKED; ARAKR training remains LOCKED; no agents activated; final architecture not accepted.
**Evidence graph node IDs:** CLAIM-SHA256D-GRAPH-R1, DATA-SHA256D-GENESIS-80B, MODEL-SHA256D-GRAPH-R1, IMPL-SHA256D-GRAPH-R1, TEST-SHA256D-GRAPH-R1, RUN-SHA256D-GRAPH-R1, ART-SHA256D-GRAPH-R1

## Evidence graph and archive plan

**Planned edges:** Claim INPUTS_FIXED Data; Claim MODELED_BY Model; Model IMPLEMENTED_BY Implementation; Test TESTS_MODEL Model; Test VALIDATES_CLAIM Claim; Test EXECUTED_IN Run; Run PRODUCED Artifact.
**Claim register destination:** New bounded graph-representation claim in this model's evidence graph; no SHA-256 security/injectivity claim is added or modified.
**Negative-results disposition and archive destination:** NOT_APPLICABLE before execution; a deterministic model-conformance failure is logged as TECHNICAL_FAILURE, not as a cryptographic negative result.
**Model/version lineage destination:** 02_CRYPTOGRAPHY/SHA256d/SHA256D_GRAPH_MODEL_R1.md; source lineage SHA-02 Bitcoin Core v27.0 / Genesis.
**Independent reviewer / independence requirement:** Python hashlib known-answer comparison plus pinned Core baseline; external review of the graph/tensor representation remains NOT_PERFORMED.
