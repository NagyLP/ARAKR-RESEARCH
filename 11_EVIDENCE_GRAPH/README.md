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
