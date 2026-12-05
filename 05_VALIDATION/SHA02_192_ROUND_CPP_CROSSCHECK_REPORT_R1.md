# SHA-02 192-Round Cross-Implementation Check — R1

**Experiment ID:** ARAKR-SHA02-GENESIS-192R-CPP-001  
**Status at authoring:** IMPLEMENTED / AWAITING CI EXECUTION  
**Python reference:** `04_IMPLEMENTATIONS/Python/sha02_192_round_trace.py`  
**C++ implementation:** `04_IMPLEMENTATIONS/Cpp/sha02_192_round_trace.cpp`

## Objective

Provide a second implementation of the SHA-256 compression trace in C++ and compare its complete 192-row CSV byte-for-byte with the Python reference trace.

This is a cross-implementation check, not an external third-party audit.

## Scope

The trace covers:
1. First SHA-256, first 64-byte header block: rounds 0–63, output C1.
2. First SHA-256, second padded block: rounds 64–127, output C2.
3. Second SHA-256, padded digest block: rounds 128–191, output C3.

Both implementations record:
- global round and within-block round;
- SHA pass, block role, and block index;
- K, W, T1, and T2;
- eight 32-bit working words before and after each round.

Both also check C1, C2, C3 and the displayed Genesis hash against the immutable MASTER-R1 values.

## Reproduction command

```bash
g++ -std=c++20 -O2 -Wall -Wextra -Wpedantic \
  04_IMPLEMENTATIONS/Cpp/sha02_192_round_trace.cpp \
  -o build/sha02_192_round_trace_cpp

./build/sha02_192_round_trace_cpp build/cpp-trace.csv

PYTHONPATH=04_IMPLEMENTATIONS/Python \
  python 04_IMPLEMENTATIONS/Python/sha02_192_round_trace.py \
  --output-dir build/python-trace

cmp build/python-trace/SHA02_GENESIS_192_ROUND_TRACE.csv build/cpp-trace.csv
```

## Acceptance criteria

- Both implementations produce exactly 192 round rows.
- Both produce the MASTER-R1 C1/C2/C3/display-hash values.
- The generated CSV files are byte-for-byte identical.
- The comparison command exits with code 0.
- The CI log contains `CROSS_IMPLEMENTATION=PASS`.

## Independence boundary

The C++ implementation is a separately written implementation of the SHA-256 compression equations and round trace, with its own message padding, schedule, and working-state update. It shares the public FIPS 180-4 constants and the pinned Genesis reference data with the Python reference. This does not constitute a third-party reviewer or an independent source-code audit.

## Current evidence

The C++ implementation and workflow job are present in this branch. CI execution and cross-file comparison remain pending until the workflow run completes.
