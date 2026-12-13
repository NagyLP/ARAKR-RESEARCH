# Bitcoin Address, Public-Key and ECDLP Boundaries R1

**Document ID:** ARAKR-BTC-ECDLP-POINCARE-R1  
**Date:** 2026-12-13 (Europe/Budapest)  
**Classification:** TECHNICAL REFERENCE / TERMINOLOGY CORRECTION  
**Purpose:** Keep Bitcoin address decoding, hash-preimage questions, elliptic-curve discrete logarithms and the Poincare theorem distinct.

## 1. Three different recovery problems

The expression "Bitcoin address decryption" is ambiguous. At least three distinct mathematical tasks may be intended:

1. **Address decoding:** decode the address string into its version, witness version/program or payload and checksum. This is a reversible encoding/parsing task, not a cryptographic inversion.
2. **Public-key or script recovery from a hash commitment:** e.g. find a public key whose HASH160 equals a P2PKH/P2WPKH payload, or a script whose SHA-256 equals a P2WSH witness program. This is a hash-preimage problem.
3. **Private-key recovery from a known public key point:** solve the secp256k1 elliptic-curve discrete logarithm problem.

These tasks are not interchangeable. An address does not generally contain a recoverable private key.

## 2. secp256k1 and ECDLP

Bitcoin's traditional ECDSA and BIP340 Schnorr signatures use the secp256k1 elliptic curve. Its curve equation is:

    y^2 = x^3 + 7  over F_p

For a valid secret scalar d and fixed base point G, the corresponding public point is:

    Q = dG.

The forward scalar multiplication is efficient. Given G and Q, finding d is the elliptic-curve discrete logarithm problem:

    ECDLP: Given G and Q, find d such that Q = dG.

The private scalar is in the range 1 <= d < n, where n is the order of the base point subgroup. The public point may be serialized in compressed or x-only form depending on the protocol.

This is a group-theoretic problem on secp256k1. It is not "SHA-256 decryption" and it is not the Poincare conjecture.

Primary reference:
- BIP340, Schnorr Signatures for secp256k1: https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki
- BIP340 explicitly states the ECDLP hardness assumption in its security discussion and specifies secp256k1's field and curve equation.

## 3. What common output types reveal

An address is an encoding of a spending condition, not a universal serialization of a private key or even necessarily of a public key.

### P2PKH

The output commits to HASH160 of a public-key serialization:

    HASH160(pubkey) = RIPEMD160(SHA256(pubkey)).

The address payload is a public-key hash. Decoding the address reveals this hash, not the original public key or private key.

### P2WPKH

BIP141 defines a version-0 20-byte witness program as P2WPKH. When spent, the witness supplies a public key and signature, and HASH160(pubkey) must match the 20-byte witness program.

### P2WSH

BIP141 defines a version-0 32-byte witness program as P2WSH. When spent, SHA256(witnessScript) must match the 32-byte witness program. This commits to a script, not directly to one private key.

### P2TR / Taproot

BIP341 defines a version-1 32-byte witness program interpreted as a public key according to BIP340. This is an x-only output public key. It is not the secret scalar.

Thus, whether the public key is already exposed depends on the output type and transaction history. For a hash-committed address, attempting to recover an unknown public key has a hash-preimage layer before ECDLP can even be applied. For a revealed public key point, the private-key problem is ECDLP.

Primary references:
- BIP141: https://github.com/bitcoin/bips/blob/master/bip-0141.mediawiki
- BIP341: https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki
- BIP340: https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki

## 4. Why this is not the Poincare conjecture

The Poincare conjecture is a theorem in topology. Its modern statement is:

    Every closed, simply connected 3-manifold is homeomorphic to the 3-sphere S^3.

It was proved by Grigori Perelman using Ricci-flow methods as part of the proof of Thurston's geometrization conjecture.

The Poincare theorem concerns the global topology of three-dimensional manifolds. ECDLP concerns the inverse of scalar multiplication in a finite elliptic-curve group. The shared word "elliptic" does not make the subjects equivalent:
- elliptic curves are algebraic curves and groups used in number theory and cryptography;
- Ricci flow and the Poincare theorem concern Riemannian geometry and topology.

Authoritative background:
- Clay Mathematics Institute, Poincare Conjecture: https://www.claymath.org/millennium/poincare-conjecture/

## 5. Generic classical work factors

The secp256k1 base-point subgroup order n is approximately 2^256. Generic discrete-logarithm algorithms such as Pollard rho require O(sqrt(n)) group operations. Thus the classical generic baseline is approximately 2^128 elliptic-curve group operations, not 2^128 SHA evaluations and not a wall-clock duration.

RFC 6090, Section 10, records the O(sqrt(n)) generic Pollard-rho work factor and its parallelization property: https://www.rfc-editor.org/rfc/rfc6090.html. BIP340 specifies the secp256k1 group parameters and the ECDLP hardness assumption: https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki.

For ideal hash-function preimage work, the generic scale is approximately 2^160 trials for a fixed 160-bit HASH160 target and approximately 2^256 trials for a fixed 256-bit SHA-256 target. These are idealized work-factor estimates, not measured runtimes or claims of a practical attack. Do not confuse a hash collision search (birthday scale) with a preimage search for one specified target.

This generic work factor is not a claim that every address requires ECDLP:
- P2PKH/P2WPKH hash commitments first hide the public-key serialization behind HASH160. The hash-preimage task is distinct.
- P2WSH commits to a script hash, not directly one public key.
- P2TR exposes the x-only output public key, so the private-key problem is directly an ECDLP instance for that output key.

## 6. Two-sided search and meet-in-the-middle limits

The equation Q=dG can be split algebraically, but splitting the scalar does not remove the generic square-root work factor.

For example, write d=a+2^k b. Then:

    Q = aG + b(2^k G).

A classical baby-step/giant-step construction can match the two sides. With a balanced split for a roughly 256-bit subgroup order, the generic scale is approximately 2^128 elliptic-curve group operations and approximately 2^128 stored group elements for the large table. The memory requirement is itself prohibitive in practice.

Pollard rho also has expected generic work O(sqrt(n)) ≈ 2^128 group operations, but uses substantially less memory. Parallel distinguished-point variants can reduce elapsed wall-clock time with more processors; they do not turn two workers into a lower-exponent algorithm or remove the total generic work requirement.

Therefore:
- one AI evaluating candidate scalars d and another trying to reason backward from Q does not create new mathematical information;
- a genuine meet-in-the-middle split is possible in principle, but its generic classical time/memory tradeoff remains at the 2^128 scale;
- parallel workers may distribute work, but parallelism is not the same as reducing the total number of group operations;
- if the address only exposes a HASH160 commitment, the hidden public-key preimage problem is a separate layer before the ECDLP instance is even available.

Algorithm references:
- Handbook of Applied Cryptography, Section 3.6, Algorithm 3.56 (baby-step/giant-step; O(sqrt(n)) operations and O(sqrt(n)) stored group elements): https://www.apprendre-en-ligne.net/crypto/bibliotheque/HAC/about/chap3.pdf
- RFC 6090, Section 10 (Pollard rho, negligible storage and parallelization): https://www.rfc-editor.org/rfc/rfc6090.html

This is a high-level complexity boundary, not a practical key-recovery procedure. No address-targeted search or private-key recovery is implemented in ARAKR.

## 7. ARAKR workstream boundary

Keep the following modules separate:

| Problem | Mathematical object | ARAKR line |
|---|---|---|
| SHA-256 compression analysis | 32-bit word map with feed-forward | CL-007 |
| HASH160 / SHA-256 preimage | Cryptographic hash preimage | SHA-02 / separate hash analysis |
| secp256k1 private-key recovery | ECDLP in a finite elliptic-curve group | Bitcoin / ECC research |
| Poincare theorem | Topological classification of closed simply connected 3-manifolds | General mathematics; not Bitcoin key recovery |

A SHA-256 differential or bidirectional model does not solve ECDLP. An elliptic-curve group algorithm does not invert HASH160. No Poincare-topology method is implied by the Bitcoin key equations.

No private-key recovery, address inversion or cryptographic break is claimed by this document.
