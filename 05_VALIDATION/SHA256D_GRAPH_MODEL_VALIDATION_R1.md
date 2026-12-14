# SHA-256d Graph Model R1 — Validation Protocol

**Experiment ID:** ARAKR-SHA256D-GRAPH-MODEL-20261214  
**Status before CI:** PREREGISTERED / IMPLEMENTED ON BRANCH / EXECUTION PENDING  
**Classification:** MODEL-CONFORMANCE TEST, NOT CRYPTANALYSIS

## Frozen scope

The initial executable graph is a hierarchical, typed DAG. It models the original message and its padding, each compression block, the 64-word schedule, the 64 sequential round transformations, feed-forward, big-endian digest serialization, and the outer SHA-256 padding/compression. Local Boolean tensor factors are metadata specifications; R1 does not expand or contract the full bit-level tensor network.

## Acceptance checks

- Padding boundary lengths and exact bit-length field.
- 64 schedule words per block and first known abc schedule words.
- Unique graph node IDs, resolved edge endpoints and acyclicity.
- Exactly 64 round nodes per compression module.
- Bitcoin Genesis 80-byte header: 2 inner blocks + 1 outer block = 3 compression modules = 192 round nodes.
- Raw Genesis digest equals the canonical 32-byte SHA-256d result; displayed hash equals its byte-reversed representation.
- Standard-library-only implementation; no new dependency.

## Interpretation

A passing test establishes that the R1 graph builder's declared structural data and known-answer binding agree with the specified checks. It does not establish that tensor contraction is efficient, that the graph has been independently reviewed, or that SHA-256/SHA-256d is weak or invertible.

The graph's value field on the final digest node is annotation from the independent reference digest routine. The graph model in R1 is a dependency representation; it is not itself a second independent SHA-256 evaluator.
