# SHA-02 Native Bitcoin Core C++ Execution Report — 2026-12-05

## Execution record

- **Experiment ID:** ARAKR-SHA02-CORE-001
- **Claim type:** EXECUTED_TEST
- **Status:** SUCCESS — native Core `CSHA256` harness compiled and executed.
- **GitHub Actions run:** [#47559516998](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559516998)
- **Workflow:** `SHA-02 Bitcoin Core v27 reference`
- **Branch run commit:** `db199cb6ec793e5c9453ae4430f26b73dbbb0daf`
- **Pinned Bitcoin Core source:** `d82283950f5ff3b2116e705f931c6e89e5fdd0be`
- **Core source checkout:** passed exact commit comparison.
- **Core implementation:** `standard` portable transform; build defines `DISABLE_OPTIMIZED_SHA256`.
- **C++ harness:** `04_IMPLEMENTATIONS/Cpp/sha02_genesis.cpp`
- **Workflow:** `.github/workflows/sha02-bitcoin-core-reference.yml`

## Executed sequence

1. Checkout ARAKR repository.
2. Checkout Bitcoin Core repository at the exact pinned commit.
3. Compare `git rev-parse HEAD` against the pinned commit string.
4. Compile Bitcoin Core `src/crypto/sha256.cpp` together with the ARAKR harness.
5. Call `SHA256AutoDetect()`, which invokes Bitcoin Core's internal SHA-256 `SelfTest()`.
6. Hash the exact 80-byte serialized Genesis header via Core `CSHA256`.
7. Hash the first 32-byte digest again through a fresh Core `CSHA256` instance.
8. Compare C2, C3 and displayed hash against the immutable MASTER-R1 values.
9. Compare one-shot `Write()` against four chunked `Write()` calls.

## Observed native output

```text
implementation=standard
header_bytes=80
C2=af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d
C3=6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000
DISPLAYED_GENESIS_HASH=000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f
streaming_c2=af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d
RESULT=PASS
```

All native output values match the immutable reference values. The chunked and one-shot first digest match exactly.

## Companion Python job

The same workflow's `python-reference` job completed successfully:
- 7 tests passed.
- C1 Python compression state matched MASTER-R1.
- C2 and C3 from Python `hashlib` matched MASTER-R1.
- displayed hash byte reversal and little-endian integer interpretation passed.

## What this proves

- The pinned Bitcoin Core v27.0 `CSHA256` implementation, built in its portable standard mode, correctly computed the first and second SHA-256 digests for the supplied 80-byte Genesis header.
- The raw C3 digest and displayed Genesis hash byte-order conversion matched the expected values.
- The public `Write()` API produced the same first digest under the tested chunk boundaries.
- The exact external source commit was checked by the workflow before compilation.

## What this does not prove

- It does not execute the full Bitcoin Core `CBlockHeader::GetHash()` object and `HashWriter` serialization stack. The harness supplies a manually serialized 80-byte header whose field layout is audited separately against pinned source.
- It does not obtain C1 from Core's private internal SHA-256 chaining state; C1 remains from the transparent Python compression reference.
- It does not create or validate the missing 192-round SHA-02 archive.
- It is not independent third-party verification.
- It is not a benchmark and makes no mining-performance claim.

## Follow-up

1. Add a full-source integration test for `CBlockHeader::GetHash()` if the complete Core build dependencies can be pinned reliably.
2. Recover the 192-round historical record from source evidence or a new, explicitly specified instrumentation protocol.
3. Obtain an independent review under GitHub issue #7.
