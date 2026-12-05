# SHA-02 Native Proof-of-Work Runtime Execution Report — 2026-12-05

**Audit ID:** ARAKR-SHA02-POW-EXEC-001  
**Classification:** EXECUTED_TEST / CI_PASS  
**Status:** PASS — pinned Bitcoin Core `CheckProofOfWork()` and compact-target path executed natively  
**Pull request:** #45 — https://github.com/NagyLP/ARAKR-RESEARCH/pull/45  
**Pinned upstream:** Bitcoin Core v27.0, commit `d82283950f5ff3b2116e705f931c6e89e5fdd0be`  
**Toolchain:** GitHub Actions Ubuntu 26.04 x86_64; GCC 15.2.0; C++20

## 1. Objective

Execute the Proof-of-Work acceptance predicate and compact-target boundary logic from the pinned Bitcoin Core source, extending the previously successful native `CBlockHeader::GetHash()` integration.

The harness now invokes the actual functions:

- `CBlockHeader::GetHash()` and the real serialization / `HashWriter` path;
- `arith_uint256::SetCompact()`;
- `CheckProofOfWork()`;
- `UintToArith256()` and `ArithToUint256()`.

## 2. Executed checks

All checks below ran against the pinned Bitcoin Core translation units, not a local reimplementation.

| Check | Expected | Result |
|---|---|---|
| Header serialization length | 80 bytes | PASS |
| Serialized Genesis header | exact canonical byte equality | PASS |
| Raw C3 | exact MASTER-R1 value | PASS |
| Displayed Genesis hash | exact MASTER-R1 value | PASS |
| Genesis compact target | positive, no overflow | PASS |
| Genesis hash | accepted by CheckProofOfWork | PASS |
| Hash = target | accepted | PASS |
| Hash < target | accepted | PASS |
| Hash > target | rejected | PASS |
| Negative compact target | rejected | PASS |
| Zero compact target | rejected | PASS |
| Compact exponent overflow (>34) | rejected | PASS |
| Compact exponent/mantissa overflow (>33, mantissa > 0xff) | rejected | PASS |
| Compact exponent/mantissa overflow (>32, mantissa > 0xffff) | rejected | PASS |
| Target greater than powLimit | rejected | PASS |
| uint256 bytes → arith_uint256 limbs | exact little-endian interpretation | PASS |
| arith_uint256 → uint256 | exact reverse conversion | PASS |

## 3. Native execution output

The integration harness emitted:

```text
implementation=standard
serialized_header_bytes=80
PASS: CBlockHeader serializes to 80 bytes
PASS: serialized header equals canonical Genesis bytes
C3_RAW=6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000
DISPLAYED_GENESIS_HASH=000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f
PASS: CBlockHeader::GetHash raw C3
PASS: displayed Genesis hash byte order
PASS: Genesis nBits decodes to a positive, non-overflowing target
PASS: Genesis block hash satisfies CheckProofOfWork
PASS: PoW accepts hash exactly equal to target
PASS: PoW accepts hash below target
PASS: PoW rejects hash above target
PASS: PoW rejects negative compact target
PASS: PoW rejects zero compact target
PASS: PoW rejects compact-target overflow boundary
PASS: PoW rejects compact-target overflow boundary
PASS: PoW rejects compact-target overflow boundary
PASS: PoW rejects target above the configured powLimit
PASS: UintToArith256 interprets internal bytes as little-endian limbs
PASS: ArithToUint256 reverses the limb conversion exactly
RESULT=PASS
```

## 4. CI evidence

PR validation runs:

- SHA-02 Bitcoin Core v27 reference, run #47574250412 — SUCCESS:
  https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47574250412
- Full CBlockHeader integration, run #47574250501 — SUCCESS:
  https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47574250501
- Python research test suite, run #47574250461 — SUCCESS:
  https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47574250461

The native PoW integration step completed with `RESULT=PASS` under the exact upstream source commit stated above.

## 5. Interpretation and limits

The following execution gap is now closed for the tested mainnet Genesis target and listed compact-target boundaries: the actual Core `CheckProofOfWork()` function, compact-target decoder, and uint256/arith conversion were executed natively.

This result does **not** establish:

- a full Bitcoin Core node build or full node consensus validation;
- C1 from Bitcoin Core's private internal SHA-256 chaining state (C1 remains a separate reference-compression result);
- independent third-party review of SHA-02;
- recovery or verification of the separate historical 192-round archive;
- mining performance or production-readiness.

The test uses the real Core function with a controlled `Consensus::Params::powLimit` set to the decoded mainnet Genesis compact target, so the accepted/rejected comparisons are explicit and deterministic. No benchmark or empirical mining claim is made.

## 6. Governance

This report is added on the dedicated feature branch in PR #45. It is not merged into master. The Kapitány retains final review and merge authority.
