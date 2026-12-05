# SHA-02 Full CBlockHeader Integration — Test Design R1

**Experiment ID:** ARAKR-SHA02-CORE-002  
**Status:** EXECUTED / PASS — GitHub Actions  
**Upstream:** Bitcoin Core v27.0, commit `d82283950f5ff3b2116e705f931c6e89e5fdd0be`

## Objective

Close a remaining gap in ARAKR-SHA02-CORE-001. The earlier native harness compiled and executed Bitcoin Core's `CSHA256` primitive, but supplied a manually serialized 80-byte header. This test instead instantiates the actual `CBlockHeader` type, invokes the pinned `CBlockHeader::GetHash()` implementation from `src/primitives/block.cpp`, and invokes Bitcoin Core's actual serialization machinery.

## Source path under test

- `src/primitives/block.h`: actual `CBlockHeader` fields and `SERIALIZE_METHODS` definition.
- `src/primitives/block.cpp`: actual `CBlockHeader::GetHash() const { return (HashWriter{} << *this).GetHash(); }`.
- `src/hash.h`: `HashWriter` and double-SHA256 finalization.
- `src/serialize.h`: low-level integer serialization and `READWRITE` machinery.
- `src/uint256.h`: opaque 256-bit fields and raw-byte serialization.
- `src/crypto/sha256.cpp`: actual `CSHA256` implementation.

All source files are obtained from the exact pinned Bitcoin Core commit by GitHub Actions.

## Test procedure

1. Checkout exact Bitcoin Core commit and verify `git rev-parse HEAD`.
2. Construct a `CBlockHeader` object with the mainnet Genesis fields:
   - nVersion = 1
   - hashPrevBlock = zero
   - hashMerkleRoot = raw internal bytes copied from the 80-byte Genesis header reference
   - nTime = 1231006505
   - nBits = 0x1d00ffff
   - nNonce = 2083236893
3. Serialize the object through Core's `VectorWriter` and `Serialize()`.
4. Compare the resulting 80 bytes byte-for-byte against the pinned reference buffer.
5. Call the actual `CBlockHeader::GetHash()` implementation from `src/primitives/block.cpp`.
6. Compare raw C3 and reversed displayed Genesis hash to the immutable MASTER-R1 reference values.

## Expected result

- Serialized byte length: 80.
- Serialized bytes identical to the expected Genesis header.
- Raw C3: `6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000`.
- Displayed Genesis hash: `000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f`.

## Scope and caution

This test is intended to execute the real header type, serializer, HashWriter path and CSHA256 primitive, not a byte-buffer replica. The CI compiler/linker uses function-section garbage collection to avoid linking unrelated block string-formatting functionality from the same translation unit; the hash method itself is compiled from the pinned source file.

## Execution evidence — 2026-12-05

**Result: PASS.** The harness was compiled and executed from the pull request workflow.

- Dedicated integration run: [GitHub Actions #47560825243](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243) — job `cblockheader-integration` SUCCESS.
- Combined SHA-02 workflow: [GitHub Actions #47560825249](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249) — jobs `bitcoin-core-cpp`, `cblockheader-integration`, and `python-reference` all SUCCESS.
- Integrated Python suite: [GitHub Actions #47560825167](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825167) — 22 tests passed.
- Pinned source commit verified: `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.
- Runner: Linux x86_64.
- Compiler: GCC 15.2.0.

Observed output from the actual CBlockHeader integration:

```text
serialized_header_bytes=80
SERIALIZED_HEADER=0100000000000000000000000000000000000000000000000000000000000000000000003ba3edfd7a7b12b27ac72c3e67768f617fc81bc3888a51323a9fb8aa4b1e5e4a29ab5f49ffff001d1dac2b7c
C3_RAW=6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000
DISPLAYED_GENESIS_HASH=000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f
RESULT=PASS
```

The exact byte serialization matched the immutable 80-byte header reference. The raw C3 and displayed Genesis hash matched MASTER-R1.

## Remaining limits

- C1 (the SHA-256 chaining state after the first 64-byte block) is still computed by the Python compression reference; this integration does not expose Core's private internal state.
- The complete Bitcoin Core node is not built or run; the selected pinned source translation units and the actual `CBlockHeader::GetHash()` path are compiled and executed.
- The 192-round historical archive is not present.
- No independent third-party implementation or reviewer has verified the full chain.
- No performance benchmark or mining-performance claim is made.
