# Central Evidence Graph

**Status:** MANDATORY for new research claims and model versions  
**Rule:** 00_COMMAND/RESEARCH_LIFECYCLE_EVIDENCE_CONTINUITY_R1.md  
**Scope:** cross-track provenance and evidence continuity; not a replacement for the negative-results archive.

## Canonical files

- EVIDENCE_NODES.csv — stable identifiers and metadata for claims, inputs, patterns, models, derivations, implementations, tests, runs, artifacts, reviews and PR history.
- EVIDENCE_EDGES.csv — typed directed relationships between node IDs.

## Required trace

For each material claim, connect as applicable:

original data/input → observed pattern → model/specification → mathematical derivation → implementation → test → execution run → output artifact/checksum → review.

A purely mathematical claim may not have empirical data; use its exact axioms, domain, fixed input and derivation as source nodes and state why a data node is not applicable. A model version must link to its parent version and preserve the original evidence links. A new interpretation must not rewrite the prior one.

## Identity and integrity

- Node IDs are stable and never reused for a different object.
- A changed claim, model, test or artifact gets a new node/version; historical nodes remain.
- canonical_path_or_url must point to an existing repository path or a real URL.
- commit_sha, run_id and artifact_sha256 are only populated when the exact value is evidenced.
- Use NOT_RECORDED, NOT_PERFORMED or NOT_APPLICABLE when appropriate. Do not replace missing evidence with a nearby CI run.
- A later regression run is linked as a regression check, not relabelled as the original discovery run.
- Edges must reference node IDs present in EVIDENCE_NODES.csv.

## Current seeded records

CL-022 and CL-024 are entered as bounded one-round and two-round reduced-compression counterexamples. Their later CI checks are regression evidence only. The original discovery-run IDs and raw campaign artifact checksums are not present in the preserved repository record and are deliberately marked NOT_RECORDED. Independent mathematical review remains pending. Neither result establishes a full 64-round SHA-256 compression collision or a SHA-256/SHA-256d digest attack.

The graph is a provenance index, not a certificate of truth. Structural CI checks do not replace mathematical review.


## CL-007 64-round five-minute solver repeat

The graph contains a separate TEST / RUN / ARTIFACT lineage for experiment ARAKR-CL007-64R-GLOBAL-5MIN-20261213. It links the unchanged complete 512-bit model and fixed padded-abc schedule to the prior 60-second baseline and the new five-minute execution. Run #49152680714 returned UNKNOWN/timeout (300,000 ms configured; 304,267.892 ms wrapper elapsed). Artifact #16692358980 was locally rehashed; ZIP digest 2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4. The 719,331-byte formula digest remained c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa. This is inconclusive solver evidence and does not change CL-007's OPEN_NOT_PROVEN status.

## CL-007 fixed-target r=3 residual model R1

A separate claim/model/implementation/test/run/artifact lineage is registered for ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214. The frozen target is C0=C3(H0) under the padded-abc schedule. The solver variables are the three r=3 free words only; the five eliminated output coordinates are exact identities from the existing reconstruction. The query contains 96 symbolic bits and excludes the known free tuple. It is not the 448-bit unpinned T3 differential query. Run #49190652514 is recorded as INCONCLUSIVE/UNKNOWN-timeout; artifact #16708206428 is uploaded and its ZIP digest is independently rehashed.

## CL-007 2-adic scalar method R1

The evidence graph separately indexes the scalar congruence routine and tests. The method is restricted to isolated linear congruences over Z/(2^n Z) and a supplied Smith-diagonal form. No general Smith matrix reduction or SHA solver constraint pruning is claimed.

## SHA-256d hierarchical graph model R1

A separate claim/model/implementation/test lineage is registered for ARAKR-SHA256D-GRAPH-MODEL-R1. It represents the two nested SHA-256 invocations as a typed DAG and defines a local Boolean tensor-factor catalogue. The Genesis 80-byte header is the fixed conformance input; R1 expects three compression modules and 192 round nodes. The graph is operation-level only: no full tensor contraction, solver speedup, or cryptanalytic claim is made. Run and artifact nodes remain PLANNED until CI executes.
