# SHA-02 Full CBlockHeader Integration — Test Design R1

**Experiment ID:** ARAKR-SHA02-CORE-002  
**Status before CI:** IMPLEMENTED / AWAITING EXECUTION  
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

A successful CI run would validate this integration path for the specified Genesis object. It would still not produce C1 from Core's private internal SHA-256 state, create the 192-round archive, or constitute independent third-party verification.
