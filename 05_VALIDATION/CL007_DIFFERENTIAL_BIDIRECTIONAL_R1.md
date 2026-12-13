# CL-007 Differential and Bidirectional Validation R1

**Report ID:** ARAKR-CL007-DIFF-BIDIR-VALIDATION-001  
**Report date:** 2026-12-13 (Europe/Budapest)  
**Base master:** e311899e13a2d9c2cc8234a02bf42f0eea0146fb  
**Branch:** research/cl007-differential-bidirectional-r1  
**Current evidence status:** IMPLEMENTED_ON_BRANCH / CI_PENDING

## 1. Scope

This validation module covers:
- modular and XOR difference distinction;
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

## 5. Pending execution

No CI result is asserted in this file before the GitHub Actions run for this branch/PR is observed.

When CI completes, record:
- exact tested head SHA;
- workflow run ID and link;
- unittest count and result;
- test names and runtime;
- any failures with exact logs;
- Python/Z3 version;
- formula hashes only for formulas actually executed;
- all UNKNOWN/timeout outcomes without promotion.

If CI fails, preserve the run and classify it correctly. Do not write EXECUTED_PASS until the relevant jobs actually pass.

## 6. Non-claims

- No r=3 collision has been found by this work.
- No unconstrained r=1/r=2 search is claimed.
- No 64-round compression injectivity result is produced.
- Fixed-W/K round inversion does not invert arbitrary SHA-256 messages or complete feed-forward compression by itself.
- The midpoint encoding is an exact reformulation; no MITM speedup is assumed.
- Independent mathematical review remains pending.
