# CL-007 64-Round Global Two-State Query — Preregistration R1

**Record ID:** ARAKR-CL007-64R-GLOBAL-INJECTIVITY-PREREG-R1  
**Authorization:** Kapitány, explicit continuation approval, 2026-12-13 (Europe/Budapest)  
**Status before execution:** PREREGISTERED / NOT_YET_EXECUTED  
**Scope:** 64 SHA-256 working-state rounds; fixed complete padded-`abc` message schedule and standard SHA-256 K constants; free-start 256-bit chaining state; exact 32-bit modular semantics.

## 1. Exact question

For the fixed full 64-word schedule W returned by `abc_schedule()` and standard SHA-256 round constants K, is the free-start compression map

`C64(H;W) = H + P64(H;W) mod 2^32`

injective over all H in (Z/2^32Z)^8?

This is one fixed schedule only. It is not a universal proof over all message schedules, not a message search, not SHA-256d injectivity and not an arbitrary message/digest preimage experiment.

## 2. Complete two-state encoding

The query uses 16 unconstrained 32-bit variables: an arbitrary state H1 and an arbitrary difference Delta. Thus the symbolic input width is 512 bits. H2 is constructed coordinate-wise as H1+Delta modulo 2^32. The only constraint on Delta is Delta != 0.

The exact QF_BV collision equation is:

`P64(H1 + Delta; W) - P64(H1; W) = -Delta (mod 2^32)`

Since `C64(H)=H+P64(H)`, this equation is equivalent to `C64(H1)=C64(H2)`. Every ordered pair of distinct states is represented exactly once by (H1,Delta), so this is a global two-state collision query for the one frozen schedule. No T3, T1, T2 or r<=3 restriction is used.

## 3. Frozen execution configuration

- Solver: pinned `z3-solver==5.5.0.0`, engine expected to report Z3 5.5.0.
- CI interpreter: CPython 3.13 on GitHub Actions Ubuntu.
- Round count: exactly 64.
- Schedule: all 64 words produced by the canonical `abc_schedule()` from the padded single-block message `abc`.
- Constants: the repository's standard 64-word SHA-256 K tuple.
- Solver timeout: 60,000 ms for the complete two-state query.
- No random seed or heuristic is added beyond the pinned Z3 default configuration; any future solver-option change requires a new record/version.
- Exact command: `PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_64r_injectivity_demo.py --timeout-ms 60000 --output-dir build/cl007-64r-injectivity --source-revision "$GITHUB_SHA"`.
- The exact SMT-LIB formula, JSON result, manifest, source commit, solver version, platform, elapsed time and artifact SHA-256 must be preserved.

## 4. Acceptance criteria

**SAT / collision witness:** report `COLLISION_FOUND` only if:
1. Delta is nonzero and H1 != H2.
2. The eight Python reference outputs `compress_r(H1,W,64)` and `compress_r(H2,W,64)` match word-for-word.
3. A separate forward implementation through `sha256_round_inverse.forward_round` matches both outputs.
4. The exact Z3 BitVec forward model matches both outputs.
5. The archived SMT-LIB and JSON records include the states, Delta, common output and formula SHA-256.

**UNSAT / injectivity for this schedule:** report `INJECTIVE_FOR_FIXED_SCHEDULE` only when the complete two-state formula returns UNSAT. Because H1 and all nonzero Delta values are unconstrained across the complete 512-bit input space, this excludes every distinct-state pair for this fixed schedule, conditional on correctness of the SHA-256 model and Z3 result. It does not prove injectivity for any other schedule.

**UNKNOWN / timeout:** preserve `UNKNOWN` and the solver reason. This is INCONCLUSIVE. It establishes neither injectivity nor non-injectivity.

**Technical failure:** failed recompression, invalid formula, missing dependency or artefact-integrity mismatch is a technical failure and not a cryptographic result.

## 5. Prohibited inferences

- Do not generalize a fixed-`abc` schedule result to all 64-round SHA-256 schedules.
- Do not infer the result from T1–T5 or the r=1/r=2/r=3 experiments; this query uses the full unconstrained pair domain.
- Do not convert UNKNOWN to UNSAT.
- Do not interpret a free-start compression collision as a SHA-256 message/digest collision, SHA-256d collision, Bitcoin transaction collision, ECDLP result or private-key recovery.
- Do not claim a practical attack or security break from a fixed-schedule solver result.

## 6. Status and follow-up

This is a single bounded solver query. If it returns UNKNOWN, subsequent work must change one documented factor at a time (timeout, solver strategy or encoding), preserving the original formula and run. Such runs are separate experiments. CL-007 remains OPEN_NOT_PROVEN unless an appropriately scoped proof and independent review are completed.
