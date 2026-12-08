
# CL-007-T01 — Unique Fixed Point of SHA-256 Compression

**Project:** ARAKR-RESEARCH  
**Research track:** SHA-02  
**Claim ID:** CL007-T01  
**Revision:** R1  
**Classification:** MATHEMATICAL DERIVATION  
**Status:** PROVEN, conditional on ISR01  
**Date:** 2026-12-08

---

## 1. Abstract

This document proves that, for every fixed 512-bit message block,
the SHA-256 compression mapping has exactly one fixed point in
its 256-bit chaining-state domain, provided the 64-round
working-state transformation is bijective.

The result follows from the bijectivity of the SHA-256 round
transformation for a fixed message schedule.

This theorem does NOT establish that the complete compression
mapping is bijective.

## 2. Domain and notation

Let:

    R = Z / 2^32 Z

and let:

    G = R^8

The elements of G are eight-word SHA-256 states.

All additions and subtractions are performed independently
in R, i.e. modulo 2^32.

Let M be a fixed 512-bit message block.

Its SHA-256 message schedule is:

    W_M = (W_0, ..., W_63)

The round constants are:

    K = (K_0, ..., K_63)

Both W_M and K are fixed throughout this proof.

Define:

    P_M : G -> G

as the 64-round SHA-256 working-state transformation.

Define the compression mapping:

    C_M(H) = H + P_M(H)

where addition is componentwise in G.

## 3. Assumption inherited from ISR01

ISR01 establishes that each SHA-256 round is invertible
when its message word and round constant are fixed.

The round transformation is therefore a bijection on G.

Since a composition of bijections is a bijection:

    P_M = R_63 o ... o R_1 o R_0

is a bijection on G.

This is the only substantive assumption required below.

## 4. Theorem CL007-T01

For every fixed 512-bit message block M, there exists exactly
one state H* in G such that:

    C_M(H*) = H*

### Proof

By definition:

    C_M(H) = H + P_M(H)

A state H is a fixed point precisely when:

    H + P_M(H) = H

Subtract H from both sides in the additive group G:

    P_M(H) = 0_G

Because P_M is bijective, every element of G has exactly
one preimage.

In particular, the zero element has exactly one preimage.

Therefore there exists exactly one H* such that:

    P_M(H*) = 0_G

Substitution gives:

    C_M(H*) = H* + 0_G = H*

Existence is established.

For uniqueness, suppose H_1 and H_2 are both fixed points.

Then:

    P_M(H_1) = 0_G
    P_M(H_2) = 0_G

Since P_M is injective:

    H_1 = H_2

Therefore the fixed point exists and is unique.

QED.

## 5. Constructive characterization

The unique fixed point is:

    H* = P_M^(-1)(0_G)

This is an exact mathematical characterization.

It does not imply that computing H* is inexpensive.
It does, however, provide an exact construction using
the inverse round transformation.

## 6. Important distinction: fixed point versus bijectivity

The theorem establishes:

    exists exactly one H*: C_M(H*) = H*

It does NOT establish:

    C_M is injective

It does NOT establish:

    C_M is surjective

It does NOT establish:

    C_M is bijective

The compression collision condition is:

    C_M(H_1) = C_M(H_2)

which is equivalent to:

    H_1 + P_M(H_1) = H_2 + P_M(H_2)

and therefore:

    P_M(H_1) - P_M(H_2) = H_2 - H_1

For H_1 != H_2, proving that this equation has no solutions
would establish injectivity.

The unique fixed-point theorem does not rule out such solutions.

## 7. Scope

The theorem applies to:

- Every fixed 512-bit block M.
- Every 256-bit initial chaining state H.
- The SHA-256 compression transformation.
- The mathematical 64-round working-state permutation.

The theorem does not directly establish a property of:

- SHA-256 padding as a complete message-processing operation.
- SHA-256d.
- Bitcoin Proof-of-Work.
- The complete hash function.
- Collision resistance.
- Preimage resistance.

## 8. Computational corroboration

The accompanying vector file contains two test cases:

1. All-zero 512-bit message block.
2. All-one 512-bit message block.

For each test case:

    P_M(H*) = 0_G

and:

    C_M(H*) = H*

The accompanying Python test independently evaluates the
forward and inverse round transformations.

Computational tests corroborate the implementation.
They are not substitutes for the universal mathematical proof.

## 9. Claim disposition

| Claim | Status |
|---|---|
| One SHA-256 round is bijective | PROVEN via ISR01 |
| 64-round P_M is bijective | PROVEN via composition |
| A fixed point exists | PROVEN |
| The fixed point is unique | PROVEN |
| Compression is injective | OPEN |
| Compression is bijective | OPEN |

## 10. Final statement

CL007-T01 is established under the ISR01 bijectivity result.

The main CL-007 question remains open.

No claim of a SHA-256 compression inversion, collision,
or cryptographic weakness is made.

