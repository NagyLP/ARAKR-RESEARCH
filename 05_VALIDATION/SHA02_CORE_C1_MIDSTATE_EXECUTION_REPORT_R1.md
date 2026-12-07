# SHA-02 Bitcoin Core Internal C1 Midstate Verification — R1

**Experiment ID:** ARAKR-SHA02-CORE-C1-R1  
**Date:** 2026-12-07  
**Pinned upstream:** Bitcoin Core v27.0, `d82283950f5ff3b2116e705f931c6e89e5fdd0be`  
**Classification:** EXECUTED_TEST / CI_PASS (dedicated C1 workflow run #14)  
**Scope:** Test-only observability of the internal chaining state after the first 64-byte Genesis header block.

## Objective

The SHA-02 reference and 192-round trace already calculate C1. The prior native Core harnesses verified the final C2/C3 and the full `CBlockHeader::GetHash()` + Proof-of-Work path, but did not expose Core's private SHA-256 chaining state after the first 64-byte block.

This test closes that specific evidence gap without changing the Bitcoin Core production source or any ARAKR runtime code.

## Method

The workflow checks out the exact pinned Bitcoin Core commit, then applies the reviewable patch `05_VALIDATION/apply_sha02_core_midstate_overlay.py` only inside the ephemeral CI checkout.

The patch adds a public `ExportMidstateForTest()` method to `CSHA256` only when `ARAKR_SHA256_TEST_ACCESSOR` is defined. The test binary is built with that macro. The method exports the eight internal 32-bit chaining words in SHA-256 big-endian digest order and asserts that the input length is a positive whole number of 64-byte blocks.

The test passes exactly the first 64 bytes of the canonical Genesis header to Core's actual `CSHA256::Write()`, exports the chaining state before finalization/padding, and compares it to immutable MASTER-R1 C1. It repeats the same block as 13-byte + 51-byte writes to exercise Core's buffered-write path.

No test-only accessor is present in ordinary builds, no upstream file is committed back to Bitcoin Core, and the test harness does not replace Core's compression function.

## Acceptance checks

| Check | Expected |
|---|---|
| Upstream source checkout | Exact pinned commit |
| Core `CSHA256::Write()` input | First 64 bytes of the Genesis header |
| Export timing | Before SHA-256 finalization/padding |
| C1 value | `bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b` |
| Segmented write | Same state as one-shot 64-byte write |
| Production boundary | Macro-gated accessor exists only in isolated test build |

## Execution record — CI PASS

- Dedicated workflow: [run #14](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47725518058).
- Exact upstream commit verification: PASS.
- Exact-anchor test-only overlay: PASS.
- GCC 15.2.0 build of pinned `src/crypto/sha256.cpp` and the C1 harness: PASS.
- Runtime C1 readback and buffered-write consistency: PASS.
- Runner: Ubuntu 26.04, Linux x86_64.
- CI output:

```text
CORE_C1_ONE_SHOT=bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b
PASS: Core CSHA256 internal chaining state after Genesis header block 0 equals C1
CORE_C1_CHUNKED=bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b
PASS: Core CSHA256 buffered and one-shot full-block writes produce identical midstates
PINNED_GENESIS_BLOCK_BYTES=64
RESULT=PASS
```

The first corrected-overlay workflow attempt reached runtime but exposed a test-fixture error: the fixture provided 60 explicit bytes and C++ zero-initialized four remaining array bytes. The harness was corrected to use the canonical 80-byte Genesis header array from the existing full-header integration. That failed attempt is retained as a failed iteration and is not counted as evidence.

The earlier raw patch-overlay attempt also failed before compilation; it was replaced with the exact-anchor script. The passing run above uses the corrected script and corrected 80-byte fixture.

## Interpretation and limitations

A pass demonstrates that the pinned Bitcoin Core `CSHA256` implementation's internal chaining state after processing Genesis header bytes 0–63 equals the recorded C1. This is stronger evidence than comparing C1 only to the ARAKR Python compression reference.

It does not recover the separate historical R8 record, independently audit every SHA-256 source line, build a complete Bitcoin Core node, or replace an external reviewer. The deterministic CSV/JSONL 192-round record remains an ARAKR-generated trace; it is not represented as a recovered historic log.

The accessor patch is test-only instrumentation. It is not a Bitcoin Core API and must not be used in a production build.

## Reproduction

The dedicated GitHub Actions workflow is `.github/workflows/sha02-core-midstate.yml`. It verifies the upstream commit, applies a deterministic exact-anchor Python overlay to an ephemeral checkout, compiles the pinned Core `sha256.cpp` with the test-only macro, and executes the C++ test harness. The overlay aborts unless each expected upstream source anchor is present exactly once.


## Failed initial attempt and correction — 2026-12-07

The first runtime attempt returned `0eeae40fad8a06860422b1a5ccc2d0535e892b037badb3f4f5e70536a57b5346`, not C1. Investigation found the test fixture supplied only 60 explicit bytes to a 64-byte `std::array`; C++ value-initialized the remaining four bytes to zero. This was a test-fixture error, not a Core result. The harness now uses the same canonical **80-byte Genesis header array** as the already-merged CBlockHeader/PoW integration and explicitly passes its first 64 bytes. Dedicated workflow run #14 subsequently demonstrated the corrected C1 value exactly; this report is now classified EXECUTED_TEST / CI_PASS.
