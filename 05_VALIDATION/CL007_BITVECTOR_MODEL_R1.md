# CL-007 Exact 32-Bit Bit-Vector Forward Model R1

**ID:** ARAKR-CL007-BITVECTOR-R1  
**Status:** IMPLEMENTED — PR AND POST-MERGE MASTER CI PASS; INDEPENDENT REVIEW PENDING  
**Research line:** Free-start SHA-256 compression, fixed message schedule and constants.  
**Dependency:** z3-solver==5.5.0.0, installed by the pinned Python research workflow.

## 1. Purpose and strict scope

This stage encodes the existing Python free-start SHA-256 compression function as exact Z3 32-bit bit-vector expressions. Its first purpose is forward-model equivalence: on identical eight-word chaining states, fixed round schedule and round count, the Z3 output must equal the existing Python implementation word-for-word.

This stage does not claim:
- a SHA-256 digest collision or message preimage;
- a practical cryptographic attack;
- an r=3 collision;
- injectivity or non-injectivity of the 64-round compression map;
- independent mathematical certification.

The model is for arbitrary 256-bit chaining states with fixed concrete W and K. The schedule is supplied as a concrete tuple. Message-schedule expansion and arbitrary-block search are not encoded here.

## 2. Mathematical function being encoded

For a fixed round count r, fixed schedule words W_0,...,W_(r-1), and the SHA-256 round constants K_t, let P_r be the sequence of r SHA-256 working-state rounds. The free-start compression output is:

\[
C_r(H;W)=H+P_r(H;W)\pmod {2^{32}}
\]

word by word, where H is an eight-word 256-bit chaining state.

Every symbolic word is a Z3 BitVec(32). Thus:
- additions and subtractions are exactly 32-bit modular operations;
- rotations preserve 32-bit width;
- XOR, AND and NOT are bit-vector Boolean operations;
- K_t and W_t are fixed concrete 32-bit words;
- the final feed-forward addition is also 32-bit modular addition.

No floating-point values, mathematical-integer approximations or inferred modulo semantics are used in this backend.

## 3. Implementation and test paths

- 04_IMPLEMENTATIONS/Python/cl007_bitvector.py — symbolic 32-bit compression rounds, concrete evaluator, Python-equivalence checker, fixed-target alternate-preimage query builder, SAT witness recompression, and formula SHA-256 provenance.
- 04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py — deterministic r=1,2,3,64 forward comparison and archived r=1/r=2 pair verification.
- 05_VALIDATION/test_cl007_bitvector.py — deterministic forward-equivalence and fixed-target query tests.
- 04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py — existing Python reference implementation, K constants, abc schedule and archived counterexamples.
- .github/workflows/python-research-tests.yml — installs the pinned Z3 dependency, discovers the tests and runs the bit-vector demo as a dedicated CI step.

## 4. Forward-model validation design

The deterministic test suite uses seed 20261213 and the existing 64-word abc message schedule.

The tests compare each of the eight 32-bit symbolic output words with cl007_multirc_probe.compress_r() at:
- r=1;
- r=2;
- r=3;
- r=64.

They also feed the already archived r=1 and r=2 collision pairs through both the Python and Z3 forward implementations. A pair is accepted only when:
- the states are distinct;
- both implementations return identical outputs for each state;
- the two states share the same eight-word output.

These archived pairs are pre-existing witnesses. This test does not discover them again.

## 5. Fixed-target alternate-preimage query

For one known state H_0, fixed schedule W and round count r, the query builds the target:

\[
C_0=C_r(H_0;W)
\]

and asks whether another chaining state exists:

\[
\exists H\in(\mathrm{BV}_{32})^8:
\quad C_r(H;W)=C_0
\quad\land\quad H\ne H_0.
\]

Interpretation:
- ALTERNATE_PREIMAGE_FOUND: a distinct chaining state was found. The returned state is recompressed by both Z3 and Python before it is accepted.
- NO_ALTERNATE_PREIMAGE_FOR_TARGET: no other state exists for this particular output, schedule and round count, assuming the exact model encoding.
- UNKNOWN: timeout or solver uncertainty. It is not promoted to either SAT or UNSAT.

An UNSAT result for one target is not a proof of global injectivity. A SAT witness in this free-start compression map is not a SHA-256 message/digest collision.

The current r=1/r=2 query tests pin the already known alternate state into the solver query. This confirms that the formula accepts the archived witness and that the executed SMT formula is preserved in the query hash. These pinned checks are not an unconstrained solver discovery. The demo states this explicitly.

## 6. Reproduction

From a fresh repository checkout:

    python -m pip install --disable-pip-version-check z3-solver==5.5.0.0
    PYTHONPATH=04_IMPLEMENTATIONS/Python python -m unittest -v 05_VALIDATION.test_cl007_bitvector
    PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py

The project CI also runs full unittest discovery and the existing CL-007 10,000-per-depth reconstruction audit.

## 7. Evidence classification

Before CI execution:
- code state: IMPLEMENTED;
- tests: PLANNED / NOT YET EXECUTED;
- model equivalence: NOT YET VERIFIED;
- independent review: PENDING.

A passing CI run will support implementation-level forward equivalence on the tested states and round counts. It will not, by itself, prove the SHA-256 compression model mathematically equivalent for every possible 256-bit state. Independent proof/review remains a separate gate.

## 8. Next gates

1. Pass PR and post-merge master CI; preserve full log, exact commit and formula metadata.
2. Independently review the bit-vector expression against the SHA-256 round specification and Python reference.
3. Build and verify the r=1/r=2 fixed-target queries without pinning the second state, then compare any SAT witnesses to the archived pairs and independently recompress them.
4. Only after those gates, execute the r=3 fixed-target two-state query for the fixed schedule, preserving SAT/UNSAT/UNKNOWN.
5. Treat the full 64-round two-state injectivity query as a distinct later task with its own forward-encoding and solver-proof gates.

No r=3 collision and no full 64-round injectivity result is established by this R1 forward-model implementation.


## 9. Canonical full repository URLs and execution paths

Branch under review: research/cl007-bitvector-r1. The following URLs open the exact files on that branch.

- Bit-vector implementation: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/cl007_bitvector.py
- Forward-model demo: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py
- Test module: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/05_VALIDATION/test_cl007_bitvector.py
- Python reference implementation: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py
- Existing r=1/r=2 collision vectors: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py
- CI workflow: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/.github/workflows/python-research-tests.yml
- Canonical negative-results rule: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md
- Canonical negative-results archive: https://github.com/NagyLP/ARAKR-RESEARCH/tree/master/10_RESEARCH_NEGATIVES

Reproduction from a fresh repository checkout:

    python -m pip install --disable-pip-version-check z3-solver==5.5.0.0
    PYTHONPATH=04_IMPLEMENTATIONS/Python python -m unittest -v 05_VALIDATION.test_cl007_bitvector
    PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py

The complete project CI additionally runs unittest discovery, the finite-fiber Z3 demo and the existing 10,000-per-depth CL-007 elimination stress audit. PR and master CI execution evidence is recorded in Section 10 below. Local Z3 execution is not claimed.


## 10. PR and post-merge master execution evidence — PASS

**PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/102  
**PR head tested:** ae9a1f20422f052daaa3b6f462afadf262cc0da2  
**PR merge commit / resulting master HEAD:** 863bbe47a2b6651a4136a01d15f48dde5461f1b7

### Python test execution

- PR Python Actions run #49050227988: SUCCESS — 147 tests in 1.445 s, OK.
- Post-merge master Python Actions run #49050310446: SUCCESS — 147 tests in 1.384 s, OK.
- The 9 new CL-007 bit-vector tests are included in both 147-test runs.
- Z3 package pin: z3-solver==5.5.0.0.
- Z3 engine version printed by the demo: 5.5.0.
- CI interpreter: CPython 3.13.18.

### Exact forward-model demo output

The demo used the existing 64-word fixed abc schedule and seed 20261213.

- r=1: 6 deterministic eight-word states — FORWARD_EQUIVALENCE PASS.
- r=2: 6 deterministic eight-word states — FORWARD_EQUIVALENCE PASS.
- r=3: 6 deterministic eight-word states — FORWARD_EQUIVALENCE PASS.
- r=64: 2 deterministic eight-word states — FORWARD_EQUIVALENCE PASS.

Every comparison checked all eight 32-bit output words between the Z3 BitVec evaluator and the existing Python compress_r() reference.

### Archived r=1/r=2 pair formula checks

These are known witnesses from the existing Python probe, not newly discovered solver collisions. In each query the archived alternate state was explicitly pinned before check-sat.

- r=1 target: ec07d275 7bee4522 7feba3d0 0be9fa0e 1d7de9e2 dc1e577e dcb7a589 ef66ff47.
- r=1 result: ALTERNATE_PREIMAGE_FOUND; pinned witness passed symbolic and Python forward verification.
- r=1 executed SMT-LIB SHA-256: b3a09ec3dbd1a7f256f628295ef739ae8d4110674861d6ab7f30c6f2822e3995.
- r=2 target: 3fcb854d 21df93b0 1e5f74ab 9c3d11f2 40b8e6a5 d7a2c913 6b1f88e4 2af0c35d.
- r=2 result: ALTERNATE_PREIMAGE_FOUND; pinned witness passed symbolic and Python forward verification.
- r=2 executed SMT-LIB SHA-256: 1e3557aee32c90cda6a7f6acd1d1d7dee3d64f8fac026ae17940e3d390835d53.

Both PR and master demos printed BITVECTOR_MODEL_AUDIT: PASS, R3_COLLISION_SEARCH: NOT RUN and 64_ROUND_INJECTIVITY_QUERY: NOT RUN.

### Existing CL-007 10,000-per-depth audit

The same Python workflows also executed the pre-existing elimination stress protocol:
- r=1: reconstruction 10,000/10,000; eliminated-tail 10,000/10,000; residual-check 20,000/20,000; PASS.
- r=2: reconstruction 10,000/10,000; eliminated-tail 10,000/10,000; residual-check 20,000/20,000; PASS.
- r=3: reconstruction 10,000/10,000; eliminated-tail 10,000/10,000; residual-check 20,000/20,000; PASS.
- Overall AUDIT: PASS on both PR and master.

### Other required PR checks

- PR CPU run #49050228145: SUCCESS — Linux/GCC and Windows/MSVC.
- Post-merge master CPU run #49050310448: SUCCESS — Linux/GCC and Windows/MSVC.
- PR SHA-02 reference run #49050227990: SUCCESS.
- PR full CBlockHeader integration run #49050228029: SUCCESS.
- PR TupleHash independent cross-check run #49050228043: SUCCESS.

### Full run URLs and canonical source paths

- PR #102: https://github.com/NagyLP/ARAKR-RESEARCH/pull/102
- PR merge commit: https://github.com/NagyLP/ARAKR-RESEARCH/commit/863bbe47a2b6651a4136a01d15f48dde5461f1b7
- PR Python log: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050227988
- Master Python log: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050310446
- PR CPU log: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050228145
- Master CPU log: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050310448
- SHA-02 PR log: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050227990
- CBlockHeader PR log: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050228029
- TupleHash PR log: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050228043
- Source: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/cl007_bitvector.py
- Demo: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py
- Tests: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/05_VALIDATION/test_cl007_bitvector.py
- Python reference: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py
- Workflow: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/.github/workflows/python-research-tests.yml

### Evidence boundaries

The PR and master runs establish deterministic implementation-level forward equivalence for the tested states and round counts. They do not prove a universal identity for all 2^256 chaining states and do not replace independent mathematical review.

The fixed-target r=1/r=2 checks are pinned to known alternate states; they are formula-consistency checks, not unconstrained solver discoveries.

No unconstrained CL-007 alternate-preimage query has been executed in this revision. No r=3 collision is established. No full 64-round injectivity result is established. Independent review remains PENDING.
