# CL-007 Exact 32-Bit Bit-Vector Forward Model R1

**ID:** ARAKR-CL007-BITVECTOR-R1  
**Status:** IMPLEMENTED — PR/MASTER CI PENDING; INDEPENDENT REVIEW PENDING  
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

- Bit-vector implementation: https://github.com/NagyLP/ARAKR-RESEARCH/blob/research/cl007-bitvector-r1/04_IMPLEMENTATIONS/Python/cl007_bitvector.py
- Forward-model demo: https://github.com/NagyLP/ARAKR-RESEARCH/blob/research/cl007-bitvector-r1/04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py
- Test module: https://github.com/NagyLP/ARAKR-RESEARCH/blob/research/cl007-bitvector-r1/05_VALIDATION/test_cl007_bitvector.py
- Python reference implementation: https://github.com/NagyLP/ARAKR-RESEARCH/blob/research/cl007-bitvector-r1/04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py
- Existing r=1/r=2 collision vectors: https://github.com/NagyLP/ARAKR-RESEARCH/blob/research/cl007-bitvector-r1/04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py
- CI workflow: https://github.com/NagyLP/ARAKR-RESEARCH/blob/research/cl007-bitvector-r1/.github/workflows/python-research-tests.yml
- Canonical negative-results rule: https://github.com/NagyLP/ARAKR-RESEARCH/blob/research/cl007-bitvector-r1/00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md
- Canonical negative-results archive: https://github.com/NagyLP/ARAKR-RESEARCH/tree/research/cl007-bitvector-r1/10_RESEARCH_NEGATIVES

Reproduction from a fresh repository checkout:

    python -m pip install --disable-pip-version-check z3-solver==5.5.0.0
    PYTHONPATH=04_IMPLEMENTATIONS/Python python -m unittest -v 05_VALIDATION.test_cl007_bitvector
    PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py

The complete project CI additionally runs unittest discovery, the finite-fiber Z3 demo and the existing 10,000-per-depth CL-007 elimination stress audit. The CI log and exact commit must be cited after execution; local Z3 execution is not claimed in this record.
