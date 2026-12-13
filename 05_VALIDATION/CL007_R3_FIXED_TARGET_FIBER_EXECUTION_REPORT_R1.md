# CL-007 r=3 Fixed-Target 96-Bit Residual-Fiber Query — Execution Report R1

**Record ID:** ARAKR-CL007-R3-FIBER-20261213-R1-EXEC  
**Preregistration:** 05_VALIDATION/CL007_R3_FIXED_TARGET_FIBER_PREREGISTRATION_R1.md  
**Experiment ID:** ARAKR-CL007-R3-FIBER-20261213-R1  
**Execution status at initial archive:** PREREGISTERED / NOT_EXECUTED  
**Evidence classification:** NOT_A_RESULT — no solver execution is claimed in this initial record.

## 1. Frozen scope

- Research question: whether the output \(C^*=C_3(H_0)\), with \(H_0=(0)^8\), under the first three words of the canonical padded-abc SHA-256 schedule has a second free-start chaining-state preimage.
- Exact map: \(C_3(H)=H+P_3(H)\pmod {2^{32}}\).
- Reduced domain: \(x=(e,f,g)\in(\mathbb Z/2^{32}\mathbb Z)^3\), 96 symbolic bits.
- Query: \(G_3(x)=0\land x\ne(0,0,0)\).
- Timeout: 60,000 ms; Z3 package pin z3-solver==5.5.0.0.
- SAT acceptance: distinct reconstructed state, all eight output words recomputed by the project Python reference and the separate sha256_round_inverse.forward_round implementation.
- UNSAT interpretation: uniqueness only for this one target, fixed schedule and r=3 map.
- UNKNOWN/timeout: inconclusive, neither ZERO nor UNIQUE nor a global injectivity result.

## 2. Execution evidence

The initial source commit, GitHub Actions run ID, solver version, exact solver status, elapsed wrapper time, solver reason, formula SHA-256, artifact ID, artifact ZIP SHA-256 and per-file digests are NOT_RECORDED at this initial preregistered archive state.

No execution result is inferred from implementation, tests, or the branch commit itself. After the dedicated gated Actions execution, this report must be updated additively with the exact observed result and evidence. Missing values must remain NOT_RECORDED.

## 3. Reproduction command

\`\`\`sh
PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_r3_residual_demo.py --timeout-ms 60000 --output-dir build/cl007-r3-fixed-target-fiber --source-revision "$GITHUB_SHA"
\`\`\`

## 4. Limits

This experiment is not a global r=3 injectivity proof, not the r=3 T3 differential search, not a 64-round query, and not a SHA-256 message/digest, SHA-256d, Bitcoin or ECDLP attack. Independent review of the elimination theorem and symbolic model remains a separate requirement.
