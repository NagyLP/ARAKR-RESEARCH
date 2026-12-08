# GI Normalized Variant R1 — Formal Specification

- **Spec ID:** ARAKR-GI-NORM-001
- **Date:** 2026-12-08 (Europe/Budapest)
- **Authority:** ARAKR-PROP-DIM-001, approved by Kapitány 2026-12-08 (all five decision points)
- **Baseline:** MASTER-R1 via `research/GI/ORIGINAL_MODEL.md` (untouched SOURCE_FACT)
- **Classification:** APPROVED OPERATIONALIZATION — candidate model, NOT the original GI specification
- **Related:** `GI_STATE_SPACE_DIMENSION_AUDIT_R1.md`, `GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md`, `docs/PHILOSOPHY.md`

## 1. Scope and firewall

This document is a versioned operationalization of the transcribed GI recurrence. The original
transcription remains untouched. Enneagram metaphors (9w1, 4w5) live only in `docs/PHILOSOPHY.md`.
The complete $\gamma(t)$ law is still unrecovered (GI-S01 open); the link to
$GI_{original} = Y_{discretionary}/Capital_{total}$ remains open (GI-S08). Nothing here may be
relabeled as the original model or as an empirically validated system.

## 2. Unit ledger (approved convention)

| Quantity | Unit | Note |
|---|---|---|
| $E, I, D, K, R_{macro}$ | $X$ | common state unit (e.g. currency/month); weights and $\alpha,\beta,\delta$ dimensionless |
| $K_0$ | $X$ | strictly positive reference scale |
| $T_0$ | $T$ | 1 month; one discrete step = one calendar month |
| $Luck$ | $X \cdot T$ | accumulated impact; $Luck/T_0$ has unit $X$ |
| $O, \gamma, R, H_{stability}, \varepsilon_1,\varepsilon_2,\varepsilon_3, M_{explore}$ | $1$ | dimensionless |

## 3. State, inputs, domains

State $x_t = (E_t, I_t, D_t, L_t)$ with $L_0 = 0$. $O_t$ and $\gamma_t$ are declared exogenous
inputs; the probe uses illustrative $\gamma_t \sim U[0.5, 1.5]$, $O_t \sim U[0,1]$ — these are
analysis conventions, NOT recovered source definitions.

Approved parameter domains: $H_{stability} \in [0,1]$; $K_0 > 0$; $T_0 > 0$;
$0 < \varepsilon_1 \le 1$; $\varepsilon_2, \varepsilon_3 \ge 0$; $\alpha,\beta,\delta \ge 0$.

**Admissibility guard:** $K_t > 0$ is required at every step (real exponent). A violation halts
the probe with a domain error; silent NaN is not permitted.

## 4. Update equations (simultaneous / Jacobi; forward-Euler; $\Delta t = T_0$)

$$K_t = 0.42E_t + 0.31I_t + 0.27D_t$$
$$R_t = \left( K_t / K_0 \right)^{\gamma_t}, \qquad K_t > 0$$
$$M_t = \alpha E_t + \beta I_t + \delta D_t$$
$$E_{t+1} = E_t + \varepsilon_1 \left( L_t/T_0 - E_t \right)$$
$$I_{t+1} = I_t + \varepsilon_2 M_t$$
$$D_{t+1} = D_t + \varepsilon_3 \left( L_t/T_0 \right) H_{stability}$$
$$L_{t+1} = L_t + T_0 \, M_t \, O_t$$

All right-hand-side values are read from the old state $x_t$. $R_t$ is an output only: it does
not feed back into $(E, I, D, L)$; $\gamma$ and $M_{explore}$ must not enter the state Jacobian
(state-space audit, Section 5). $M_{explore}$ may act only through a future, explicitly declared
$\gamma(t)$ law.

## 5. Positivity lemma (DERIVATION)

If $0 < \varepsilon_1 \le 1$, $\varepsilon_2,\varepsilon_3 \ge 0$, $\alpha,\beta,\delta \ge 0$,
$O_t \ge 0$, $E_0,I_0,D_0 > 0$, $L_0 = 0$, then $E_t, I_t, D_t > 0$ and $L_t \ge 0$ for all $t$,
hence $K_t > 0$.

Proof (induction): $E_{t+1} = (1-\varepsilon_1)E_t + \varepsilon_1 L_t/T_0 > 0$; the $I$ and $D$
increments are non-negative; $L$ accumulates non-negative terms. If $O_t$ may be negative, the
Section 3 guard is mandatory.

## 6. H_stability semantics (clarified; equation unchanged)

$H_{stability}$ is the dimensionless conversion coefficient of accumulated Luck into the $D$
reserve. $H \to 1$: strong conversion; $H \to 0$: no conversion ($D$ frozen). The
"resistance/inertia" reading is a philosophical metaphor (`docs/PHILOSOPHY.md`), not a damping
term in this equation. A true damping formulation (e.g. a $(1-H)$ factor or a decay term) would
be a NEW variant requiring separate Kapitány approval.

## 7. Stability caveat (inherited, not new)

This variant inherits the conditional instability of the coupled closure: under positive
parameters $\rho(A) > 1$ (`GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md`, Section 4). Dimensional
closure is necessary but not sufficient for boundedness. Saturation/damping design is future
work (R2 candidate), not part of R1.

## 8. Validation record

- Probe: `04_IMPLEMENTATIONS/Python/gi_dimensional_probe.py`
- Tests: `05_VALIDATION/test_gi_dimensional_probe.py` (14 tests)
- Sandbox execution 2026-12-08: Python 3.10.9, NumPy 2.2.6, pytest 7.4.4 — **14/14 PASS**
  (EXECUTED_TEST, local; CI re-run pending on the PR).
- Illustrative seeded run (seed 42, default parameters): 60 steps finite; float64 overflow
  detected at $t = 2342$ — consistent with Section 7; detected, not silent.
- Independent mathematical review: NOT PERFORMED (Issue #5 remains open).

## 9. Open items

GI-S01 ($\gamma(t)$ law), GI-S08 (GI ratio link), empirical calibration, stabilization (R2),
and an operational $M_{explore}$ law via a future declared $\gamma(t)$.
