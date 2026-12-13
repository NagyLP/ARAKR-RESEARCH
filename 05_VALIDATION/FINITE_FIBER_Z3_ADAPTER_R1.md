# Finite-Fiber Z3 Adapter R1 — Solver/Oracle Equivalence

**ID:** ARAKR-FINITE-FIBER-Z3-R1  
**Status:** IMPLEMENTED — PR AND POST-MERGE MASTER CI PASS; INDEPENDENT REVIEW PENDING  
**Reference backend:** exact exhaustive enumerator in 04_IMPLEMENTATIONS/Python/finite_fiber.py  
**Solver backend:** Z3 integer arithmetic, package pin z3-solver==5.5.0.0  
**Scope:** small, explicitly finite toy domains only. Not a SHA-256 bit-vector encoding.

## 1. Purpose and evidence boundary

This stage adds an SMT solver adapter and compares it against the complete exhaustive reference for exactly the same finite domains. The exhaustive backend is the oracle; Z3 is the second implementation under test.

The adapter does not infer a complete fiber from one model. It enumerates every satisfying state by adding a blocking clause after each model. It reports SAT or UNSAT only after the blocking loop ends in UNSAT. If Z3 returns UNKNOWN, a timeout occurs, or the loop does not complete, the result stays UNKNOWN and any models found are explicitly partial.

No CL-007 result follows from this toy-model adapter. It does not contain 32-bit SHA-256 rotations, Ch/Maj functions, round constants, message schedule expansion, feed-forward, or a full 64-round formula.

## 2. Exact toy model

The model is:

\[
X=\mathbb Z_3\times\mathbb Z_3,\qquad
F(a,b)=(a+b)\bmod 3.
\]

The full input domain has nine states. The three complete fibers are:

| Observation | Complete preimage set |
|---:|---|
| 0 | (0,0), (1,2), (2,1) |
| 1 | (0,1), (1,0), (2,2) |
| 2 | (0,2), (1,1), (2,0) |
| 9 | empty |

For observation 1:
- coordinate a is AMBIGUOUS;
- coordinate b is AMBIGUOUS;
- derived property (a+b) mod 3 is UNIQUE.

The Z3 model uses mathematical integer variables constrained to the finite set {0,1,2}. This is intentionally QF_LIA-style integer arithmetic, not 2-bit or 32-bit bit-vector arithmetic. Keeping the arithmetic theory separate makes the toy oracle easy to inspect and avoids silently identifying integer modulo 3 with wrapped 2-bit addition.

## 3. Implemented interfaces

Full repository paths:

- 04_IMPLEMENTATIONS/Python/finite_fiber.py — exhaustive reference index.
- 04_IMPLEMENTATIONS/Python/finite_fiber_z3.py — Z3 model adapter, model enumeration, property ambiguity query, global injectivity query, formula text and SHA-256 formula digest.
- 04_IMPLEMENTATIONS/Python/finite_fiber_z3_demo.py — executable comparison demonstration.
- 05_VALIDATION/test_finite_fiber.py — exhaustive-reference tests.
- 05_VALIDATION/test_finite_fiber_z3.py — Z3 solver/reference equivalence tests.
- .github/workflows/python-research-tests.yml — pinned solver dependency and executed demo step.

Every SAT witness is checked two ways before return:
1. evaluate the symbolic Z3 output;
2. recompute the same state through the model's Python forward function.

A disagreement raises SolverModelContractError. The same cross-check is applied to both states in a collision witness.

## 4. Solver questions and exact interpretation

### 4.1 Complete fixed-output fiber

For a target y, ask for a state x with F(x)=y. After each model, add a blocking clause excluding that exact x.

- One or more models followed by UNSAT: status SAT, complete=true, and the returned states are the complete fiber.
- First result UNSAT: status UNSAT, complete=true, and the fiber is empty.
- UNKNOWN at any check: status UNKNOWN, complete=false; found states are partial only and must not be presented as the full fiber.

The exhaustive comparison function also verifies that the reference domain is exactly the declared Cartesian product. It then compares the full sorted preimage sets, not just counts.

### 4.2 Property-wise identifiability

For a scalar integer property phi, first establish that the target fiber is non-empty. Then ask:

\[
\exists x_1,x_2:\quad
F(x_1)=y,\quad F(x_2)=y,\quad
\phi(x_1)\ne\phi(x_2).
\]

- SAT: AMBIGUOUS, with two witness states, both recomputed.
- UNSAT plus the separate feasibility SAT result: UNIQUE for this property and this observation.
- No preimage: INCONSISTENT.
- UNKNOWN: UNKNOWN; never promote timeout to UNIQUE.

### 4.3 Global injectivity

The adapter asks for two states x and z in the complete declared finite domain such that:

\[
F(x)=F(z)\quad\land\quad x\ne z.
\]

- SAT: NONINJECTIVE, with a forward-verified collision witness.
- UNSAT: INJECTIVE over the declared model domain, assuming the symbolic map exactly matches the Python map.
- UNKNOWN: UNKNOWN.

The test suite also compares each toy-model output fiber against exhaustive enumeration, which is the separate equivalence gate for the symbolic forward map.

## 5. Formula and provenance handling

Solver results retain:
- exact SMT-LIB text for the base query;
- SHA-256 of that exact query text;
- Z3 version string;
- check count;
- solver status and completeness;
- reason_unknown when applicable;
- returned state or witness values.

For model enumeration, the stored formula digest is the base target-fiber formula before per-model blocking clauses. The ordered returned state list and check count expose the blocking-enumeration result. A reproduction must use the exact source commit, model ID, Z3 version, observation and command.

Z3 package pin: z3-solver==5.5.0.0. PyPI lists this release as published on 2026-12-05 with full provenance:
https://pypi.org/project/z3-solver/5.5.0.0/

## 6. Reproduction

From the repository root:

    python -m pip install z3-solver==5.5.0.0
    PYTHONPATH=04_IMPLEMENTATIONS/Python python -m unittest -v 05_VALIDATION.test_finite_fiber
    PYTHONPATH=04_IMPLEMENTATIONS/Python python -m unittest -v 05_VALIDATION.test_finite_fiber_z3
    PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/finite_fiber_z3_demo.py

The project Python CI installs the pinned solver dependency before unittest discovery and executes the demo as a dedicated step.

## 7. First CI attempt and classification

The first push of PR #99 triggered Python Actions run #49048724111:

- result: FAILURE;
- unittest discovery: 127 tests attempted;
- failure: ModuleNotFoundError: No module named 'z3' while importing 05_VALIDATION/test_finite_fiber_z3.py;
- no Z3 query was executed;
- no mathematical or solver result was produced.

Classification: TECHNICAL_FAILURE, not NR-01..NR-07 and not evidence for or against any mathematical hypothesis. The cause was a missing CI dependency declaration. The failed run and its log remain preserved at:
https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49048724111

The correction pins z3-solver==5.5.0.0 in the workflow and runs the solver demonstration explicitly. The correction must pass PR CI and post-merge master CI before the solver/reference comparison can be marked EXECUTED_PASS.

## 8. Next gate

After successful PR and master validation:
1. record the exact commit, run IDs, pinned z3-solver package, 12 solver-specific tests and demo output;
2. independently review the Python/Z3 model correspondence and query semantics;
3. encode the existing CL-007 r=1 and r=2 counterexamples as fixed-target two-solution queries;
4. only after those queries match the existing reference states, begin the CL-007 32-bit bit-vector encoding for r=3;
5. treat the full 64-round two-state injectivity query as a distinct, later model and proof gate.

No r=3 collision, 64-round injectivity result, SHA-256 digest collision or security break is claimed by this adapter.


## 9. Corrected PR and master execution evidence — PASS

**PR #100:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/100  
**PR head tested:** 9e28e7174f017a931cbaf848cea67c0dfe50c808  
**PR merge commit / resulting master commit:** 0b4f6bdc129f71ac23aa05570b72eed33ba77130

### Python test and solver execution

- PR Python Actions run #49049104264: SUCCESS.
- Post-merge master Python Actions run #49049108921: SUCCESS.
- PR unittest result: 138 tests, 0.735 s, OK.
- Master unittest result: 138 tests, 0.829 s, OK.
- The 12 solver-specific tests are part of the 138 total.
- Both runs executed the dedicated Z3 finite-fiber demonstration successfully.
- Both runs subsequently passed the existing 10,000-per-depth CL-007 reconstruction stress audit at r=1,2,3.
- Both runs also passed the existing scalar-tensor, GI-dimensional, CL-007 one-round and CL-007 two-round pytest steps, plus ISR01 trace generation and upload.

### Full-fiber equality with exhaustive reference

For each target, the sorted complete preimage set returned by Z3 exactly matched the exhaustive Python reference:

| Observation | Result | Complete preimage set |
|---:|---|---|
| 0 | MATCH / SAT | (0,0), (1,2), (2,1) |
| 1 | MATCH / SAT | (0,1), (1,0), (2,2) |
| 2 | MATCH / SAT | (0,2), (1,1), (2,0) |
| 9 | MATCH / UNSAT | empty |

All four fibers completed enumeration. The first three required four solver checks each (three models plus the final UNSAT check); the empty fiber required one UNSAT check.

Base-query SMT-LIB SHA-256 values recorded by the PR and repeated in the master run:

- y=(0,): 4ca8d7fe76e1a87fd88b2e6bb97e8c6e4128f90a671825a36907f606e17dbcdc
- y=(1,): f4a71f8467fab4b650d293db22849952e0b00b8eaab9aa0911aa743ab784f893
- y=(2,): 71e0f97c56099cc6514d45812c9bcc818fd314e6a184fa5cecac848892648016
- y=(9,): 4e9633738f94c731e1d80224f57d4637582f2f7329b84968b46c17e11670d726

### Property identifiability and toy injectivity

For observation y=(1,):
- a: AMBIGUOUS; witness pair ((0,1),(2,2)); formula SHA-256 a17d1c632454779c09a11406b2f107921d9279916b17bc4d0756aa982f654381.
- b: AMBIGUOUS; witness pair ((0,1),(2,2)); formula SHA-256 a9941e77bd1ca9b96c537b9cccc42333788e5d834b9a40777a2c23fe03b8ecf2.
- (a+b) mod 3: UNIQUE.

Global injectivity of the toy map: NONINJECTIVE. Z3 witness: ((1,1),(2,0)), both with output 2; formula SHA-256 a2cc93f051998df8b7f0494d876dc3ad13912ae7a33aeeee2bc653d25ec9a5b0.

These are results for the explicitly declared nine-state integer toy model only. They are not SHA-256 or CL-007 collision witnesses.

### CPU and cryptographic PR checks

- PR CPU run #49049104245: SUCCESS, Linux/GCC and Windows/MSVC.
- Post-merge master CPU run #49049108847: SUCCESS, Linux/GCC and Windows/MSVC.
- PR SHA-02 reference #49049104205: SUCCESS.
- PR full CBlockHeader integration #49049104222: SUCCESS.
- PR TupleHash cross-check #49049104253: SUCCESS.

### Dependency and runtime

- CI interpreter: CPython 3.13.18.
- Pinned Python package: z3-solver==5.5.0.0.
- The adapter result objects also retain the Z3 engine version string returned at runtime; the pinned Python package version is the reproducible dependency selector used by these runs.

### Evidence classification

The PR #99 failure #49048724111 remains preserved as TECHNICAL_FAILURE (missing dependency; no solver query ran). The corrected PR #100 and post-merge master executions above are successful implementation/solver tests. They do not constitute an independent mathematical review or a SHA-256 security proof.

**Independent review:** PENDING.  
**CL-007 bit-vector backend:** NOT IMPLEMENTED in this revision.  
**r=3 collision:** NOT ESTABLISHED.  
**Full 64-round compression injectivity:** OPEN_NOT_PROVEN.


## 10. Canonical full repository URLs

The following full GitHub URLs identify the canonical current-master source files. The source commit actually used for the successful PR/master run is recorded separately above.

- Exhaustive reference implementation: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/finite_fiber.py
- Z3 adapter implementation: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/finite_fiber_z3.py
- Exhaustive reference demonstration: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/finite_fiber_demo.py
- Z3 solver demonstration: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/04_IMPLEMENTATIONS/Python/finite_fiber_z3_demo.py
- Exhaustive reference tests: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/05_VALIDATION/test_finite_fiber.py
- Z3 adapter tests: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/05_VALIDATION/test_finite_fiber_z3.py
- Solver adapter specification: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/05_VALIDATION/FINITE_FIBER_Z3_ADAPTER_R1.md
- Python CI workflow: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/.github/workflows/python-research-tests.yml
- Mandatory project rule: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md
- Canonical negative-results archive: https://github.com/NagyLP/ARAKR-RESEARCH/tree/master/10_RESEARCH_NEGATIVES
- Project state: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/00_COMMAND/PROJECT_STATE.md
- Command log: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/00_COMMAND/COMMAND_LOG.md
- Phase locks: https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/00_COMMAND/PHASE_LOCKS.md

Execution provenance:

- PR #99 merge: https://github.com/NagyLP/ARAKR-RESEARCH/commit/4f7f2e9e8ed2adf628fcd26d21867abea60f4213
- PR #100 merge / current master at validation: https://github.com/NagyLP/ARAKR-RESEARCH/commit/0b4f6bdc129f71ac23aa05570b72eed33ba77130
- PR #100 Python run: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049104264
- Post-merge master Python run: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049108921
- PR #100 CPU run: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049104245
- Post-merge master CPU run: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049108847

Reproduction from a fresh repository checkout:

    python -m pip install --disable-pip-version-check numpy==2.3.3 pytest==8.4.2 z3-solver==5.5.0.0
    PYTHONPATH=04_IMPLEMENTATIONS/Python python -m unittest discover -s 05_VALIDATION -p "test_*.py" -v
    PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/finite_fiber_z3_demo.py
    PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_elimination.py --samples 10000 --seed 20261210
