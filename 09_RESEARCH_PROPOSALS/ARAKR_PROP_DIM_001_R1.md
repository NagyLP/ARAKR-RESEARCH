# Dimensional Closure, Normalization, and Parameter Operationalization Proposal R1

- **Proposal ID:** ARAKR-PROP-DIM-001
- **Date:** 2026-12-08 (Europe/Budapest)
- **Author:** Navigator (Research Assistant / Elsőtiszt)
- **Baseline Reference:** `01_GI_MATHEMATICS/GI_STATE_SPACE_DIMENSION_AUDIT_R1.md` (Sections 3.2, 3.5, 3.7)
- **Status:** APPROVED_BY_KAPITANY_2026-12-08 (submitted as `PENDING_KAPITANY_APPROVAL`; see Section 7)
- **Evidence Class:** PROPOSED_ARCHITECTURE

## 1. Executive Summary

This proposal provides a formal, mathematically consistent resolution to the dimensional
mismatches identified in the `GI_STATE_SPACE_DIMENSION_AUDIT_R1.md`. It introduces explicit
reference scales ($K_0$, $T_0$), operationalizes the semantic `H9` variable into a dimensionless
system parameter ($H_{stability}$), and establishes a concrete time convention.

Additionally, this proposal removes anthropomorphic Enneagram labels (9w1, 4w5) from the formal
mathematical equations, relocating them to a philosophical context. This closure is required
before any valid Jacobian derivation, stability analysis, or empirical testing can be performed.

## 2. Problem Statement (Identified Violations)

The current transcribed model contains three critical dimensional violations that render the
equations mathematically undefined:

1. **Power Law Violation:** $R(t) = K(t)^{\gamma(t)}$ is invalid if $K$ carries a physical unit
   (e.g., currency), as real-valued exponents require a dimensionless base.
2. **Subtraction Violation:** $E(t+1) = E(t) + \varepsilon_1(Luck(t) - E(t))$ subtracts $E$
   (a state/flow variable) from $Luck$ (a time-integral variable with dimension $T$).
   This is dimensionally illegal.
3. **Undefined Multiplier:** $H9$ is currently only a semantic label ("9w1 stability/harmony
   analogy") with no numerical mapping, domain, or unit, making the $D$ update
   $D(t+1) = D(t) + \varepsilon_3 \cdot Luck(t) \cdot H9$ uncomputable.

## 3. Proposed Mathematical Fixes

### 3.1 Fix 1: Normalization of the Base State $K$

To resolve the power law violation, $K$ must be normalized against a positive reference scale
$K_0$ (e.g., initial total capital or a baseline industry average).

Original:
$$R(t) = K(t)^{\gamma(t)}$$

Proposed:
$$R(t) = \left( \frac{K(t)}{K_0} \right)^{\gamma(t)}, \quad \text{where } K_0 > 0$$

Result: The base $\frac{K(t)}{K_0}$ becomes a strictly dimensionless ratio, making the
exponentiation mathematically valid for any real $\gamma(t)$.

### 3.2 Fix 2: Resolution of the $Luck - E$ Subtraction and Time Convention

To resolve the subtraction violation, we introduce a fixed, positive reference time step $T_0$.
The integral $Luck$ is divided by $T_0$ to match the dimensionality of $E$.

Proposed Time Convention: $T_0 = 1 \text{ month}$, meaning one discrete step ($t \to t+1$)
equals one calendar month.

Original:
$$E(t+1) = E(t) + \varepsilon_1 \big( Luck(t) - E(t) \big)$$

Proposed:
$$E(t+1) = E(t) + \varepsilon_1 \left( \frac{Luck(t)}{T_0} - E(t) \right)$$

Result: The term $\frac{Luck(t)}{T_0}$ now represents a "monthly average impact intensity" and
shares the same dimension as $E(t)$. The subtraction is valid, and $\varepsilon_1$ can remain a
dimensionless gain factor representing the fraction of the difference that is incorporated
into the next month's income.

### 3.3 Fix 3: Operationalization of System Damping (formerly H9)

The semantic "9w1 stability/harmony" Enneagram analogy is removed from the formal mathematics
to avoid anthropomorphism and ensure dimensional consistency. It is replaced by a direct,
measurable system parameter: $H_{stability}$.

Proposed Definition: $H_{stability}$ is a dimensionless damping coefficient representing the
system's resistance to change (inertia/harmony-seeking), bounded within
$H_{stability} \in [0, 1]$.

- $H_{stability} \to 1$: High inertia, strong resistance to external "Luck" shocks.
- $H_{stability} \to 0$: Low inertia, high sensitivity to external shocks.

Original:
$$D(t+1) = D(t) + \varepsilon_3 \cdot Luck(t) \cdot H9$$

Proposed:
$$D(t+1) = D(t) + \varepsilon_3 \cdot Luck(t) \cdot H_{stability}$$

Result: The $D$ update becomes dimensionally consistent, with $H_{stability}$ as a pure scalar,
and $\varepsilon_3$ handling any necessary unit conversion.

### 3.4 Note on M4 (formerly 4w5)

The "4w5 creativity/whimsy" analogy is similarly removed from formal equations. If $M_4$
appears in the $\gamma(t)$ function, it should be replaced by $M_{explore}$ (or $\eta_{noise}$),
a dimensionless exploration/noise parameter that governs stochastic, non-deterministic jumps
in the system's behavior.

## 4. Impact on the Recurrence System

Applying all fixes, the normalized candidate recurrence system becomes:

$$
\begin{aligned}
K(t) &= 0.42E(t) + 0.31I(t) + 0.27D(t) \\
R(t) &= \left( \frac{K(t)}{K_0} \right)^{\gamma(t)} \\
R_{\mathrm{macro}}(t) &= \alpha E(t) + \beta I(t) + \delta D(t) \\
Luck(t) &= \int_0^t R_{\mathrm{macro}}(\tau) O(\tau) \, d\tau \\
E(t+1) &= E(t) + \varepsilon_1 \left( \frac{Luck(t)}{T_0} - E(t) \right) \\
I(t+1) &= I(t) + \varepsilon_2 R_{\mathrm{macro}}(t) \\
D(t+1) &= D(t) + \varepsilon_3 \cdot Luck(t) \cdot H_{stability}
\end{aligned}
$$

Note: The original transcribed equations in `research/GI/ORIGINAL_MODEL.md` will remain
untouched as historical SOURCE_FACT. This proposed system will be documented as a distinct,
versioned `NORMALIZED_VARIANT_R1`.

## 5. Implementation & Validation Plan

Upon approval, the following steps will be executed:

1. **Documentation:** Create `01_GI_MATHEMATICS/GI_NORMALIZED_VARIANT_R1.md` containing the
   above equations and explicit definitions of $K_0$, $T_0$, $H_{stability}$, and $M_{explore}$.
2. **Parameter Convention:** Explicitly state the time unit of $T_0$ ($1 \text{ month}$) in the
   model metadata.
3. **Philosophical Separation:** Create `docs/PHILOSOPHY.md` to document the Enneagram
   analogies (9w1, 4w5) as conceptual metaphors for the system's intended behavior, explicitly
   separated from the mathematical implementation.
4. **Testing:** Implement `04_IMPLEMENTATIONS/Python/gi_dimensional_probe.py` to verify that
   under random valid inputs, the normalized variables do not produce NaN, overflow, or
   dimensionally inconsistent intermediate states.

## 6. Decision Required (Kapitány)

To proceed, explicit authorization is required on the following points:

- [ ] Approve the introduction of $K_0$ and $T_0$ as formal reference scales.
- [ ] Approve the time convention: $T_0 = 1 \text{ month}$, meaning one discrete step
      ($t \to t+1$) equals one calendar month.
- [ ] Approve the renaming of $H9 \to H_{stability}$ and $M4 \to M_{explore}$ in all formal
      mathematical documentation, removing Enneagram labels from equations.
- [ ] Define the exact numerical domain for $H_{stability}$ (e.g., $[0, 1]$, $[-1, 1]$, or a
      specific mapping function from external metrics).
- [ ] Authorize the creation of the `NORMALIZED_VARIANT_R1` branch and documentation.

No implementation will begin without explicit Kapitány approval on these parameters.

## 7. Approval Record (added at registration, 2026-12-08)

**Exact Kapitány instruction (2026-12-08):**
"Jóváhagyom az összes (5) pontot/lehetőséget a Master-re mehet mind."

Recorded decisions (all five points approved):

- [x] $K_0$ and $T_0$ introduced as formal reference scales.
- [x] $T_0 = 1$ month; one discrete step equals one calendar month.
- [x] $H9 \to H_{stability}$ and $M4 \to M_{explore}$ renaming approved; Enneagram labels
      removed from formal equations.
- [x] $H_{stability}$ domain fixed to $[0, 1]$ (Navigator recommendation approved).
- [x] `NORMALIZED_VARIANT_R1` documentation authorized.

Approved R1.1 refinements (specified in `GI_NORMALIZED_VARIANT_R1.md`):

- $\varepsilon_3$ implemented as a dimensionless gain on $Luck/T_0$.
- Discrete forward-Euler Luck accumulator with $\Delta t = T_0$, $L(0) = 0$, simultaneous updates.
- $K > 0$ admissibility guard for the real-exponent power law.
- $H_{stability}$ semantics clarified in text (conversion of accumulated Luck into the $D$
  reserve); the equation form is unchanged. A true damping reformulation would be a new,
  separately approved variant.

This approval is a research operationalization decision. It does not accept a final
architecture and does not change any phase lock.
