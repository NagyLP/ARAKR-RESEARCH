# CL-007 r=3 Fixed-Target Reduced-Residual Query — Execution Report R1

**Experiment ID:** ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214  
**Preregistration:** CL007_R3_FIXED_TARGET_RESIDUAL_PREREGISTRATION_R1.md  
**Source revision executed:** 77c7e55f7300556355643c221d5d96bd835c2dac  
**Execution date:** 2026-12-14 (Europe/Budapest)  
**Evidence class:** EXECUTED_TEST / INCONCLUSIVE_SOLVER_RESULT  
**Scientific status:** INCONCLUSIVE; this target-specific query did not produce SAT or UNSAT.

## 1. Frozen question and scope

The experiment fixed one padded-abc schedule and one target C0=C3(H0), where the known initial state was:

- H0 = (243f6a88, 85a308d3, 13198a2e, 03707344, a4093822, 299f31d0, 082efa98, ec4e6c89).
- The known free tuple was x0 = (a4093822, 299f31d0, 082efa98).
- The exact query searched for a distinct tuple (e,f,g) with G_(3,C0)(e,f,g)=0.

The existing r=3 elimination reconstruction satisfies output coordinates 3 through 7 identically. The solver constrained only the first three residual words and explicitly excluded x0. Exactly three 32-bit symbolic variables were declared: 96 symbolic bits. No T3 pair-difference restriction was used; this was a fixed-target alternate-preimage query, not the earlier general 448-bit two-state differential query.

## 2. Frozen runtime and preflight tests

- GitHub Actions run: [#49190652514](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49190652514).
- Executed revision: 77c7e55f7300556355643c221d5d96bd835c2dac.
- Runner: Ubuntu Linux 7.0.0-1020-azure x86_64.
- Python: CPython 3.13.18.
- Solver: Z3 5.5.0; z3-solver==5.5.0.0.
- Configured timeout: exactly 60,000 ms.
- The preflight module tests completed **12/12 PASS** in 0.077 seconds. These include the reduced reconstruction/residual identity checks and exhaustive small-modulus scalar-congruence tests.

## 3. Solver result

The exact run output was:

\`\`\`text
CL007_R3_FIXED_TARGET_RESIDUAL: status=UNKNOWN
elapsed_ms=60004.999
solver=5.5.0
timeout_ms=60000
symbolic_bits=96
formula_sha256=e14c0bace95fbee2b2c1f5e476f0199f163da8d40abd1be3e99f456d9438a67d
reason_unknown=timeout
\`\`\`

**Classification: INCONCLUSIVE.** Z3 did not return SAT or UNSAT within the preregistered limit. No alternate preimage was produced. No target-specific uniqueness result was proved. The result is neither evidence for injectivity nor evidence for non-injectivity.

## 4. Formula and artifact integrity

- SMT-LIB formula: cl007_r3_fixed_target_residual.smt2.
- Formula size: 7,173 bytes.
- Formula SHA-256: e14c0bace95fbee2b2c1f5e476f0199f163da8d40abd1be3e99f456d9438a67d.
- GitHub Actions artifact ID: 16708206428.
- Artifact contents: exact SMT-LIB formula, result.json, manifest.json.
- Artifact size: 2,618 bytes.
- GitHub-reported artifact ZIP SHA-256: 62835994f2d1776ae6bff9062af62dee70dfb115295efd1ffe2ba85fb693d779.
- The artifact ZIP was downloaded and locally rehashed; the recomputed SHA-256 matched the GitHub-reported digest.
- The formula SHA-256 in the manifest and result matches the execution log.

## 5. Interpretation boundary

This result concerns one fixed target, one padded-abc schedule and three rounds only. It does not answer whether all r=3 targets are unique, whether the fixed-schedule r=3 map is globally injective, or whether any higher-round map is injective. It is not a full SHA-256 digest collision, SHA-256d collision, arbitrary preimage, Bitcoin exploit, or ECDLP result.

CL-031 remains OPEN. Full CL-007 remains OPEN_NOT_PROVEN. The new result is recorded in the canonical inconclusive-result register, not as a scientific negative.

## 6. Next decision gate

A further attempt must not merely extend the timeout. The next candidate is an independently preregistered encoding change: a direct 96-bit Boolean/CNF encoding of the exact reduced residual, or a separately specified solver tactic configuration. Before using any new pruning constraint, its mathematical validity must be established as a separate statement and independently tested.
