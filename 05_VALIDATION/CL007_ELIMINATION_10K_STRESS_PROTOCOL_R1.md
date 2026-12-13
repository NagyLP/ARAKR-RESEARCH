# CL-007 Elimination — 10,000-Sample Stress Protocol R1

**Protocol ID:** ARAKR-CL007-10K-STRESS-R1  
**Created:** 2026-12-13 (Europe/Budapest)  
**Scope:** Free-start SHA-256 compression, fixed abc message schedule and SHA-256 constants, modulo 2^32, r=1,2,3.

## 1. Why the earlier regression suite used 200

The 200-state count was a fast deterministic regression sample chosen to keep the ordinary unit-test phase short. It was not derived from a confidence calculation, was not a mathematical sufficiency threshold, and must not be interpreted as evidence that 200 samples establish correctness.

The regression suite continues to use 200 cases per round depth so code changes receive fast feedback. A separate extended CI step now runs 10,000 samples at each supported round depth.

## 2. Extended CI workload

Command:

    PYTHONPATH=04_IMPLEMENTATIONS/Python \
    python 04_IMPLEMENTATIONS/Python/cl007_elimination.py \
      --samples 10000 --seed 20261210

The audit loops over r=1,2,3. Therefore --samples 10000 means **10,000 iterations per round depth**, not 10,000 total:

| Per-depth check | r=1 | r=2 | r=3 | Total |
|---|---:|---:|---:|---:|
| Known preimage reconstruction from its original free words | 10,000 | 10,000 | 10,000 | 30,000 |
| Arbitrary target + arbitrary free-word reconstruction | 10,000 | 10,000 | 10,000 | 30,000 |
| Eliminated tail equations checked (8-r coordinates in each case) | 10,000 | 10,000 | 10,000 | 30,000 cases |
| Residual checks (known-preimage + arbitrary-target cases) | 20,000 | 20,000 | 20,000 | 60,000 |

The same deterministic random.Random seed is used so the run is exactly reproducible with the same Python algorithm and source version.

## 3. What the stress audit checks

For known preimages:
- generate random eight-word H;
- compute C = C_r(H);
- retain the original r free words from H;
- reconstruct H and compare all eight words;
- recompute compression and compare all eight output words;
- verify the residual is exactly zero.

For arbitrary target/free-word pairs:
- generate a random eight-word target C and r random free words;
- reconstruct a candidate H;
- recompute all eight output words;
- verify that output coordinates r..7 equal target coordinates r..7;
- verify that G_r equals the first r output discrepancies.

The audit is an implementation-consistency stress test of the stated elimination identities and residual-map implementation.

## 4. Why 10,000 still is not a proof

A passing finite sample does not prove a universal identity over all 32-bit words. The free-word spaces have sizes:

- r=1: 2^32;
- r=2: 2^64;
- r=3: 2^96.

Even 10,000 samples are a small finite subset. The value of the stress audit is that it broadens bug detection while preserving deterministic reproduction. The algebraic identities still require a symbolic derivation and independent review.

The samples are drawn from Python's deterministic Mersenne Twister PRNG. This is appropriate for reproducible implementation testing; it is not cryptographic randomness and is not a security-strength statistical experiment.

## 5. Collision boundary

The audit does not search for two distinct free tuples x != y that both satisfy G_r(x)=G_r(y)=0 for the same fixed target C.

Therefore a PASS result establishes neither r=3 collision existence nor non-injectivity. CL-031 remains OPEN; full CL-007 64-round compression injectivity remains OPEN_NOT_PROVEN.


## 6. Executed CI evidence

- Workflow: [Python research test suite #49043850408](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49043850408)
- Executed commit: 6ab9c791bcdb793be6e0e8e90b162017fdd3eb55
- Conclusion: SUCCESS.
- Full unittest discovery: 113 tests in 0.405s, OK.
- Extended 10k audit output:
  - r=1: reconstruction 10,000/10,000; eliminated-tail 10,000/10,000; residual-check 20,000/20,000; PASS.
  - r=2: reconstruction 10,000/10,000; eliminated-tail 10,000/10,000; residual-check 20,000/20,000; PASS.
  - r=3: reconstruction 10,000/10,000; eliminated-tail 10,000/10,000; residual-check 20,000/20,000; PASS.
  - Overall: AUDIT: PASS.
- CPU timing probe build/smoke run #49043850437: SUCCESS; Linux and Windows jobs both passed.
- ISR01 artifact #16645758188 uploaded; 15,753 bytes; GitHub digest sha256:fac28b0409f15738bb72a9135cb32b4978344e5152d7fe962d17f4e12a91e516.

This is a finite deterministic implementation stress run. It is not a universal proof and does not search for two distinct zero-residual tuples for the same target.



## 7. PR and post-merge replication

The same 10,000-per-depth workload was executed on the PR head and on the resulting master:

- PR Python workflow #49044005750: SUCCESS; 113 unittest tests, all PASS; r=1,2,3 each 10k reconstruction, 10k eliminated-tail and 20k residual checks; AUDIT: PASS.
- Post-merge master Python workflow #49044085971: SUCCESS with the same counts and result.
- PR CPU #49044005744 and master CPU #49044086054: both SUCCESS, Linux and Windows/MSVC.
- Master merge commit: 40c30a901a177448a9b78e2db9503090055baa8c.
- Master ISR01 artifact #16645379392; GitHub digest sha256:19ae9bcada0979050612186b01c8bab12a9c2ba1be4a83561468bac0cd7aa178.

This repeated execution confirms that the workflow change is active on master. It remains finite implementation testing, not a proof over all inputs or a collision search.

