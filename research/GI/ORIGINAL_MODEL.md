# Gazdasági Intimitás (GI) — Original Model Baseline

**Source baseline:** ARAKR MASTER-R1, 2026-12-04
**Status:** PARTIAL TRANSCRIPTION — not a complete formal specification

## Recorded original equations

```text
GI_original(t) = Y_discretionary(t) / Capital_total(t)

K(t) = 0.42E(t) + 0.31I(t) + 0.27D(t)

R(t) = K(t)^gamma(t)

R_macro(t) = alpha E(t) + beta I(t) + delta D(t)

Luck(t) = integral_0^t R_macro(tau) O(tau) d tau
```

## Integrity warning

The complete definition of gamma(t) is unresolved in the available handover extract. It must not be reconstructed by guesswork. The original E/I/D recurrence equations must also be copied from the authoritative MASTER-R1 source before this file can be marked complete.

## Initial stability assessment

Stability has not been proven. With positive parameters, the I/D branches may grow without bound. This is a risk observation, not a completed formal stability proof.

## Required next steps

1. Import the original E/I/D recurrence equations verbatim.
2. Recover and verify the complete gamma(t) definition.
3. Define the state space, parameter domains, and admissible initial conditions.
4. Analyze boundedness, fixed points, local stability, and sensitivity separately.
5. Keep all later operationalizations/version changes distinct from this original model.

## Evidence status

- Recorded equations: MASTER-R1 handover transcription.
- Formal completeness: NOT ESTABLISHED.
- Stability proof: NOT ESTABLISHED.
- Numerical validation: NOT RUN in this archive.