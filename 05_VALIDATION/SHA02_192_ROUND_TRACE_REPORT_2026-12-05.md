# SHA-02 Genesis — 192 Compression-Round Trace

**Experiment ID:** ARAKR-SHA02-ROUNDTRACE-001  
**Date:** 2026-12-05  
**Classification:** New reproducible execution trace; not historical-log recovery or independent third-party verification  
**Upstream reference:** Bitcoin Core v27.0, commit `d82283950f5ff3b2116e705f931c6e89e5fdd0be`

## Scope

| Trace block | Hash stage | Input | Rounds |
|---:|---|---|---:|
| 0 | First SHA-256 | Header bytes 0–63 | 64 |
| 1 | First SHA-256 | Header bytes 64–79 plus padding for an 80-byte message | 64 |
| 2 | Second SHA-256 | C2 plus padding for a 32-byte message | 64 |
| | **Total** | | **192** |

## Trace row schema

Each compact JSONL row stores `hash_stage`, `block_index`, `round_index`, `state_before`, `message_schedule_word` (W[t]), `round_constant` (K[t]), `t1`, `t2`, and `state_after`. State strings contain A–H as eight consecutive 32-bit lowercase hexadecimal words. Keys are sorted; each record ends with LF.

## Exact compression block inputs

Header (80 bytes):

```text
0100000000000000000000000000000000000000000000000000000000000000000000003ba3edfd7a7b12b27ac72c3e67768f617fc81bc3888a51323a9fb8aa4b1e5e4a29ab5f49ffff001d1dac2b7c
```

Block 0:

```text
0100000000000000000000000000000000000000000000000000000000000000000000003ba3edfd7a7b12b27ac72c3e67768f617fc81bc3888a51323a9fb8aa
```

Block 1 (80-byte message tail, 0x80, 39 zero bytes, 640-bit length):

```text
4b1e5e4a29ab5f49ffff001d1dac2b7c800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000280
```

Block 2 (C2, 0x80, 23 zero bytes, 256-bit length):

```text
af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d80000000000000000000000000000000000000000000000000000000000000100
```

## Chaining-state checkpoints

| Checkpoint | Value |
|---|---|
| Initial SHA-256 IV | `6a09e667bb67ae853c6ef372a54ff53a510e527f9b05688c1f83d9ab5be0cd19` |
| After block 0 feed-forward (C1) | `bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b` |
| After block 1 feed-forward (C2) | `af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d` |
| After block 2 feed-forward (C3) | `6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000` |
| Displayed Genesis hash | `000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f` |

## Validation protocol

The generator records every 64-round block, applies feed-forward, compares C1/C2/C3 with MASTER-R1, and cross-checks C2/C3 using Python `hashlib.sha256`. Tests check record cardinality, grouping, ordering, state continuity, padding lengths, checkpoints, canonical JSONL size/checksum, and byte-for-byte regeneration of the archive.

## Archive artifact

- Trace: `07_ARCHIVE/SHA02_192_ROUND_TRACE_2026-12-05.jsonl`
- Byte length: 61,666
- SHA-256: `74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739`
- Implementation: `04_IMPLEMENTATIONS/Python/sha02_round_trace.py`
- Tests: `05_VALIDATION/test_sha02_round_trace.py`

## Limitations

This is a new Python trace for the pinned Genesis input. It is not a recovered historical run, not a per-round trace from Bitcoin Core's own internals, and not independent third-party verification. It does not alter MASTER-R1 reference constants. The Python implementation is research instrumentation, not constant-time or production cryptography.


## Execution record — GitHub Actions

**Status:** EXECUTED_TEST  
**Workflow run:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47561716037  
**Run ID:** `47561716037`  
**Job:** `python-tests` — SUCCESS  
**Command:** `python -m unittest discover -s 05_VALIDATION -p "test_*.py" -v`  
**Runner:** GitHub-hosted Ubuntu runner  
**Python setup:** 3.13 (pinned by `.github/workflows/python-research-tests.yml`)  
**Observed result:** `Ran 30 tests`; `OK`.

The eight SHA-02 trace tests include:
- all 192 round records and 3 × 64 grouping;
- per-round state continuity;
- C1/C2/C3 and displayed Genesis hash checks;
- C2/C3 cross-checks against `hashlib`;
- block lengths and padding bit-length fields;
- canonical JSONL size and SHA-256;
- byte-for-byte regeneration of the committed archive;
- end-to-end CLI regeneration into a temporary file.

The Actions log is the execution evidence. The test suite does not constitute an independent third-party review.
