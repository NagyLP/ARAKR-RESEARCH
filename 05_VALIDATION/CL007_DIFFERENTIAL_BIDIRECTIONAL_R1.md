# CL-007 Differential and Bidirectional Validation R1

**Report ID:** ARAKR-CL007-DIFF-BIDIR-VALIDATION-001  
**Report date:** 2026-12-13 (Europe/Budapest)  
**Base master:** e311899e13a2d9c2cc8234a02bf42f0eea0146fb  
**Branch:** research/cl007-differential-bidirectional-r1  
**Current evidence status:** IMPLEMENTED_ON_BRANCH / CI_PENDING

## 1. Scope

This validation module covers:
- modular and XOR difference distinction;
- one-bit Boolean derivative compared against direct working-state and compression forward evaluation;
- archival of the exact executed SMT-LIB formulas and machine-readable result metadata;
- the exact identity between the differential residual and the compression-output difference;
- T3 difference parameterization for r=1,2,3;
- T3-constrained Z3 BitVec collision formula;
- symbolic forward/inverse working-state round trips;
- bidirectional midpoint constraints for fixed-target alternate-preimage queries.

It does not run an unconstrained r=3 search or a 64-round compression injectivity query.

## 2. Source paths

- 04_IMPLEMENTATIONS/Python/cl007_differential.py
- 04_IMPLEMENTATIONS/Python/cl007_bidirectional.py
- 04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py
- 04_IMPLEMENTATIONS/Python/cl007_bitvector.py
- 04_IMPLEMENTATIONS/Python/sha256_round_inverse.py
- 05_VALIDATION/test_cl007_differential_bidirectional.py

Specification:
- 09_RESEARCH_PROPOSALS/CL007_DIFFERENTIAL_BIDIRECTIONAL_SEARCH_R1.md

The existing workflow discovers all test_*.py files under 05_VALIDATION; no workflow edit is required for the new regression module.

## 3. Exact identities under test

For H2=H1+Delta modulo 2^32:

    C_r(H2)-C_r(H1)
      = Delta + P_r(H1+Delta)-P_r(H1).

Thus:

    C_r(H1)=C_r(H1+Delta)
      iff P_r(H1+Delta)-P_r(H1)=-Delta.

The test module checks this identity on deterministic random state/difference pairs, including r=1,2,3 and 64.

It also verifies that modular difference and XOR difference remain distinct representations. The archived r=1/r=2 collision pairs are checked against the T3 parameterization.

## 4. Formula-acceptance tests versus discoveries

The T3 solver tests pin the already-published r=1/r=2 state and difference parameters. The bidirectional solver tests likewise pin the known alternate state. These tests establish that the new formulas accept and verify known witnesses.

They are NOT unconstrained collision discoveries. The test output must not be presented as a new collision search.

## 5. Executed experiment and CI evidence

Unpinned differential search and independent witness verification were executed in:
- [Python Actions run #49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237)
- Canonical experiment source commit: `894ea0fb411f2291835e587d1588227844675665`.
- Solver: Z3 5.5.0; workflow dependency pinned to `z3-solver==5.5.0.0`.
- Fixed schedule: padded single-block `abc`; free-start reduced-round compression.
- r=1: `DIFFERENTIAL_COLLISION_FOUND`, 30.428 ms.
- r=2: `DIFFERENTIAL_COLLISION_FOUND`, 4,084.922 ms.
- Both witnesses passed the independent `sha256_round_inverse.py` Python round path and `cl007_bitvector.py` Z3 BitVec forward recompression.
- Formula digests, exact H1/H2/Delta/output vectors and direct/bidirectional timeout controls are in `CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`.

The regression test was corrected and the resulting PR Python run:
- [PR Actions run #49053641755](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49053641755): 158 unittest tests, SUCCESS; the new `test_unconstrained_r1_r2_solver_witnesses_regression` passed.
- The same workflow's BitVec forward-model audit passed.
- The pre-existing 10,000-per-depth elimination stress audit passed at r=1,2,3.

This records a positive reduced-round free-start compression witness, not a SHA-256 message/digest collision. The direct fixed-target and midpoint query statuses are UNKNOWN after 10-second timeouts, not UNSAT.

## 6. Non-claims

- No r=3 collision search was run by this work.
- Unpinned r=1/r=2 T3 differential collision searches were executed and independently forward-verified; these are reduced-round free-start compression collisions only.
- No 64-round compression injectivity result is produced.
- Fixed-W/K round inversion does not invert arbitrary SHA-256 messages or complete feed-forward compression by itself.
- The midpoint encoding is an exact reformulation; no MITM speedup is assumed.
- Independent mathematical review remains pending.
