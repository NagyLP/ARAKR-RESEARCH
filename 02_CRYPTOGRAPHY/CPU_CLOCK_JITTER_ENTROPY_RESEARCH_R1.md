# AI-Parameter Integrity and CPU Timing-Jitter Entropy — R1

**Date:** 2026-12-05  
**Baseline for R2 correction:** master at 209e2120a43489eab0b7da6b54947ce34e1f5e80 (post-PR #51)  
**Source attachment reviewed:** Gemini(1).docx, 7 pages  
**Evidence status:** SOURCE_FACT + DERIVATION + HYPOTHESIS + OPEN_QUESTION  
**Implementation status:** RESEARCH NOTE ONLY — no ARAKR hardware entropy source or new cipher is implemented.

## 1. Executive conclusion

The two directions have different, complementary roles:

1. **CPU execution-time jitter** is a candidate *non-physical* entropy source in the NIST SP 800-90B classification used by Jitterentropy. It is hardware-dependent timing variability measured while fixed operations execute against a high-resolution timer. It is not the same thing as measuring physical oscillator/PLL phase noise or directly reading the live CPU core frequency.
2. **AI model parameters** are useful as a deterministic model identity / integrity input once checkpoint contents have a canonical serialization. A hash of weights does not turn the weights into a source of entropy or a cryptographic key.
3. **Hybrid candidate:** use an assessed entropy source (which may be classified as physical or non-physical) to seed a standard DRBG; use a canonical AI-model fingerprint as public context or a domain-separation value when deriving model-bound keys. The model fingerprint must not be counted as additional entropy.

This architecture is more defensible than treating neural-network weights as secret keys or creating a bespoke cipher directly from observed CPU frequency changes.

## 2. What the attached source contributes

The attachment proposes a relationship among CPU clock period, jitter, temperature, electrical power, and electromagnetic interference (EMI). It also proposes first-order dynamic models for temperature and EMI.

### Useful ideas present in the source

- Clock timing can be affected by changing physical and operational conditions.
- Temperature and EMI can be treated as dynamic state variables, rather than as fixed constants.
- The model should be parameterized by the actual CPU and operating conditions.
- The source explicitly identifies measurement and experimental validation as further work.

These are useful starting points for an instrumentation model. They do **not** establish cryptographic entropy, unpredictability, or resistance to an attacker.

### Defects that must be corrected before implementation

**A. Symbol collision.** The source uses T for both clock period and CPU temperature. It also uses T0 for a nominal period and a reference temperature in different equations. These quantities need distinct symbols and units.

**B. Unproven Gaussian assumption.** J = σN(0,1) assumes a Gaussian jitter distribution. No measurements, autocorrelation analysis, stationarity evidence, or conditional min-entropy estimate are supplied. A normal-looking histogram would not, by itself, prove cryptographic unpredictability.

**C. Circular / ambiguous period equation.** T = 1/f + σN(0,1) + α(T-T0) + β·EMI reuses T ambiguously and does not clearly distinguish a nominal period, measured period, environmental correction, and residual noise.

**D. Incorrect finite-time solution of the thermal ODE.** The attachment gives:

~~~text
dΘ/dt = k1·P - k2·(Θ - Θa)
~~~

For constant heat input P, the solution with initial temperature Θ(0) is:

~~~text
Θ(t) = Θa
     + (Θ(0) - Θa)·exp(-k2·t)
     + (k1·P/k2)·(1 - exp(-k2·t))
~~~

The attachment's later expression omits the exponential transient and initial condition. Its expression resembles a limiting steady-state contribution, not the general finite-time solution.

**E. EMI model is only phenomenological.** The proposed dEMI/dt = k3·P - k4·EMI is a possible first-order approximation, but the source does not establish that total CPU power is a sufficient predictor of EMI. Switching activity, package/board layout, voltage regulation, clocking, measurement location, and external interference may matter. The equation requires an explicitly defined EMI observable and calibration.

**F. Energy label.** E = P·T has units of joules when P is watts and T seconds. It therefore represents energy consumed over one clock period (if power is treated as constant), not total CPU energy consumption. Total energy over an interval is ∫P(t)dt.

**G. Frequency and time-counter distinction.** An operating-system-visible timestamp counter is not necessarily the live core clock. Intel documents constant-TSC behavior where timestamp ticks remain uniform even while core frequency changes; it recommends performance-monitoring logic to determine average core frequency. Therefore, a TSC delta must not automatically be interpreted as a direct measurement of instantaneous CPU clock frequency.

## 3. Corrected candidate state model

This is a research model for measurement and fitting, not a validated entropy model.

Use distinct symbols:

- τn: measured duration of clock interval n, in seconds.
- τref: reference period under a documented operating condition.
- Θ(t): CPU/package temperature, in kelvin or degrees Celsius (choose one consistently).
- Θa: ambient/reference temperature.
- Pheat(t): heat-generating power, in watts.
- M(t): a defined EMI measurement, for example field strength in V/m at a specified sensor location.
- V(t): supply voltage, in volts.
- ηn: residual timing variation after the measurable deterministic effects have been modelled.

### 3.1 Thermal state

Retain the source's first-order structure, but define parameters and units:

~~~text
dΘ/dt = a·Pheat(t) - b·(Θ - Θa)
~~~

Here a has units K/(W·s), and b has units s⁻¹. For constant Pheat, use the solution in Section 2D. In a more physically explicit thermal RC model, heat capacity and thermal conductance should be measured or fitted rather than hidden in arbitrary constants.

### 3.2 EMI state

A candidate first-order model is:

~~~text
dM/dt = c·uEMI(t) - d·M(t)
~~~

The driving term uEMI must be defined from a measurable physical input, such as a specified switching-activity proxy or measured field. Do not assume it equals total CPU power without validation.

### 3.3 Period and phase error

A candidate environmental model is:

~~~text
τn = τref
   + kΘ·(Θn - Θref)
   + kV·(Vn - Vref)
   + kM·Mn
   + ηn
~~~

The coefficients must carry units that make every additive term seconds. This is a fitted model, not an assertion that all processors expose these variables to software.

For period jitter, define the accumulated time error xn relative to an ideal reference clock:

~~~text
xn = tn - (t0 + n·τref)
τn = τref + xn - x(n-1)
fn = 1 / τn
~~~

This separates a period measurement from the accumulated phase/time error. Whether a platform exposes a sufficiently fine and trustworthy measurement of these quantities is hardware- and counter-dependent.

The residual ηn is **not** automatically random or unpredictable. It may contain correlated deterministic effects, scheduler noise, interrupts, cache/memory effects, hypervisor behavior, or measurement artifacts. Entropy credit is permitted only after source-specific assessment.

## 4. Cryptographic interpretation of CPU timing jitter

A relevant existing design family already exists: Jitterentropy gathers execution-time variations using a high-resolution timer while fixed software operations execute. The Linux kernel exposes a CPU Jitter Non-Deterministic RNG configuration and describes it as a source intended to seed a deterministic RNG, not as a cryptographic whitener. The current Jitterentropy maintainer manual (version 3.4.0, dated 2026-07-29) characterizes its noise source as software-based: the measured entropy is associated with execution-time variation of the conditioning operation and the high-resolution timer. The manual attributes timing variation to CPU-component synchronization and wait states; it explicitly says this source does not depend on physical environmental properties such as temperature or voltage/current. This is materially different from directly measuring oscillator/PLL phase noise.

NIST SP 800-90B specifies design and validation requirements for entropy sources, including min-entropy estimation and health testing. Its purpose is to assess the source before its output is combined with a deterministic generator. It is not enough to pass generic randomness tests on a byte stream.

NIST certificate E117 (2024-02-09) records JENT v2.2.0 as a **Non-Physical** source for three listed Xeon/Rocky Linux combinations. Its public-use document reports 57.9947 bits of entropy per 64-bit output. The raw-data table reports platform-specific min-entropy values of 2.929234, 4.083602, and 3.241812 bits per 8-bit sample; the document also reports a restart-test minimum of 1 bit. These are not transferable entropy claims for arbitrary CPUs or this ARAKR project. A later NIST certificate, E354 (2026-08-26), records JENT v3.4.0 as Non-Physical with a 256-bit full-entropy output for one listed environment: Rocky Linux 9 on Intel Xeon E3-1270 v6 (Kaby Lake). Its reuse status is restricted to the vendor. This is strong evidence for that assessed implementation/environment, not a universal CPU guarantee.

### Recommended architecture

~~~text
CPU execution-time jitter
        |
        v
raw timestamp-delta samples
        |
        v
SP 800-90B source assessment
(non-IID / restart analysis as applicable)
        |
        v
startup + continuous health tests
        |
        v
approved / reviewed conditioner
        |
        v
SP 800-90A DRBG
        |
        v
cryptographic key material
~~~

Rules:

- Do not use raw timestamp values or their low bits directly as keys.
- Do not assume all bits of a timestamp delta contain entropy.
- Do not infer entropy from a uniform histogram or NIST SP 800-22 results alone.
- Estimate min-entropy for the actual source and operating envelope; repeat restart and health testing.
- Treat virtual machines and timestamp emulation as separate operating conditions. The JENT v3.4.0 manual argues that timing jitter can persist under common virtualization arrangements, but that is not a blanket guarantee for every hypervisor or timer implementation; evaluate the exact target environment.
- On health-test failure, inhibit entropy output or fail closed according to the source design.
- Prefer an established, reviewed entropy-source implementation and standard DRBG over a bespoke clock-derived cipher.

## 4A. Direct oscillator / PLL phase noise — a separate research track

The attachment's emphasis on clock-period change can be interpreted in two different ways:

1. **Execution-time jitter:** measure the duration of a fixed operation using a high-resolution timer. This is the established Jitterentropy approach described above and is classified as non-physical in the cited NIST certificates.
2. **Physical clock-source phase noise:** directly measure phase/frequency fluctuations of an oscillator or clock-generation circuit (for example, a reference oscillator or accessible clock output) with suitable calibrated instrumentation.

These are not interchangeable. An invariant timestamp counter can tick at a fixed rate while the CPU core changes operating frequency. Conversely, observing frequency-state changes (DVFS/P-states/turbo) does not by itself establish unpredictable entropy: the changes may be workload- or policy-driven and can be externally influenced or predicted.

A physical oscillator/PLL path therefore needs its own hardware access path, calibrated reference, phase-noise/time-interval measurements, adversary model, source-specific min-entropy assessment, and health tests. The CPU's internal core clock is commonly not exposed as a direct, user-readable signal. RDTSCP/TSC deltas alone must not be presented as direct core-clock phase-noise measurements.

The proposed ARAKR experiment should keep separate columns for:
- timestamp delta / measured execution duration;
- available hardware frequency counters (where supported);
- independent reference-clock or external phase-noise observations (only where instrumentation is available);
- temperature, voltage, and load as explanatory covariates.

Only raw noise from a separately assessed source receives entropy credit. Frequency, temperature, and workload telemetry are initially explanatory measurements, not credited entropy.

## 4B. Separate CPU frequency telemetry: APERF / MPERF

Timing-jitter sampling and effective-frequency telemetry must be recorded as separate channels.

### Intel APERF / MPERF

On supported Intel processors, CPUID.06H:ECX[0] indicates the presence of the P-state hardware-coordination feedback counters:

- IA32_MPERF: MSR 0xE7.
- IA32_APERF: MSR 0xE8.

The counters are per logical processor and count performance only while that logical processor is in C0. Intel specifies that **only the APERF/MPERF ratio has an architectural meaning**, not the individual raw counter values. For a measurement window:

```text
delta_APERF = APERF_end - APERF_start
delta_MPERF = MPERF_end - MPERF_start
relative_effective_performance = delta_APERF / delta_MPERF
```

Converting this ratio into an absolute frequency requires the correct platform-specific reference frequency and interpretation. Do not hard-code a generic base clock or equate the ratio to a universal GHz value. Both counter reads should be closely paired; account for wraparound, per-logical-CPU scope, and C0-only counting. Access to the MSRs is normally mediated by privileged operating-system code or a supported performance-monitoring interface.

### Linux observation path

When Linux uses the Intel `intel_pstate` driver in active mode, the `power:pstate_sample` trace event can expose fields including `mperf`, `aperf`, `tsc`, and `freq`. This is a driver- and mode-specific diagnostic path, not a portable Linux guarantee. The generic `power:cpu_frequency` event may report a requested/scaling state and must not automatically be treated as a direct physical clock measurement.

Example from the Linux kernel documentation:

~~~text
cd /sys/kernel/tracing/
echo 1 > events/power/pstate_sample/enable
echo 1 > events/power/cpu_frequency/enable
cat trace
~~~

This requires tracefs access and appropriate privileges; the `pstate_sample` event is available only when `intel_pstate` operates in active mode.

### Security interpretation

APERF/MPERF and frequency trace events are **telemetry**, not entropy. They are valuable for correlating timestamp jitter with the processor's performance state and workload. A DVFS transition can be caused by predictable load, firmware policy, thermal limits, or power-management decisions; its occurrence is not automatically unpredictable or secret.

The probe should therefore keep at least three distinct observations:

1. RDTSCP elapsed ticks around the fixed workload.
2. APERF/MPERF or supported equivalent performance telemetry over the same time window.
3. Environmental and workload covariates (temperature, package power, utilization, interrupts, cache/memory activity).

Do not subtract a predicted frequency estimate from the TSC delta and declare the residual to be entropy. The residual still needs a source model, attacker analysis, min-entropy estimation, restart assessment, and health tests.

For AMD processors, use the relevant AMD architecture manual and feature checks; do not assume Intel CPUID bits or MSR semantics can be copied verbatim to another vendor.

## 4C. What the current NIST CPU-jitter certificates establish

The NIST CMVP records provide strong evidence that CPU execution-time jitter can be used in validated entropy-source implementations, including multiple processor families. They do **not** certify the ARAKR probe or transfer their entropy estimates to a different machine or measurement loop.

Examples:

| Certificate | Implementation | NIST classification | Listed validated environments |
|---|---|---|---|
| E28 | Userspace Standalone CPU Time Jitter RNG 3.4.0, internal timer | Non-Physical | Intel Xeon Silver 4215R, AMD EPYC 7371, Ampere Altra Q80-30, IBM z15, IBM POWER10 |
| E127 | Userspace CPU Time Jitter RNG 3.4.0 user space | Non-Physical | Intel Xeon Platinum 8259CL, AWS Graviton, Intel Xeon Gold 5512U |
| E280 | AWS-LC CPU Jitter RNG 3.6.3 | Non-Physical | Intel Cascade Lake, Intel Sapphire Rapids, Intel Ice Lake, AMD EPYC Genoa, AWS Graviton4 |

The E127 and E28 public-use documents describe 256-bit full-entropy conditioned output blocks for the listed configurations; the sources collect timing variations from defined code/memory-access operations and apply conditioning and health tests. E280 is a separate AWS-LC implementation/version. These results demonstrate that the general execution-time-jitter method is not limited to one x86 CPU family, but the vendor, implementation version, timer path, operating system, and exact operational environment remain part of the validation boundary.

**Critical interpretation:** “256 bits of full entropy per 256-bit output block” is a statement about the assessed source and its specified conditioning pipeline in its listed environment. It does not mean an individual TSC delta, a clock transition, or every raw time sample contains 256 bits of entropy. The ESV certificates are also vendor-specific; the NIST records list restricted reuse.

The ARAKR measurement probe remains a raw-instrumentation tool only. It has no NIST source validation, no approved entropy estimate, no SP 800-90B health tests, and no DRBG output.

## 5. AI parameters: useful cryptographic role and limits

### Useful role: model identity and integrity

The Section 7 direction already recorded in the repository remains appropriate:

~~~text
model artifacts
  -> format-aware parser
  -> canonical manifest
  -> canonical tensor byte stream
  -> TupleHash256 (fixed output, L=1024)
  -> model fingerprint
  -> signed provenance record (when authenticity is required)
~~~

The fingerprint can identify an exact checkpoint/configuration artifact and bind it into a protocol or key-derivation context. Canonical serialization must include exact tensor names/order, shapes, dtype encodings, byte order, quantization data, and agreed rules for tokenizer/configuration/adapters/assets.

A digest proves content identity relative to a trusted expected digest. It does not prove who published the model. Authenticate the manifest with a digital signature or another appropriate authentication mechanism.

### Research direction: AI-synthesized cryptographic parameter sets

This is distinct from fingerprinting model weights. An AI system may generate or search for a **public, versioned parameter set** for a separately specified cryptographic construction. Potential examples include candidate S-box tables, permutation parameters, round constants, or constrained parameters for a standardized construction where parameter selection is permitted.

The model is only a candidate generator. The resulting parameter set must be frozen and tested independently of the model that generated it. At minimum:

- Define the primitive and exact parameter schema before candidate generation.
- Enforce required structural properties (for an S-box, for example: bijectivity, differential distribution, linear approximation bounds, algebraic degree, and relevant boomerang properties).
- Evaluate diffusion, invertibility, symmetry, weak-key/weak-parameter classes, and known attack surfaces for the complete construction.
- Run differential, linear, algebraic, related-key, implementation, and side-channel analyses as relevant to the primitive.
- Compare against established standards and public cryptanalytic baselines.
- Publish the parameter set and deterministic generation procedure; retain exact seeds and model/version provenance where appropriate.
- Require independent implementations and review. AI-generated novelty is not evidence of security.

A public parameter set does not become secret because an AI generated it. A model that changes cryptographic parameters dynamically per message or session introduces a larger, harder-to-audit attack surface unless the complete adaptive protocol is specified and independently analyzed. This route is researchable, but it does not justify replacing a standard cipher with a neural network.

### Unsupported role: weights as entropy or as a key by themselves

A large number of parameters does not imply a corresponding amount of min-entropy. Learned weights are produced by a training process and may be public, copied, fine-tuned, reconstructed in part, or otherwise exposed. A deterministic fingerprint of those weights remains deterministic. Hashing cannot manufacture entropy that was not present in the input.

A recent 2026-11-09 arXiv preprint, *ML Models Are Not Ciphers*, specifically studies why trained neural-network weights and operations differ from conventional cipher structures under power-analysis assumptions. It is a preprint, not a cryptographic standard, but reinforces the need not to equate hidden model weights with cipher keys.

AI may propose parameter sets or hypotheses for cryptographic research. It cannot certify their security. Proposed parameters still require a public specification, mathematical analysis, implementation review, known-answer tests, independent implementations, and attack evaluation.

## 6. Hybrid ARAKR candidate

The two tracks can be combined without confusing their security roles:

~~~text
Entropy side:
  assessed jitter source -> conditioner -> standard DRBG

Identity side:
  canonical model/checkpoint manifest -> TupleHash fingerprint

Binding side:
  standard KDF(
      DRBG-derived secret,
      context = protocol_version || model_fingerprint || purpose
  )
~~~

The model fingerprint is public context / domain separation. It binds a derived key to a model version or deployment profile but contributes **zero claimed entropy**. The secret input must still come from a cryptographically sound source.

This is a candidate composition only. It is not a new cipher and is not implemented in the repository.

## 7. Experimental plan and acceptance gates

### Phase A — measurement validity

Record, for every run:

- CPU vendor, family/model/stepping, microcode, BIOS/UEFI, motherboard and memory.
- OS/kernel, hypervisor/virtualization status, timer source, CPU affinity, thread migration policy.
- TSC capability and invariance, available performance counters, effective core-frequency measurement method.
- Governor/P-state policy, turbo, C-states, power profile, voltage controls, temperature and ambient conditions.
- Idle/load profile, memory working set, background processes, interrupt load, and measurement-loop source revision.

Do not infer core frequency from an invariant TSC. Where possible, compare timestamp deltas with hardware performance-monitoring counters.

### Phase B — raw entropy collection

- Preserve raw timing deltas before conditioning.
- Collect long consecutive sequences and independent restart sequences.
- Repeat on idle, load, thermal transitions, different CPU cores, and supported power states.
- Test native execution and virtualization separately.
- Assess non-IID behavior where applicable; estimate min-entropy conservatively.
- Run startup and continuous health tests, including source-specific failure tests.

A sample count, output bit length, Shannon entropy estimate, or statistical-test pass is not by itself a min-entropy claim.

### Phase C — reference comparison

Compare the ARAKR measurement harness against the established Jitterentropy implementation on the same host and conditions. The first target is reproducible raw-data collection and entropy assessment, not a custom RNG output. The ARAKR harness must not claim equivalence to JENT's internal source or certification merely because it records timestamp deltas.

### Phase D — AI model identity

Separately define and test the canonical model manifest. Compute the same fingerprint in two independent implementations. Confirm that:
- identical model artifacts produce identical fingerprints;
- a one-bit tensor or metadata change changes the fingerprint;
- reordered source containers normalize only when the canonical schema says they are semantically identical;
- signatures authenticate the publisher and manifest.

### Acceptance gates

Do not claim a CPU entropy source is usable until its measured min-entropy, operating envelope, health tests, failure behavior, and independent reproduction are archived. Do not claim model-bound cryptographic security until canonical serialization and key provenance are specified and tested.

## 8. Verdict

| Candidate | Current assessment | Appropriate role |
|---|---|---|
| CPU timing jitter | Established design family; device-specific entropy assessment required | Entropy input / DRBG seeding |
| CPU nominal-frequency changes alone | Not established as an entropy source | Measured operating-state feature, not key material by default |
| AI weight fingerprint | Strongly plausible with canonical serialization; no ARAKR checkpoint implementation yet | Integrity, identity, provenance binding |
| AI weights as standalone cryptographic key | Unsupported by parameter count or learned status | Do not use without a separately proven key-generation construction |
| AI + assessed jitter | Promising complementary architecture | Entropy from jitter; model hash as public context/domain separation |

**Decision:** advance CPU timing-jitter as a distinct entropy-source research track; continue AI weights as an integrity/fingerprint track. Do not merge the two into a custom cipher and do not claim cryptographic security before source assessment and tests.

No SHA-03 or ARAKR training lock is changed by this note.

## 9. References

1. User-supplied source: Gemini(1).docx, pages 1–7 (CPU-period, jitter, temperature, EMI, energy, and cosmological analogy proposals).
2. NIST SP 800-90B, *Recommendation for the Entropy Sources Used for Random Bit Generation*: https://csrc.nist.gov/pubs/sp/800/90/b/final
3. NIST SP 800-90B Non-Proprietary Public Use Document, *Kernel CPU Time Jitter*, v2.2.0 (2023-11-02): https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/entropy/E117_PublicUse.pdf
4. Jitterentropy Library, design and operational considerations: https://github.com/smuellerDD/jitterentropy-library
5. Stephan Müller, *CPU Time Jitter Based Non-Physical True Random Number Generator*, Jitterentropy v3.4.0 manual, 2026-07-29: https://chronox.de/jent/releases/3.6.0/CPU-Jitter-NPTRNG-v3.4.0.pdf
6. NIST CMVP Entropy Certificate E117 (JENT v2.2.0, 2024-02-09): https://csrc.nist.gov/projects/cryptographic-module-validation-program/entropy-validations/certificate/117
7. NIST CMVP Entropy Certificate E354 (JENT v3.4.0, 2026-08-26): https://csrc.nist.gov/projects/cryptographic-module-validation-program/entropy-validations/certificate/354
8. Linux kernel CPU Jitter RNG configuration: https://github.com/torvalds/linux/blob/master/crypto/Kconfig
9. NIST SP 800-90B final and current errata note: https://csrc.nist.gov/pubs/sp/800/90/b/final
10. NIST CMVP Entropy Certificate E28 (Userspace Standalone CPU Time Jitter RNG 3.4.0): https://csrc.nist.gov/projects/cryptographic-module-validation-program/entropy-validations/certificate/28
11. NIST CMVP Entropy Certificate E127 (Userspace CPU Time Jitter RNG 3.4.0 user space): https://csrc.nist.gov/projects/cryptographic-module-validation-program/entropy-validations/certificate/127
12. NIST CMVP Entropy Certificate E280 (AWS-LC CPU Jitter RNG 3.6.3): https://csrc.nist.gov/projects/cryptographic-module-validation-program/entropy-validations/certificate/280
13. NIST E127 public-use document, CPU Time Jitter RNG 3.4.0 user space: https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/entropy/E127_PublicUse.pdf
14. NIST E28 public-use document, Standalone CPU Time Jitter RNG 3.4.0: https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/entropy/E28_PublicUse.pdf
15. Intel SDM Vol. 3B, Section 14.2, APERF/MPERF counters: https://www.intel.com/content/dam/www/public/us/en/documents/manuals/64-ia-32-architectures-software-developer-vol-3b-part-2-manual.pdf
16. Linux kernel `intel_pstate` documentation, diagnostics and trace events: https://docs.kernel.org/admin-guide/pm/intel_pstate.html
17. Intel, *64 and IA-32 Architectures Software Developer's Manual*, TSC frequency and constant-TSC behavior (October 2024): https://cdrdv2-public.intel.com/835781/325462-sdm-vol-1-2abcd-3abcd-4.pdf
18. Qaiss et al., *ML Models Are Not Ciphers: Power Analysis for Weight Extraction Is Harder Than You Think*, arXiv:2611.12532, 2026-11-09 (preprint): https://arxiv.org/abs/2611.12532


## 10. Implementation status update — 2026-12-07

The repository now has a reproducible measurement-instrumentation path and is adding a separate descriptive analysis layer:

- `04_IMPLEMENTATIONS/Cpp/cpu_timing_probe.cpp` records RDTSCP TSC deltas around a deterministic memory-access workload.
- `05_VALIDATION/validate_cpu_timing_probe.py` checks the CSV schema, timestamp arithmetic and metadata sidecar.
- Development branch `research/cpu-timing-analysis-r1` adds `05_VALIDATION/analyze_cpu_timing_probe.py`, which emits descriptive statistics, AUX diagnostics and SHA-256 checksums for the raw CSV and metadata sidecar.
- Seven targeted analyzer unit tests passed in the local development environment; GitHub CI validation of the branch is pending.

The analyzer does **not** estimate min-entropy, test cryptographic randomness, perform an SP 800-90B assessment, condition samples, or generate random/key material. It does not convert TSC ticks into core cycles or direct oscillator phase-noise measurements. No sample from the Kapitány's own PC is recorded by this implementation update. No earlier NIST certificate or platform-specific entropy result is transferred to ARAKR.


### PR #54 integration evidence

PR #54 merged the analyzer implementation to master at `b0a6b6c1feaa80115b51187006e0e866410c1466`. Its Python research suite, analyzer-enabled CPU timing smoke, SHA-02, full-header and TupleHash PR workflows all completed successfully. The follow-up PR #55 changes documentation only; it does not alter the analyzer. Descriptive timing output still carries no entropy or cryptographic security claim.
