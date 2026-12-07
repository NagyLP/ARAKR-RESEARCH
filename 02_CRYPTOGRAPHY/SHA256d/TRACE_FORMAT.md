# ISR01 Trace Format — R1

**Document ID:** ISR01-TRACE-R1  
**Schema version:** ISR01-1.0  
**Status:** SCHEMA IMPLEMENTED; local generation and validation tests pass; GitHub Actions result pending this PR

## 1. Purpose

Define a deterministic, implementation-independent record format for every SHA-256 compression round. The schema keeps input bytes, round working state, feed-forward state, message schedule and file-integrity metadata distinct. The first implementation target is the Bitcoin Genesis 80-byte serialized block header and its SHA-256d computation.

## 2. Run directory

Each run generates:

    run/
    ├── manifest.json
    ├── input.bin
    ├── compression_01.jsonl
    ├── compression_02.jsonl
    ├── compression_03.jsonl
    ├── schedule_01.json
    ├── schedule_02.json
    ├── schedule_03.json
    ├── compression_summaries.json
    └── integrity.json

The three compression operations are:
1. First SHA-256, first 64-byte header block.
2. First SHA-256, second padded 64-byte header block.
3. Second SHA-256, padded block containing the first digest.

Each compression file contains exactly 64 round records. Separate schedule files contain W0 through W63 in order.

## 3. State representation

A state is an ordered array of exactly eight words: [a,b,c,d,e,f,g,h]. Each word is exactly eight lowercase hexadecimal characters. The standard initial state is:

    ["6a09e667","bb67ae85","3c6ef372","a54ff53a",
     "510e527f","9b05688c","1f83d9ab","5be0cd19"]

## 4. Round record

One JSON object per line. Required fields:

    schema_version, run_id, input_id, implementation_id,
    compression_id, round_index, state_before, W, K, T1, T2, state_after

The zero values in examples are schema placeholders, not actual SHA-256 results. Each compression has a unique compression_id. round_index is 0 through 63.

## 5. Compression summary

compression_summaries.json contains one summary per compression. Every summary includes:
- compression_id;
- block_index and hash_stage;
- input_block_hex;
- input_block_length, in bytes;
- initial_chaining_state;
- final_working_state (state S64 before feed-forward);
- feed_forward_input;
- feed_forward_output;
- digest_bytes (the 32-byte output state encoded as big-endian bytes);
- trace_record_count;
- trace_integrity_hash;
- trace_file and schedule_file.

S0 is immediately before round zero. S1 is immediately after round zero. S64 is immediately after round 63. Feed-forward occurs after S64. The feed-forward result must never be labelled S64; it is the next chaining state.

## 6. Message schedule

Each schedule_NN.json record contains exactly 64 32-bit words W0 through W63, with original order preserved. The validator recomputes the schedule from the declared 64-byte block and checks that every per-round W value matches the corresponding schedule word.

## 7. Byte order

Three representations remain distinct:
1. Original serialized input bytes.
2. Big-endian 32-bit SHA-256 words.
3. Human-readable digest representation.

Bitcoin displayed block hashes may use a different byte order from the raw digest byte sequence. No implicit byte reversal is permitted. Every conversion must be explicit and tested.

## 8. Integrity and provenance

The manifest records checksum algorithm, filename, file size, file checksum, implementation version, source revision and instrumentation patch identifier.

The integrity file verifies the data artifacts and the manifest. integrity.json excludes itself from its own file list to avoid a self-referential checksum.

A checksum establishes file integrity relative to the recorded value. It does not establish mathematical correctness, independent provenance or independent review.

## 9. Validation rules

A valid compression trace must satisfy:
- exactly 64 round records, with indices 0 through 63;
- exactly eight 32-bit words in each state;
- exactly one W and K value per round;
- valid 32-bit T1 and T2 values;
- K values equal the SHA-256 round constants in order;
- every round's T1, T2 and state_after recompute from state_before, W and K;
- each state_after equals the next record's state_before;
- the first state_before equals the declared initial chaining state;
- the last state_after equals the declared final working state;
- feed-forward recomputes the declared output state;
- exactly 64 ordered words in the schedule record;
- per-round W values match the separate and recomputed schedule;
- checksums, file sizes and manifest entries validate;
- the run input and each compression block match the pinned Genesis test input and its SHA-256 padding.

For three Genesis compression operations, the expected total is 192 round records, 195 working-state vectors (S0 through S64 for each compression), 192 W values and 192 K references.

## 10. Failure behavior

The validator stops at the first inconsistency and reports compression identifier, round index (or NA for a run-level error), field name, expected value and observed value. It must never silently repair, reorder or normalize an inconsistent trace.

## 11. Implementation and current state

Generator and validator: 04_IMPLEMENTATIONS/Python/sha02_isr01_trace.py. Tests: 05_VALIDATION/test_sha02_isr01_trace.py.

The repository already contains a deterministic 192-record CSV/JSONL trace and a Python/C++ byte-for-byte cross-implementation check. Those artifacts use their earlier formats. ISR01-1.0 generates an additional run directory; it does not relabel or overwrite the older archive.

The older archive is an author-generated deterministic trace, not recovered historical R8 provenance and not a trace read directly from Bitcoin Core's internal state. The Core-internal C1 readback is documented separately in 05_VALIDATION/SHA02_CORE_C1_MIDSTATE_EXECUTION_REPORT_R1.md.

Local test result: 4 tests passed. GitHub Actions validation is pending this PR.

**Current result:** SCHEMA IMPLEMENTED; LOCAL TESTS PASS; CI AND INDEPENDENT REVIEW PENDING.
