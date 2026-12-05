# Gazdasági Intimitás (GI) — Original Model Baseline

**Source baseline:** ARAKR MASTER-R1, 2026-12-04  
**Status:** PARTIAL TRANSCRIPTION — not a complete formal specification  
**Revision note:** This branch adds the E/I/D recurrence equations that were present in MASTER-R1 but omitted from the first repository transcription. The incomplete gamma definition and undefined H9 term remain unresolved.

## Recorded original equations

```text
GI_original(t) = Y_discretionary(t) / Capital_total(t)

K(t) = 0.42 E(t) + 0.31 I(t) + 0.27 D(t)

R(t) = K(t)^gamma(t)

R_macro(t) = alpha E(t) + beta I(t) + delta D(t)

Luck(t) = integral_0^t R_macro(tau) O(tau) d tau
```

## E/I/D recurrence equations — transcribed from MASTER-R1

```text
E(t+1) = E(t) + eps1 (Luck-E)

I(t+1) = I(t) + eps2 R_macro

D(t+1) = D(t) + eps3 Luck H9
```

The recurrence expressions above preserve the handover's notation. The handover does not explicitly write time arguments on `Luck`, `R_macro`, or `H9` in these three recurrence lines. Do not silently normalize that notation until the authoritative original source is recovered.

## Integrity warnings and unresolved definitions

1. The complete definition of `gamma(t)` is unresolved in the available handover. Do not reconstruct it by guesswork.
2. `H9` appears in the D recurrence but is not defined in the available handover.
3. The units, domains, and time basis of E, I, D, O, Luck, and the coefficients are not yet fully specified.
4. `GI_original(t)` divides discretionary income by total capital. Its dimensional interpretation requires the income period and capital valuation/time convention to be fixed.

## Initial stability assessment

Stability has not been proven. MASTER-R1 flags potential unbounded growth in the I and D branches under positive parameters. This is a research warning, not a completed boundedness proof or stability theorem.

## Required next steps

1. Recover the authoritative original source for the complete `gamma(t)` definition.
2. Recover the definition of `H9` and the intended time indexing of all recurrence terms.
3. Define the state space, units, parameter domains, and admissible initial conditions.
4. Analyze boundedness before local stability.
5. Derive the discrete-time Jacobian only after the recurrence is fully specified.
6. Analyze fixed points, eigenvalues, spectral radius, and sensitivity under explicit assumptions.
7. Keep later operationalizations/version changes separate from this original model.

## Evidence status

- Recorded equations: transcribed from the Kapitány-provided MASTER-R1 handover.
- E/I/D recurrence: now transcribed; interpretation of shorthand terms remains open.
- Formal completeness: NOT ESTABLISHED.
- Stability proof: NOT ESTABLISHED.
- Numerical validation: NOT RUN in this archive.
