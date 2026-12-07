# AI Model Parameter Research

## Research questions

1. How are model tensors represented in source checkpoints and deployment formats?
2. Which metadata is required to reconstruct a tensor exactly?
3. How can tensor order, names, shapes, dtypes, byte order, quantization metadata, and container metadata be serialized canonically?
4. How can a model fingerprint distinguish identical weights from merely similar or numerically close weights?
5. How should tokenizer files, configuration, adapters, and external assets be included in a whole-model manifest?

## Evidence and terminology

Common representations may include FP32, FP16, BF16, FP8, INT8, and packed low-bit formats. Availability and exact encoding are model- and framework-dependent; do not infer a checkpoint's actual storage dtype from a model card or runtime behavior alone.

AI weights are learned numerical parameters, not cryptographic constants and not secret cryptographic keys by default.

## Proposed pipeline (not implemented)

`Model artifacts -> format-aware parser -> canonical manifest -> canonical tensor byte stream -> SHAKE256/TupleHash digest`

Before implementation, define:

- Supported source formats and versions.
- Tensor ordering and naming rules.
- Endianness and exact byte representation.
- Quantization scales, zero points, group sizes, and packing order.
- Treatment of NaN payloads, signed zero, sparse tensors, and metadata.
- Inclusion/exclusion rules for tokenizer, configuration, adapters, and external files.
- Test vectors and at least one independent parser.

No model fingerprint has been executed or independently verified in this repository yet.

## MASTER-R1 Section 7 traceability

See [MASTER-R1 Section 7 — AI Parameters and Cryptography Traceability](MASTER_R1_SECTION_7_TRACEABILITY.md) for a source-to-repository matrix, implementation status, and a carefully qualified comparison of SHA-256d, SHAKE256-1024, and TupleHash256-1024.

Current status: AI model-weight hashing is a proposed pipeline only. No real model checkpoint has been canonically serialized or fingerprinted. AI hypothesis generation and the integrated AI–GI–CRYPTO architecture remain research directions, not running subsystems.

## Cross-track note: CPU timing-jitter entropy

See [AI-Parameter Integrity and CPU Timing-Jitter Entropy — R1](../02_CRYPTOGRAPHY/CPU_CLOCK_JITTER_ENTROPY_RESEARCH_R1.md) for the distinction between:
- AI parameter fingerprints as deterministic model identity / integrity data; and
- CPU execution-time jitter as a candidate NIST-classified non-physical entropy source; direct oscillator/PLL phase-noise measurement is a separate physical-source hypothesis. AI-generated public parameter sets are a third, distinct research direction and require independent cryptanalysis.

The model fingerprint is public context or domain separation in the hybrid proposal. It is not counted as entropy and is not treated as a cryptographic key.

The five longer-horizon workstreams are tracked separately in the [ARAKR Research Roadmap R1](../09_RESEARCH_PROPOSALS/ARAKR_RESEARCH_ROADMAP_R1.md). In particular, AI model-weight fingerprinting, AI-generated public cryptographic parameters and the integrated AI–GI–CRYPTO architecture are three distinct directions with different completion gates.
