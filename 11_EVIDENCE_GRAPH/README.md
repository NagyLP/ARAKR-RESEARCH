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

## CL-007 unified-fiber validation snapshot — 2026-12-13

Branch: research/cl007-unified-fiber-bijectivity-r1; implementation commit: f7153f0ae4da052b34d7030809af9b278e943f00; Python Actions run #49164341506; CPU Actions run #49164341610.

- 212 Python unit tests passed (2.106 s); finite-fiber Z3 demo and BitVec forward audit passed.
- Additional r1 and r2 T3 differential collision witnesses were found and independently recomputed through the separate Python round implementation and the Z3 BitVec forward model. They support existing claims CL-022 and CL-024 only within the fixed-schedule free-start reduced-round compression map.
- Four fixed-target r1/r2 direct/midpoint queries returned UNKNOWN/timeout at 10 s.
- The r3 T3-constrained query returned UNKNOWN/timeout at 60 s; no r3 collision is claimed.
- The complete unrestricted 512-bit r64 query returned UNKNOWN/timeout at 60 s for the same padded-abc schedule and exact formula SHA-256 as the prior baseline.
- Differential archive #16696799792, global r64 archive #16697765383 and ISR01 trace archive #16697087248 were locally rehashed; all ZIP digests match GitHub's published artifact digests.

The separately preregistered r3 96-bit fixed-target query remains PREREGISTERED / NOT_EXECUTED at this snapshot; its one-time workflow trigger is intentionally separate from ordinary documentation and repair commits. Do not infer its outcome from unit-test success.
