# Implementations

This directory contains reference and experimental code. Experimental implementations are not production-ready by default.

## Current index

- **CPU timing probe:** `Cpp/cpu_timing_probe.cpp`; build, execution and limitations in `Cpp/CPU_TIMING_PROBE_README.md`.
- **CPU timing CSV validator:** `../05_VALIDATION/validate_cpu_timing_probe.py`.
- **CPU timing descriptive analyzer:** `../05_VALIDATION/analyze_cpu_timing_probe.py`; strict metadata/CSV consistency checks and JSON report; 12 analyzer regression tests.
- **Keccak-f[1600], SHAKE256 and TupleHash256 reference:** `Python/keccak_ref.py`.
- **GI recurrence probe:** `Python/gi_recurrence_probe.py`.
- **SHA-02 Genesis and 192-round trace tooling:** `Python/sha02_round_trace.py`, `Python/sha02_192_round_trace.py`, and the C++ cross-check source.
- **SHA-256 fixed-round inverse:** `Python/sha256_round_inverse.py`; reversible only for fixed W/K at each round and for a fixed 64-word schedule. It does not invert the full feed-forward compression.
- **CL-007 multi-round structural probe:** `Python/cl007_multirc_probe.py` (T1–T5, fixed point and r=1/r=2 counterexamples; no r>=3 collision claim).
- **CL-007 elimination wrapper:** `Python/cl007_elimination.py` (reconstruct, reduced residual and full eight-word preimage verification for r=1,2,3).
- **CL-007 exact 32-bit BitVec forward model:** `Python/cl007_bitvector.py`; fixed-W/K compression expression for r=1..64, concrete evaluator, Python-equivalence checker and fixed-target alternate-preimage query. Demo: `Python/cl007_bitvector_demo.py`; tests: `../05_VALIDATION/test_cl007_bitvector.py`; Z3 dependency: `z3-solver==5.5.0.0`. PR #102 and post-merge master CI passed 147/147 tests; forward equivalence PASS at r=1,2,3,64.
- **CL-007 exact 32-bit bit-vector model:** `Python/cl007_bitvector.py`; fixed-W/K forward compression for r=1..64, concrete forward equivalence checker and fixed-target alternate-preimage query builder. Demo: `Python/cl007_bitvector_demo.py`; tests: `../05_VALIDATION/test_cl007_bitvector.py`; pinned dependency: `z3-solver==5.5.0.0`.
- **Finite-state preimage-fiber reference backend:** `Python/finite_fiber.py`; exact exhaustive preimage sets, property identifiability, and finite-domain injectivity witnesses. Demo: `Python/finite_fiber_demo.py`; tests: `../05_VALIDATION/test_finite_fiber.py`.
- **Z3 finite-integer solver adapter:** `Python/finite_fiber_z3.py`; full model enumeration, property ambiguity queries, global injectivity witness, SMT-LIB formula digest, and exhaustive-oracle comparison. Demo: `Python/finite_fiber_z3_demo.py`; tests: `../05_VALIDATION/test_finite_fiber_z3.py`; dependency: `z3-solver==5.5.0.0`.
- **ISR01-1.0 trace bundle:** `Python/sha02_isr01_trace.py`; generates/validates three per-compression JSONL files, schedule records, summaries, manifest and checksums.

## Language layout

- `Cpp/` — native reference implementations.
- `Python/` — independent or analysis implementations.
- `JavaScript/` — experimental implementations; use BigInt or byte-wise exact comparison for 256-bit integer operations, never IEEE-754 Number.
- `Reference/` — pinned external source snapshots or minimal reference adapters, subject to licensing and provenance.

## Rules

- Every implementation must identify its specification and version.
- Keep production/reference code separate from experiments.
- Record dependencies and compiler/interpreter versions.
- Tests must have deterministic vectors where possible.
- Do not claim execution or correctness from code inspection alone.
- Cryptographic implementations must use standard, vetted libraries for standard algorithms; custom cryptography remains research-only.
- Measurement analysis must preserve raw input and metadata, identify the exact run configuration, and clearly separate descriptive statistics from entropy assessment.


## CL-007 differential and bidirectional engines

- `Python/cl007_differential.py`: exact one-bit Boolean derivative for P_r and C_r, modular/XOR difference utilities, the collision identity (P_r(H+\Delta)-P_r(H)=-\Delta), T3 difference parameterization for r=1,2,3, and a Z3 32-bit differential query with Python witness recomputation.
- `Python/cl007_bidirectional.py`: exact symbolic forward/inverse working-state rounds and fixed-target midpoint query (P_{0:m}(H)=P_{m:r}^{-1}(C-H)).
- Both modules are experimental research code, not production cryptography. A midpoint split is a formula reformulation; no automatic MITM speedup is claimed.
- Bounded experiment runner: `Python/cl007_differential_demo.py`; runs unpinned T3 differential searches for r=1/r=2 and direct/bidirectional fixed-target controls with a 10 s per-query timeout. It preserves UNKNOWN and cross-checks each SAT witness with an independent Python round implementation plus `cl007_bitvector.py`. It writes each executed SMT-LIB formula, JSON result, exact schedule/constants and a manifest under `build/cl007-differential-results/` for the Actions artifact.
- Executed r=1/r=2 witnesses and formula digests: `../05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`; canonical run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237), 159 tests PASS; exact formula archive [#16650448326](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237/artifacts/16650448326). No r=3 search is included.
- Regression tests: `../05_VALIDATION/test_cl007_differential_bidirectional.py`.

## CL-007 reduced-residual and 2-adic utilities

- Fixed-target r=3 alternate-preimage solver: Python/cl007_reduced_residual_solver.py. It searches only the three free 32-bit words after exact elimination, i.e. 96 symbolic bits for one fixed target and schedule. It does not use a T3 pair-difference restriction.
- Runner: Python/cl007_r3_residual_demo.py. It archives the exact SMT-LIB, JSON result and execution manifest.
- Scalar 2-adic linear congruence solver: Python/two_adic_linear.py. It solves ax=b modulo 2^n and consumes an already diagonalized Smith form to count kernels; general matrix Smith reduction is not implemented.
- Tests: ../05_VALIDATION/test_cl007_reduced_residual_solver.py and ../05_VALIDATION/test_two_adic_linear.py. The preregistered preflight completed 12/12 PASS. The fixed-target Z3 query then returned UNKNOWN/timeout after 60,004.999 ms; no witness was produced. See ../05_VALIDATION/CL007_R3_FIXED_TARGET_RESIDUAL_EXECUTION_REPORT_R1.md.

## SHA-256d graph model

- Hierarchical operation-level SHA-256d DAG builder: Python/sha256d_graph_model.py.
- It emits typed graph nodes and edges, validates uniqueness and acyclicity, and serializes to JSON and Graphviz DOT.
- It includes local Boolean tensor-factor metadata for XOR, AND, NOT, Ch, Maj and full-adder relations. It does not yet expand the full bit-level graph or contract a tensor network.
- Genesis 80-byte reference graph: exactly three compression modules and 192 round nodes; CI validation is tracked in ../05_VALIDATION/SHA256D_GRAPH_MODEL_VALIDATION_R1.md.
