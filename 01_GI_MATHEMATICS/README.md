# GI Mathematics

## Canonical records

- Original handover transcription: [`research/GI/ORIGINAL_MODEL.md`](../research/GI/ORIGINAL_MODEL.md)
- Working status and open questions: this directory.
- Later operationalizations must be versioned separately and must not overwrite the original model.

## Research sequence

1. Recover every original equation exactly from the Kapitány's MASTER-R1 handover.
2. Define every symbol, domain, unit, time basis, and parameter range.
3. Audit dimensional consistency.
4. Establish admissible state space and initial conditions.
5. Derive the discrete-time Jacobian for a fully specified model.
6. Analyze boundedness, fixed points, local stability, eigenvalues, and spectral radius.
7. Test the derivations against synthetic cases.
8. Compare any stabilized variant against the original without conflating the two.

## Open issues

- The complete formula for `gamma(t)` is not present in the handover extract and must not be reconstructed by guesswork.
- `H9` appears in the D recurrence but has no definition in the available handover.
- Units and time periods for discretionary income and total capital require an explicit convention.
- Stability claims require stated assumptions and a proof; qualitative growth observations are not proofs.
- [Scalar–tensor action-variation audit](SCALAR_TENSOR_VARIATION_AUDIT_R1.md) derives the conditional Euler–Lagrange equations, identifies a dimensional normalization gap, and compares reduced sign conventions for Issue #67. It is not an authorized model revision.


## Additional conditional coupled-feedback audit

- `GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md` derives a candidate discrete closure for the accumulated Luck term and demonstrates a conditional positive-feedback instability result.
- This closure is explicitly proposed for analysis; it is not the original GI model.
- The result is not transferable to the original model until time indexing, (O(t)), (H9), units, and parameter domains are recovered.
- Independent mathematical review is required before promotion.

## State-space and dimensional audit

- `GI_STATE_SPACE_DIMENSION_AUDIT_R1.md` records the dimensional constraints, missing time-index conventions, minimum state-closure requirements, and the missing linkage from the recurrence states to the original GI ratio.
- It does not alter MASTER-R1 equations or claim a full-system Jacobian/stability result.
- Its forward-Euler 4-state representation is explicitly a candidate closure, not the original specification.
- Independent review remains required; Issue #5 is still the separate review workstream.

## Source reconciliation and original I-branch result

- A supplementary 2026-11-01 Library reconstruction records explicit `Luck(t)` and `R_macro(t)` recurrence inputs but is itself based on partial source material; it is supporting reconstruction evidence, not a substitute for the complete original Branch.
- `GI_STATE_SPACE_DIMENSION_AUDIT_R1.md` now records the provenance distinction, normalized-state dimensional mismatch, and a direct conditional exponential lower bound for the original I recurrence when \(\beta>0\), \(\varepsilon_2>0\), E/I/D are non-negative, and \(\alpha,\delta\ge0\).
- The conditional I-branch result does not require the proposed 4-state Luck closure. It does not establish full-system stability for all parameter/sign domains.


## UPN source refinement — H9 semantics and recurrence indexing

- `UPN_GI_SOURCE_RECONCILIATION_R1.md` records UPN-REPORT Sections 4.5–4.6.
- H9 is semantically described as a 9w1 analogy for stability/harmonization; its mathematical mapping, units, domain, dependencies and time law remain unprovided.
- M4 is semantically described as a 4w5 analogy for creativity/whimsy; no calibrated mathematical mapping is provided.
- UPN Section 4.6 explicitly writes the current-step `Luck(t)` and `R_macro(t)` recurrence inputs. This supports the same-step conditional I-branch bound, subject to the report's partial-Branch provenance limitation.
- The full `gamma(t)` expression remains format-damaged; no reconstruction is made.

## Exact I-branch solution and feedback boundaries

- `GI_STATE_SPACE_DIMENSION_AUDIT_R1.md` now records the exact non-autonomous recurrence solution \(I_t=q^tI_0+\varepsilon_2\sum_{k=0}^{t-1}q^{t-1-k}(\alpha E_k+\delta D_k)\), with \(q=1+\varepsilon_2\beta\).
- For non-negative E/D contributions, \(\alpha,\delta\ge0\), \(\beta>0,\varepsilon_2>0\), and \(I_0>0\), the sum is non-negative and the exponential lower bound follows; positivity of each later I state follows by induction, so it need not be assumed separately.
- The audit records the \(\beta=0\) additive-input boundary and the \(\beta<0\), \(0<q<1\) contraction-only case; neither is overgeneralized to arbitrary external forcing.
- Regression tests now compare iterative output to the closed-form sum and exercise \(\beta=0\) and \(\beta<0\) boundaries.

- The exact solution gives \(I_t=q^tI_0+\varepsilon_2\sum_{k=0}^{t-1}q^{t-1-k}(\alpha E_k+\delta D_k)\), \(q=1+\varepsilon_2\beta\). The sufficient lower-bound assumptions require non-negative E/D and positive I0; I positivity follows from the recurrence.
- ARAKR-GI-DYN-003 adds an exact-solution numerical comparison and \(\beta=0\)/\(\beta<0\) boundary tests; PR #42 and post-merge CI passed (44 tests each).

## Normalized variant R1 (approved operationalization)

- `GI_NORMALIZED_VARIANT_R1.md` records the Kapitány-approved (2026-12-08) dimensional closure:
  K0/T0 reference scales, T0 = 1 month, discrete forward-Euler Luck accumulator, dimensionless
  gains on Luck/T0, H_stability ∈ [0,1], K > 0 guard. It is a candidate operationalization, not
  the original GI specification; the conditional rho(A) > 1 instability is inherited, not resolved.
  Probe: `04_IMPLEMENTATIONS/Python/gi_dimensional_probe.py`;
  tests: `05_VALIDATION/test_gi_dimensional_probe.py`.
