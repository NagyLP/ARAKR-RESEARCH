# ISR01 Execution Report — R1

**Date:** 2026-12-07 (Europe/Budapest)  
**Classification:** EXECUTED_TEST / LOCAL + CI  
**Status:** Local tests PASS; 74-test GitHub Actions unittest suite PASS; pytest-style scalar tests added to follow-up CI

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
- `test_scalar_tensor_probe.py` consists of pytest-style functions, not `unittest.TestCase` methods. Thus, although unittest discovery imported the module successfully after NumPy installation, it did not execute those function tests. The follow-up CI branch adds `python -m pytest -q 05_VALIDATION/test_scalar_tensor_probe.py`; this is intentionally a separate CI gate until the new workflow run completes.
- PR #64 was merged by the repository owner at `0b9b1568f9bc7fd046d40489c0a2609b61bf4468`. The follow-up dependency/test-discovery correction is maintained as a separate review change.
