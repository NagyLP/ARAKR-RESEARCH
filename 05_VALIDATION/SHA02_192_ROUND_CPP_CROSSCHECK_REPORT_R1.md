# SHA-02 192-Round Cross-Implementation Check — R1

**Experiment ID:** ARAKR-SHA02-GENESIS-192R-CPP-001  
**Status:** IMPLEMENTED; local check PASS; GitHub Actions cross-check PASS (run #47564120245)  
**Python reference:** `04_IMPLEMENTATIONS/Python/sha02_192_round_trace.py`  
**C++ implementation:** `04_IMPLEMENTATIONS/Cpp/sha02_192_round_trace.cpp`

## Objective

Provide a separate C++ implementation of the SHA-256 compression trace and compare all 192 round records against the Python reference CSV byte-for-byte.

This is a cross-implementation check, not an external third-party audit.

## Trace structure

1. First SHA-256, first 64-byte header block: rounds 0–63, output C1.
2. First SHA-256, second padded block: rounds 64–127, output C2.
3. Second SHA-256, padded digest block: rounds 128–191, output C3.

Both implementations record:
- global round and within-block round;
- SHA pass, block role, and block index;
- K, W, T1, and T2;
- eight 32-bit working words before and after each round.

Both also check C1, C2, C3 and the displayed Genesis hash against the immutable MASTER-R1 values.

## Defect found in first GitHub revision

The first uploaded C++ revision contained only three zero bytes between the 32-byte previous-block hash and the Genesis merkle-root bytes, shifting the merkle-root byte sequence by one position. The `std::array<uint8_t, 80>` initializer silently zero-filled the missing final element, so the array still had 80 bytes but represented an incorrect header.

The corrected header now contains the complete 32-byte zero previous-block hash before the merkle-root bytes. The program also prints computed C1/C2/C3/display values before failing a reference check, making future input mismatches diagnosable.

The first GitHub Actions run failed before CSV comparison because the C++ implementation's immutable Genesis reference check detected this malformed header. This failure is retained, not erased.

## Local execution after correcting the header

A local C++20 build of the corrected implementation completed. It generated a CSV that was compared with the Python trace using `cmp`; the comparison exited successfully:

```text
CROSS_IMPLEMENTATION=PASS
```

Local test environment: GCC C++20 toolchain in the assistant's Linux execution container. This local result is not a substitute for the GitHub Actions result against the exact repository blob.

## GitHub CI acceptance

The active workflow's `sha02-192-round-cpp-crosscheck` job:
1. generates the Python reference CSV;
2. compiles the committed C++ source with `g++ -std=c++20 -O2 -Wall -Wextra -Wpedantic`;
3. generates the C++ CSV;
4. compares both files byte-for-byte using `cmp`;
5. calculates both checksums;
6. emits `CROSS_IMPLEMENTATION=PASS` and uploads the C++ trace artifact.

The GitHub result remains pending until the corrected branch's Actions log confirms the job succeeds.

## Independence boundary

The C++ code is a separately written implementation of SHA-256 padding, message scheduling, compression rounds and trace serialization. It shares the public FIPS 180-4 constants and the pinned Genesis reference data with Python. This is a second implementation check, not an independent external reviewer, formal proof, or third-party source audit.


## GitHub Actions cross-implementation execution — confirmed

- Workflow run: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47564120245 — SUCCESS.
- Job: `sha02-192-round-cpp-crosscheck`; job ID `145811887433`; conclusion SUCCESS.
- Runner: Ubuntu 26.04.1, GitHub-hosted runner.
- Python: CPython 3.13.18.
- C++ compilation: `g++ -std=c++20 -O2 -Wall -Wextra -Wpedantic`.
- Both generators reported `total_rounds=192` and matching C1, C2, C3 and displayed Genesis hash.
- The C++ program reported `RESULT=PASS`.
- The byte-for-byte `cmp` command completed successfully and emitted `CROSS_IMPLEMENTATION=PASS`.
- Python CSV SHA-256: `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`.
- C++ CSV SHA-256: `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`.
- Artifact: `SHA02-GENESIS-192-ROUND-CPP-CROSSCHECK`, artifact ID `15951490426`, size 9,224 bytes.
- Artifact ZIP SHA-256: `d1e4469d11909e4b05555c05c3973c615ad73a837a6bb2e5ce4816fd4e70a398`.
- The workflow requested 400-day retention, but repository policy capped actual retention at 90 days. The durable CSV archive remains committed in the repository.

## Evidence boundary

This establishes a successful cross-implementation execution between the Python and C++ trace generators on GitHub Actions. It does not constitute a third-party cryptographic audit, formal proof, or independent reviewer sign-off.


## Repeat validation on the updated PR head

- PR #21 head workflow run: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47564294529 — SUCCESS.
- The five jobs `python-reference`, `bitcoin-core-cpp`, `cblockheader-integration`, `sha02-192-round-trace`, and `sha02-192-round-cpp-crosscheck` all completed successfully.
- C++ cross-check job ID: `145812431598`.
- Its final steps completed, including byte-for-byte `cmp` and artifact upload.
- The exact SHA-256 equality and `CROSS_IMPLEMENTATION=PASS` were already confirmed in the earlier run #47564120245 job log; run #47564294529 confirms the same job passed again on the updated PR head.
