# GI Synthetic Recurrence Test Report — 2026-12-05

## Execution record

- **Experiment ID:** ARAKR-GI-DYN-001
- **Execution date:** 2026-12-05
- **Status:** EXECUTED — local synthetic tests passed
- **Claim type:** EXECUTED_TEST (synthetic algebraic probe)
- **Runtime:** Python 3.13.5, GCC 14.2.0
- **Platform:** Linux 6.18.64 x86_64, glibc 2.41
- **Command:** `python -m unittest -v`
- **Tests:** 5 passed, 0 failed
- **Dependencies:** Python standard library only

## Source-of-test provenance

The implementation and test files were fetched from the GitHub branch `research/gi-stability-audit-r1` and materialized locally. Their Git blob SHA-1 identifiers were checked with `git hash-object` and matched the GitHub-returned blob identifiers:

| File | Git blob SHA |
|---|---|
| `04_IMPLEMENTATIONS/Python/gi_recurrence_probe.py` | `9b12f3613daba8d2ba4544243ca2530272633c5a` |
| `05_VALIDATION/test_gi_recurrence_probe.py` | `c011a33e044a45e218731be09495665936630391` |

## Tested properties

1. Isolated E branch converges to a constant exogenous target for epsilon1 in {0.1, 0.5, 1.0, 1.9}.
2. At epsilon1 = 2, the E-branch error magnitude does not decay.
3. A constant positive R_macro input produces linear growth in the isolated I recurrence.
4. A constant positive Luck*H9 product produces linear growth in the isolated D recurrence.
5. Zero driving input leaves the isolated I and D branches unchanged.

## Interpretation

The tests match the conditional algebraic results documented in `GI_STABILITY_PRELIMINARY_AUDIT_R1.md`. They do not execute a fully coupled GI model because the complete definitions and dependencies of gamma(t), H9, Luck, and O(t) are not available in the handover transcription.

## Limitations

- Synthetic inputs are fixed by the test and are not empirical observations.
- No parameter estimation was attempted.
- No full-system Jacobian or eigenvalue calculation was performed.
- No boundedness or stability proof for the coupled system is claimed.
- No independent reviewer or independent codebase reproduced these tests.


## Supplementary experiment — exact I-branch solution and feedback boundaries

- **Experiment ID:** ARAKR-GI-DYN-003
- **Status:** EXECUTED — PR #42 GitHub Actions SUCCESS
- **Source premise:** UPN-REPORT Section 4.6 gives the same-step I recurrence. It is a partial Branch reconstruction, not the complete raw export.
- **Closed-form target:** with \(q=1+\varepsilon_2\beta\) and \(g_t=\alpha E_t+\delta D_t\),
  \[
  I_t=q^tI_0+\varepsilon_2\sum_{k=0}^{t-1}q^{t-1-k}g_k.
  \]
- **Added tests:**
  1. Compare the iterative same-step recurrence with the exact finite-sum expression for a non-constant E/D input sequence.
  2. At \(\beta=0\) with zero E/D forcing, verify that I remains constant (no self-amplifying geometric term).
  3. At \(\beta<0\), \(0<1+\varepsilon_2\beta<1\), and zero E/D forcing, verify geometric contraction from the negative self-feedback coefficient.
- **Sufficient lower-bound conditions:** \(E_t,D_t\ge0\), \(\alpha,\delta\ge0\), \(\beta>0\), \(\varepsilon_2>0\), and \(I_0>0\). The recurrence itself implies \(I_t>0\) for all later t.
- **Interpretation:** these are synthetic algebraic checks, not empirical validation, not a proof of the state assumptions, and not a full-system stability result.

## Archive references

- Analysis: `01_GI_MATHEMATICS/GI_STABILITY_PRELIMINARY_AUDIT_R1.md`
- Probe: `04_IMPLEMENTATIONS/Python/gi_recurrence_probe.py`
- Tests: `05_VALIDATION/test_gi_recurrence_probe.py`

## Supplementary test design — original I-branch feedback lower bound

- **Experiment ID:** ARAKR-GI-DYN-002
- **Status:** EXECUTED — PR #36 GitHub Actions SUCCESS
- **Source premise:** UPN-REPORT Section 4.6 explicitly writes the same-step input (R_{macro}(t)) in the I recurrence. The report remains a partial Branch reconstruction, not the complete raw export.
- **Test helper:** `iterate_i_macro_feedback` computes (R_{macro}(t)=\alpha E_t+\beta I_t+\delta D_t) from the current I state and the supplied current-step E/D inputs.
- **Conditional test domain:** non-negative E/D inputs, alpha and delta non-negative, beta and epsilon2 positive, and I0 positive. Positivity of I_t follows by induction from the recurrence; it is not assumed independently.
- **Assertions:** for each step, the simulated I state must be at least (I_0(1+\epsilon_2\beta)^t). When E and D inputs are zero, equality is expected up to floating-point tolerance.
- **Boundary test:** unequal E/D input sequence lengths must raise `ValueError`.

These synthetic checks exercise the algebraic lower bound over selected inputs. They do not establish that the real model's state variables or coefficients always lie in the test domain, and they do not prove full-system stability.


### Execution evidence — PR #36

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/36
- **PR head:** `8c22cbef5801cac1d52ca0449106f2e19eb2c4c3`
- **Merge commit:** `f2e4918a9d59a8e2ac443bc4961064fd4f8ec23b`
- **PR Python CI run:** #47570208590 — job `python-tests-pull_request`, SUCCESS.
- **Post-merge Python CI run:** #47570230213 — job `python-tests-push`, SUCCESS.
- Both logs report: `Ran 41 tests`, `OK`.
- PR-wide validation:
  - SHA-02 run #47570208605 — all five jobs SUCCESS.
  - Full CBlockHeader run #47570208617 — SUCCESS.
- **New tests:** three (multi-case lower-bound check, equality case when E/D inputs are zero, and input-length validation).
- **Classification:** EXECUTED_TEST / CI_PASS. The mathematical bound remains conditional on its stated state/coefficient assumptions. This is not independent mathematical review and not a full-system stability proof.


### Execution evidence — ARAKR-GI-DYN-003 / PR #42

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/42
- **PR head:** `368507ed73e5e22210a9cd8f2c2a4b10f3f9667c`
- **Merge commit:** `06d48503296fdae3f3514f3bf3c386c965c8a799`
- **PR Python CI:** run #47571097659 — `python-tests-pull_request`, SUCCESS; log reports `Ran 44 tests`, `OK`.
- **SHA-02 CI:** run #47571097698 — all five jobs SUCCESS.
- **Full CBlockHeader integration:** run #47571097743 — SUCCESS.
- **Post-merge Python CI:** run #47571182193 — `python-tests-push`, SUCCESS; log reports `Ran 44 tests`, `OK`.
- **Three new tests:** exact finite-sum comparison, \(\beta=0\) constant-I boundary, and \(\beta<0\), \(0<q<1\) self-feedback contraction with zero external forcing.
- **Classification:** EXECUTED_TEST / CI_PASS. The exact solution and boundary checks are synthetic; they do not prove empirical state assumptions and are not an independent mathematical audit.
