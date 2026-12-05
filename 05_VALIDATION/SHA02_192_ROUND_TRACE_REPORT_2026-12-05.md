# SHA-02 Genesis 192-Round Trace — Execution Report R1

**Experiment ID:** ARAKR-SHA02-GENESIS-192R-R1  
**Date:** 2026-12-05  
**Classification:** EXECUTED_TEST / DETERMINISTIC_REFERENCE_TRACE  
**Status:** Local and GitHub Actions execution PASS; compressed trace committed and CI artifact uploaded.

## Definition of the 192 rounds

The mainnet Genesis header is 80 bytes. SHA-256 padding expands it to two 64-byte compression blocks:
- Block 0: header bytes 0–63; rounds 0–63; output state is C1.
- Block 1: remaining 16 header bytes plus SHA-256 padding and 640-bit message length; rounds 64–127; output state is C2.

The second SHA-256 hashes the 32-byte C2 digest. Its padding is one 64-byte compression block:
- Block 2: C2 bytes plus SHA-256 padding and 256-bit message length; rounds 128–191; output state is C3.

Therefore the trace contains exactly:

[
2 	imes 64 + 1 	imes 64 = 192
]

SHA-256 compression rounds.

## Instrumentation

The Python reference records every round:
- global round and round within the 64-round block;
- SHA pass and block role;
- round constant K;
- message schedule word W;
- T1 and T2;
- eight 32-bit working words before and after the round.

It also records each block's padded input, initial chaining state, and final feed-forward state.

## Local execution

- Runtime: Python 3.13.5.
- Command: `PYTHONPATH=/mnt/data python -m unittest -v test_sha02_192_round_trace`.
- Result: 7 tests passed, 0 failed.
- Generator: `sha02_192_round_trace.py --output-dir /mnt/data/sha02-192-round`.
- Generator result: `RESULT=PASS`.

## Reference values

- C1: `bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b`
- C2: `af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d`
- C3: `6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000`
- Displayed Genesis hash: `000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f`

All match the immutable MASTER-R1 references.

## Deterministic archive checksums

CSV:
- File: `SHA02_GENESIS_192_ROUND_TRACE.csv`
- Rows: 192 data rows + 1 header row.
- Size: 40,155 bytes.
- SHA-256: `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`

Gzip:
- File: `SHA02_GENESIS_192_ROUND_TRACE.csv.gz`
- Size: 8,110 bytes.
- SHA-256: `0684a86e098b7d6ace4f2c070137abd4b8874a3b2972a4c92f0042873b3383cf`

## Evidence boundary

This is a new deterministic instrumented trace, not a recovered historical SHA-02-R8 log. It uses a transparent Python SHA-256 compression implementation and does not read Bitcoin Core's private internal SHA-256 state. The independent native Bitcoin Core CBlockHeader/HashWriter/CSHA256 integration is documented separately. No mining-performance inference is made.

GitHub Actions run [#47561777917](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47561777917) completed successfully for the SHA-02 reference workflow. The workflow includes the `sha02-192-round-trace` job, which runs the seven trace tests, regenerates CSV/gzip/metadata, validates the CSV row count, calculates both checksums, and uploads artifact `SHA02-GENESIS-192-ROUND-R1` with 400-day retention.

The integrated Python test suite also ran as [#47561777889](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47561777889). The trace files are additionally committed in the repository, so the record does not depend solely on the expiring Actions artifact.


## Supplementary canonical JSONL record

The repository now also carries a detailed canonical JSONL encoding of all 192 compression rounds. This is supplementary to the CSV trace/archive and preserves the same round-level fields in a machine-readable record.

- Generator: `04_IMPLEMENTATIONS/Python/sha02_round_trace.py`.
- Tests: `05_VALIDATION/test_sha02_round_trace.py`.
- Archive: `07_ARCHIVE/SHA02_192_ROUND_TRACE_2026-12-05.jsonl`.
- Checksum manifest: `07_ARCHIVE/SHA02_192_ROUND_TRACE_SHA256SUMS.txt`.
- Record count: 192.
- Byte length: 61,666.
- SHA-256: `74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739`.

The test suite checks the three block starting states explicitly: SHA-256 IV for the first block, C1 after the first 64-byte block for the second first-hash block, and SHA-256 IV reset for the second hash. It also checks per-round state continuity and byte-for-byte regeneration of the committed JSONL archive.

The SHA-02 workflow now regenerates both CSV and JSONL records, verifies the CSV gzip against the committed base64 archive, and compares the generated JSONL byte-for-byte with the committed source artifact. This remains author-generated instrumentation plus CI execution evidence, not independent third-party verification.
