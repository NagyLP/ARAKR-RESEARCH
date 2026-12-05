# SHA-02 Source Audit — Bitcoin Core v27.0 Genesis SHA-256d

**Audit ID:** ARAKR-SHA02-BC27-001  
**Classification:** SOURCE_FACT + DERIVATION + EXECUTED_TEST (Python and native Bitcoin Core C++ integration)  
**Pinned repository:** https://github.com/bitcoin/bitcoin  
**Pinned version / commit:** v27.0 / `d82283950f5ff3b2116e705f931c6e89e5fdd0be`  
**Audit date:** 2026-12-05

## 1. Scope and evidence boundary

This audit traces the Bitcoin Core v27.0 Genesis block-header hash path and proof-of-work integer conversion at the exact pinned commit.

Three evidence classes are kept separate:

1. **Source trace:** behavior directly visible in the pinned Bitcoin Core files.
2. **Python reference:** locally executed reconstruction of the serialized 80-byte header, C1 compression state, C2, C3, and displayed Genesis hash.
3. **Native Core primitive validation:** the pinned `src/crypto/sha256.cpp` and `CSHA256` harness executed successfully in GitHub Actions.
4. **Full header integration:** the actual `CBlockHeader` type, `Serialize()/VectorWriter`, `CBlockHeader::GetHash()`, `HashWriter`, and Core `CSHA256` implementation were compiled from the pinned source and executed successfully in GitHub Actions.

The earlier primitive-only harness used a manually serialized 80-byte header. The later full-header harness closes that specific integration gap. The complete Bitcoin Core node is not built, and C1 is still obtained from the separate Python compression reference.

## 2. Source trace

### 2.1 CSHA256 state, padding, and output

- [`src/crypto/sha256.h`, lines 13–27](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/crypto/sha256.h#L13-L27)
- [`src/crypto/sha256.cpp`, lines 697–750](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/crypto/sha256.cpp#L697-L750)

The class stores eight 32-bit chaining words, a 64-byte buffer, and a 64-bit byte counter. Digest length is 32 bytes. `Write()` processes 64-byte blocks and buffers remaining data. `Finalize()` writes the bit length as a big-endian 64-bit value, appends the SHA-256 padding, then emits the eight state words in big-endian order. `Reset()` restores the standard initial state and clears the byte counter.

The source contains both the portable transform and optional CPU-specific paths. The CI harness defines `DISABLE_OPTIMIZED_SHA256` so it builds the portable implementation only.

### 2.2 Double SHA-256 path

- [`src/hash.h`, lines 23–46](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/hash.h#L23-L46)
- [`src/hash.h`, lines 99–145](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/hash.h#L99-L145)

`CHash256::Finalize()` and `HashWriter::GetHash()` both finalize the first SHA-256 digest, reset the context, and hash the 32-byte first digest again. `HashWriter::GetSHA256()` is a single-hash path and is not the block-header double-hash operation.

### 2.3 Header serialization and hash entry point

- [`src/primitives/block.h`, lines 21–55](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/primitives/block.h#L21-L55)
- [`src/primitives/block.cpp`, lines 11–14](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/primitives/block.cpp#L11-L14)
- [`src/serialize.h`, lines 20–75](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/serialize.h#L20-L75)

The header serialization order is:

1. `nVersion`
2. `hashPrevBlock`
3. `hashMerkleRoot`
4. `nTime`
5. `nBits`
6. `nNonce`

Integer serialization uses little-endian helpers. `uint256` fields serialize their stored byte arrays as-is. `CBlockHeader::GetHash()` sends the serialized header through `HashWriter` and its double-SHA256 `GetHash()` path.

### 2.4 uint256 byte order

- [`src/uint256.h`, lines 21–91](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/uint256.h#L21-L91)
- [`src/uint256.h`, lines 106–129](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/uint256.h#L106-L129)
- [`src/uint256.cpp`, lines 11–54](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/uint256.cpp#L11-L54)

`uint256` is a fixed byte array, not a native integer. Serialization writes the internal array directly. `GetHex()` reverses internal byte order for display; `SetHex()` parses the human-facing hexadecimal string into the internal byte representation. A displayed block hash therefore has the opposite byte order to the raw SHA-256 digest.

### 2.5 Proof-of-work integer interpretation

- [`src/arith_uint256.cpp`, lines 225–231](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/arith_uint256.cpp#L225-L231)
- [`src/pow.cpp`, lines 125–141](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/pow.cpp#L125-L141)

`UintToArith256()` loads 32-bit limbs with `ReadLE32()` from the internal `uint256` bytes. `CheckProofOfWork()` validates the compact target and rejects when `UintToArith256(hash) > bnTarget`. The accepting condition is therefore:

\[
\operatorname{UintToArith256}(hash) \leq bnTarget.
\]

This is exact integer arithmetic, not JavaScript IEEE-754 `Number`. JavaScript would require `BigInt` or exact byte-wise comparison.

### 2.6 Mainnet Genesis parameters

- [`src/kernel/chainparams.cpp`, lines 29–67](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/kernel/chainparams.cpp#L29-L67)
- [`src/kernel/chainparams.cpp`, lines 124–126](https://github.com/bitcoin/bitcoin/blob/d82283950f5ff3b2116e705f931c6e89e5fdd0be/src/kernel/chainparams.cpp#L124-L126)

Mainnet Genesis header parameters:
- version: `1`
- time: `1231006505`
- compact target (`nBits`): `0x1d00ffff`
- nonce: `2083236893`
- previous block hash: zero
- displayed merkle root: `4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b`

The source constructs the Genesis block, computes its merkle root, assigns `consensus.hashGenesisBlock = genesis.GetHash()`, and asserts the displayed mainnet Genesis hash and merkle root.

## 3. Serialized 80-byte header

The exact header supplied to the reference implementations is:

```text
0100000000000000000000000000000000000000000000000000000000000000000000003ba3edfd7a7b12b27ac72c3e67768f617fc81bc3888a51323a9fb8aa4b1e5e4a29ab5f49ffff001d1dac2b7c
```

Length: 80 bytes. The merkle root is reversed from its displayed `uint256` hex text to the internal raw bytes used by header serialization.

## 4. Python reference result — locally executed

The Python reference uses a transparent SHA-256 compression function to compute the state after the first 64-byte block (C1). C2 and C3 are computed through Python `hashlib.sha256`.

| Item | Result |
|---|---|
| Header length | 80 bytes |
| C1 midstate | `bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b` |
| C2 first SHA-256 | `af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d` |
| C3 second SHA-256 | `6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000` |
| Displayed Genesis hash | `000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f` |

All four values match the immutable MASTER-R1 reference strings exactly.

Raw C3 is reversed byte-for-byte to form the displayed Genesis hash. Interpreting raw C3 bytes as a little-endian integer yields the same numeric value as interpreting the displayed hash string as a big-endian hexadecimal numeral, consistent with the source `uint256` to `arith_uint256` conversion.

## 5. Status and limitations

- Python reference: **EXECUTED** locally and in GitHub Actions run [#47559516998](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559516998); seven unit tests passed.
- Native Core `CSHA256` C++ harness: **EXECUTED / PASS** in GitHub Actions run [#47559516998](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559516998). The workflow checked out the exact pinned Bitcoin Core commit, compiled `src/crypto/sha256.cpp`, ran the harness, and returned `RESULT=PASS`.
- Full `CBlockHeader::GetHash()` runtime integration: **EXECUTED / PASS** in Actions runs [#47560825243](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243) and [#47560825249](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249). The actual Core header class, serializer, HashWriter and CSHA256 path were used.
- The full integration test serializes the actual CBlockHeader instance through Core `VectorWriter` and `Serialize()`, compares all 80 bytes, calls the pinned `CBlockHeader::GetHash()`, and validates raw C3 and displayed hash.
- No 192-round SHA-02 record is claimed.
- No mining performance benchmark or 99% mining-loss claim is made.
- No independent third-party source audit is claimed.

## 6. Native C++ execution evidence

GitHub Actions run [#47559516998](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559516998) completed successfully. Its `bitcoin-core-cpp` job:
- checked out Bitcoin Core commit `d82283950f5ff3b2116e705f931c6e89e5fdd0be`;
- built the portable standard implementation with `DISABLE_OPTIMIZED_SHA256`;
- invoked `SHA256AutoDetect()`, which runs Bitcoin Core's internal SHA-256 self-test;
- hashed the exact 80-byte serialized Genesis header via Core `CSHA256`;
- checked the first digest C2, second digest C3, displayed Genesis hash, and chunked `Write()` equivalence;
- printed `RESULT=PASS`.

Observed native output:
- C2: `af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d`
- C3: `6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000`
- displayed hash: `000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f`
- chunked C2: identical to one-shot C2.

The harness does not compute C1 using Core's private internal state and does not instantiate the complete `CBlockHeader::GetHash()` serialization class. C1 remains calculated by the Python compression reference.

## 7. Full CBlockHeader integration execution evidence

The actual pinned Core integration was executed in:
- [Dedicated integration run #47560825243](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243) — `cblockheader-integration` SUCCESS.
- [Combined SHA-02 workflow #47560825249](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249) — `bitcoin-core-cpp`, `cblockheader-integration`, and `python-reference` all SUCCESS.
- [Integrated Python suite #47560825167](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825167) — 22 tests passed.

The integration workflow verified the exact Bitcoin Core source commit, compiled `src/crypto/sha256.cpp` and `src/primitives/block.cpp` together with `04_IMPLEMENTATIONS/Cpp/sha02_cblockheader_integration.cpp`, then executed the harness.

Observed output:

```text
serialized_header_bytes=80
SERIALIZED_HEADER=0100000000000000000000000000000000000000000000000000000000000000000000003ba3edfd7a7b12b27ac72c3e67768f617fc81bc3888a51323a9fb8aa4b1e5e4a29ab5f49ffff001d1dac2b7c
C3_RAW=6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000
DISPLAYED_GENESIS_HASH=000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f
RESULT=PASS
```

The run used Linux x86_64 and GCC 15.2.0. The exact serialized header matched the Genesis reference byte-for-byte; raw C3 and displayed hash also matched.

## 8. Remaining work and limitations

1. C1 is still obtained from the Python SHA-256 compression reference, not Core's private state.
2. The complete Bitcoin Core node is not built or executed; the selected pinned translation units and full header hashing/serialization path are.
3. The 192-round SHA-02 archive remains missing.
4. Obtain the independent review requested in [GitHub issue #7](https://github.com/NagyLP/ARAKR-RESEARCH/issues/7).
5. Preserve complete Actions logs and toolchain details with the archived run IDs.


## 9. New instrumented 192-round trace

A new deterministic reference trace is archived under `07_ARCHIVE/SHA-02-R1/`.

The 192 rounds are defined explicitly:
1. First SHA-256, first 64-byte header block: global rounds 0–63; output state C1.
2. First SHA-256, second padded block: global rounds 64–127; output state C2.
3. Second SHA-256, padded C2 digest block: global rounds 128–191; output state C3.

Every row records the round constant K, message schedule word W, T1, T2, and the eight working state words immediately before and after the round. Block metadata records input block, initial state and post-feed-forward state.

Archive files:
- Generator: `04_IMPLEMENTATIONS/Python/sha02_192_round_trace.py`.
- Tests: `05_VALIDATION/test_sha02_192_round_trace.py`.
- Compressed trace: `07_ARCHIVE/SHA-02-R1/SHA02_GENESIS_192_ROUND_TRACE.csv.gz.base64`.
- Metadata: `07_ARCHIVE/SHA-02-R1/SHA02_GENESIS_192_ROUND_TRACE_METADATA.json`.
- Report: `05_VALIDATION/SHA02_192_ROUND_TRACE_REPORT_2026-12-05.md`.

The local seven-test run passed. GitHub Actions is configured to repeat the tests, generate CSV/gzip/metadata, and upload an artifact with 400-day retention. The CI run is pending at this report revision.

**Historical boundary:** this is a new deterministic reconstruction of the 3×64 SHA-256 compression rounds for Genesis. It is not represented as a recovered SHA-02-R8 historical log and does not expose Bitcoin Core's private internal state. The previous historical 192-round record, if distinct, remains unrecovered.
