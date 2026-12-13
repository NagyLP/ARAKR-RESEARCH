# Finite-Fiber Z3 Adapter R1 — Solver/Oracle Equivalence

**ID:** ARAKR-FINITE-FIBER-Z3-R1  
**Status:** IMPLEMENTED — CI VALIDATION PENDING AFTER DEPENDENCY CORRECTION  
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
1. record the exact commit, run IDs, Z3 version, 13 new solver tests and demo output;
2. independently review the Python/Z3 model correspondence and query semantics;
3. encode the existing CL-007 r=1 and r=2 counterexamples as fixed-target two-solution queries;
4. only after those queries match the existing reference states, begin the CL-007 32-bit bit-vector encoding for r=3;
5. treat the full 64-round two-state injectivity query as a distinct, later model and proof gate.

No r=3 collision, 64-round injectivity result, SHA-256 digest collision or security break is claimed by this adapter.
