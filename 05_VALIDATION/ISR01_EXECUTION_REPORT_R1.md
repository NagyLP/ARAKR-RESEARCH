# ISR01 Execution Report — R1

**Date:** 2026-12-07 (Europe/Budapest)  
**Classification:** EXECUTED_TEST / LOCAL + CI  
**Status:** ISR01 local tests PASS; 74-test unittest workflow PASS; explicit scalar-tensor pytest run exposes 1 pre-existing numerical failure

## Scope

This work implements:
- one-round SHA-256 forward and inverse state functions for fixed W and K;
- forward and inverse composition of a fixed 64-round schedule;
- a SHA-256 compression/digest path using the same round implementation;
- ISR01-1.0 Genesis run generation and validation.

## Local test execution

Commands:

    PYTHONPATH=04_IMPLEMENTATIONS/Python python 05_VALIDATION/test_sha256_round_inverse.py
    PYTHONPATH=04_IMPLEMENTATIONS/Python python 05_VALIDATION/test_sha02_isr01_trace.py

Observed results:
- round inversion and selected SHA-256 known-answer/Genesis tests: 9 passed, 0 failed;
- ISR01 schema and integrity tests: 4 passed, 0 failed;
- total: 13 passed, 0 failed.

Coverage includes all 64 K constants, deterministic W values, edge states, 2,048 deterministic random single-round states, both inverse identities, fixed-schedule inversion, a 64-word message schedule, selected known-answer examples, padding-boundary comparisons against hashlib, Genesis C1/C2/C3 and the 3 × 64-round ISR01 run format.

The Python runtime printed an artifact_tool spreadsheet warm-up warning during process startup. It did not affect the test process: both test commands exited with status 0 and all tests passed.

## Proof boundary

The one-round and fixed-schedule 64-round working-state transformations are bijective for fixed W/K. The proof does not establish that the full SHA-256 compression function is bijective in its initial chaining state, because the feed-forward second operand depends on that initial state. CL-007 remains OPEN_NOT_PROVEN.

A generic counterexample demonstrates why the inference is invalid: P(x) = -x is bijective on Z/(2^32)Z, while x + P(x) is the constant zero map. This does not establish non-bijectivity of the specific SHA-256 compression function.

## Trace provenance boundary

The ISR01 run is a new schema-compliant, deterministic Python artifact. It is not a recovered historic R8 record and is not a direct dump of Bitcoin Core's private internal SHA-256 state. The existing pinned Core C1 readback and existing Python/C++ trace comparison remain separate evidence items.

## Review and validation still required

- GitHub Actions Python research workflow on the PR head;
- independent human or external-agent review of the round-inversion proof;
- independent source-level review requested in Issue #7;
- a separate proof or counterexample before accepting CL-007.

No cryptographic weakness, general preimage recovery, security-strength increase, or production readiness is claimed.


## GitHub Actions execution — 2026-12-07

- PR #64 initial PR workflow run `47928776876` failed during module import: `test_scalar_tensor_probe.py` imported NumPy, but the workflow did not install NumPy. The ISR01 test modules themselves all passed in that failed run.
- The follow-up branch push workflow run [#47929012416](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47929012416) installed `numpy==2.3.3` and `pytest==8.4.2`, then passed all **74 tests discovered by unittest**. Its trace-generation and upload steps passed and emitted `compression_count=3`, `round_records=192`, `RESULT=PASS`.
- Uploaded artifact: `isr01-genesis-trace-a315b5ad688db5017ab1c86cea3232376608fc2d`, artifact ID `16107323420`, ZIP size 15,752 bytes, created 2026-12-07 and expires 2027-03-07. The archive contains `input.bin`, three 64-record compression JSONL files, three 64-word schedules, summaries, manifest and integrity metadata.
- `test_scalar_tensor_probe.py` consists of pytest-style functions, not `unittest.TestCase` methods. Thus unittest discovery imported the module but did not execute those function tests.
- PR #64 was merged by the repository owner at `0b9b1568f9bc7fd046d40489c0a2609b61bf4468`. The follow-up dependency/test-discovery correction was PR #66; it was subsequently merged by repository owner NagyLP at `2026-12-07T22:07:06Z` (merge commit `2e64901f185bb6ea024f10278e1ed5dd15c5d7cb`).

## Explicit pytest result and model blocker — 2026-12-07

- Python PR run [#47929456813](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47929456813): the unittest phase passed all **74 tests**. The explicit `python -m pytest -q 05_VALIDATION/test_scalar_tensor_probe.py` phase executed all seven pytest functions and reported **6 passed, 1 failed**.
- The failing test is `test_evolve_field_no_nan_or_inf` with seed 123, 500 steps, dt 0.01, xi 0.5, m2 0.1 and lambda 0.01. The field trajectory becomes non-finite. This is a real test failure, not a skipped test or infrastructure issue.
- Source comparison: `EXTENDED_FIELD_THEORY_SPEC.md` states `□F - V'(F) + ξRF = η`, while the numerical probe advances `F¨ = +V'(F) - ξRF + noise` and its curvature proxy is `R=-F`. With conventional (-+++) signature, homogeneous `□F=-F¨`, suggesting opposite deterministic signs. The spec does not explicitly state the metric signature or fully normalize the coupling; this diagnosis does not authorize an automatic edit to the source equation.
- Terminology: the function `landau_noise()` samples a symmetric Cauchy proxy (α=1, β=0), not the Landau distribution. The discrepancy needs a separate model decision.
- [Issue #67](https://github.com/NagyLP/ARAKR-RESEARCH/issues/67) records the mathematical questions. No scalar-tensor source equation, code, test threshold or output has been altered to force a pass. At the time of this original PR-head result, PR #66 was DRAFT / BLOCKED; it was later merged as a CI/test-discovery correction only. The scalar-tensor probe itself remains blocked pending an authorized model decision and a correctly derived implementation.
- Other PR #66 checks succeeded: SHA-02 Core reference #47929456787, full CBlockHeader integration #47929457015, TupleHash #47929456839 and CPU timing smoke #47929456825. The Python check remains red by design until the numerical issue is resolved.

Independent review of the SHA-256 inverse proof remains pending. CL-007 remains OPEN_NOT_PROVEN.



## Post-merge verification — PR #66 — 2026-12-07

- GitHub PR metadata reports PR #66 merged by repository owner `NagyLP` at `2026-12-07T22:07:06Z`; merge commit `2e64901f185bb6ea024f10278e1ed5dd15c5d7cb`. The assistant did not invoke a merge action, and the precise trigger is not inferred.
- Final PR-head Python run [#47930214472](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930214472) failed at the explicit pytest step; unittest discovery passed, while the scalar-tensor test failed as described above. SHA-02 reference, full CBlockHeader, TupleHash and CPU PR checks succeeded on that head.
- Master push Python run [#47930512450](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512450) reproduces the failure; master CPU smoke [#47930512358](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512358) passed. Thus current master Python CI is **FAILED**, not green.
- Issue #67 has been expanded after direct variation audit: the stated scalar equation differs from the variation of the written action by a factor `1/(8πG)` unless ξ is defined with a different normalization; metric variation must include `(1+ξF²)Gμν` and consistent derivative terms; Λ is absent from the action but present in the field equation; the stated separate Bianchi conservation claim is not established; and `landau_noise()` currently returns a symmetric Cauchy proxy. Metric signature/curvature conventions remain unspecified.
- No scalar-tensor equation, code, or test has been changed. The probe remains blocked pending a model decision and full independent derivation. The ISR01 local 13-test result and the artifact uploaded by run #47929012416 are separate successful evidence; they do not imply all repository CI is passing.


## Post-merge verification — PR #68 — 2026-12-07

- PR #68 added documentation-only synchronization and a NIST FIPS 180-4 publication-status note. It was merged by rebase at 2026-12-07T22:14:07Z; master HEAD after merge: 0d6c9a84d3db949f07f7934fcaea9779b6711f3a.
- PR-head checks on #68: TupleHash #47931647458, SHA-02 Core reference #47931647492, full CBlockHeader integration #47931647481, and CPU smoke #47931647413 SUCCESS. Python run #47931647444 FAILED on the same scalar-tensor test (6 passed / 1 failed).
- Post-merge master Python run [#47931825055](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47931825055) reproduced the failure. The 74 unittest-discovered tests passed; the explicit pytest test_evolve_field_no_nan_or_inf failed because the seeded trajectory contains Inf. The workflow skipped the later ISR01 trace-generation and upload steps.
- Post-merge master CPU smoke [#47931824865](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47931824865) SUCCESS on Linux/GCC and Windows/MSVC.
- Artifact #16107323420 remains the prior successful ISR01 trace bundle generated by run #47929012416; it was not regenerated by the failed post-PR #68 workflow.
- Issue #67 remains OPEN. No scalar-tensor action, equation, implementation, test threshold or output was modified. CL-007 remains OPEN_NOT_PROVEN and independent SHA-256 inverse proof review remains pending.
