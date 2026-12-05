# GI Synthetic Recurrence Test Report — 2026-12-05

## Execution record

- **Experiment ID:** ARAKR-GI-DYN-001
- **Execution date:** 2026-12-05
- **Status:** EXECUTED — local synthetic tests passed
- **Claim type:** EXECUTED_TEST (synthetic algebraic probe)
- **Runtime:** Python 3.13.5, GCC 14.2.0
- **Platform:** Linux 6.18.64 x86_64, glibc 2.41
- **Command:** `python -m unittest -v`
- **Tests:** 5 passed, 0 failed
- **Dependencies:** Python standard library only

## Source-of-test provenance

The implementation and test files were fetched from the GitHub branch `research/gi-stability-audit-r1` and materialized locally. Their Git blob SHA-1 identifiers were checked with `git hash-object` and matched the GitHub-returned blob identifiers:

| File | Git blob SHA |
|---|---|
| `04_IMPLEMENTATIONS/Python/gi_recurrence_probe.py` | `9b12f3613daba8d2ba4544243ca2530272633c5a` |
| `05_VALIDATION/test_gi_recurrence_probe.py` | `c011a33e044a45e218731be09495665936630391` |

## Tested properties

1. Isolated E branch converges to a constant exogenous target for epsilon1 in {0.1, 0.5, 1.0, 1.9}.
2. At epsilon1 = 2, the E-branch error magnitude does not decay.
3. A constant positive R_macro input produces linear growth in the isolated I recurrence.
4. A constant positive Luck*H9 product produces linear growth in the isolated D recurrence.
5. Zero driving input leaves the isolated I and D branches unchanged.

## Interpretation

The tests match the conditional algebraic results documented in `GI_STABILITY_PRELIMINARY_AUDIT_R1.md`. They do not execute a fully coupled GI model because the complete definitions and dependencies of gamma(t), H9, Luck, and O(t) are not available in the handover transcription.

## Limitations

- Synthetic inputs are fixed by the test and are not empirical observations.
- No parameter estimation was attempted.
- No full-system Jacobian or eigenvalue calculation was performed.
- No boundedness or stability proof for the coupled system is claimed.
- No independent reviewer or independent codebase reproduced these tests.

## Archive references

- Analysis: `01_GI_MATHEMATICS/GI_STABILITY_PRELIMINARY_AUDIT_R1.md`
- Probe: `04_IMPLEMENTATIONS/Python/gi_recurrence_probe.py`
- Tests: `05_VALIDATION/test_gi_recurrence_probe.py`
