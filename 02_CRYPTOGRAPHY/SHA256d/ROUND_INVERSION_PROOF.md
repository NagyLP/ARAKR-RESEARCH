# SHA-256 Round Inversion — ISR01-PO03-R1

**Document ID:** ISR01-PO03-R1  
**Classification:** DERIVATION  
**Status:** DERIVATION SPECIFIED; implementation tests executed locally; independent mathematical review pending

## 1. Objective

Prove that one SHA-256 working-state round is bijective over the 256-bit state space when its message-schedule word W and round constant K are fixed.

This document does not claim that a complete SHA-256 compression function is bijective in its initial chaining value. It does not claim digest inversion or recovery of an unknown message.

## 2. Domain and forward transformation

Let

\[
S=(a,b,c,d,e,f,g,h)\in(\mathbb Z/2^{32}\mathbb Z)^8.
\]

Every component is a 32-bit word. Let W and K be fixed elements of \(\mathbb Z/2^{32}\mathbb Z\).

Define

\[
T_1=h+\Sigma_1(e)+Ch(e,f,g)+K+W,
\]
\[
T_2=\Sigma_0(a)+Maj(a,b,c),
\]

with all arithmetic modulo \(2^{32}\).

The SHA-256 round is

\[
R_{W,K}(S)=(a',b',c',d',e',f',g',h'),
\]

where

\[
\begin{aligned}
a'&=T_1+T_2, & b'&=a, & c'&=b, & d'&=c,\\
e'&=d+T_1, & f'&=e, & g'&=f, & h'&=g.
\end{aligned}
\]

The Boolean and rotation functions are the SHA-256 functions specified in NIST FIPS 180-4 §4.1.2.

## 3. Explicit inverse

Given any output state \(S'=(a',b',c',d',e',f',g',h')\), with the same fixed W and K, reconstruct:

\[
a=b',\quad b=c',\quad c=d',
\]
\[
e=f',\quad f=g',\quad g=h'.
\]

Then calculate

\[
T_2=\Sigma_0(a)+Maj(a,b,c),
\]
\[
T_1=a'-T_2,
\]
\[
d=e'-T_1,
\]
\[
h=T_1-\Sigma_1(e)-Ch(e,f,g)-K-W.
\]

All operations are in \(\mathbb Z/2^{32}\mathbb Z\). This defines one predecessor for every output state.

## 4. Existence and uniqueness

**Existence.** Every reconstructed word is defined by modular additions, subtractions, Boolean operations and rotations on 32-bit words. No division or modular multiplicative inverse is used. Thus a predecessor exists for every 256-bit output state.

**Uniqueness.** The output components \(b',c',d',f',g',h'\) uniquely determine \(a,b,c,e,f,g\). Those values uniquely determine T2. Given T2, \(a'\) uniquely determines T1. Given T1, \(e'\) uniquely determines d. Finally, fixed W and K and recovered e,f,g uniquely determine h. No output has two distinct predecessors.

Therefore, for every fixed pair (W,K), \(R_{W,K}\) is a bijection on \((\mathbb Z/2^{32}\mathbb Z)^8\).

## 5. Composition of 64 fixed rounds

Let the schedule and constants be fixed sequences \(W_0,\ldots,W_{63}\) and \(K_0,\ldots,K_{63}\). Each round is bijective. A finite composition of bijections is bijective. Hence the 64-round working-state transformation before feed-forward is bijective for every fixed schedule. Its inverse applies the 64 inverse rounds in reverse order with the matching W and K values.

The implementation and both inverse identities are in 04_IMPLEMENTATIONS/Python/sha256_round_inverse.py and 05_VALIDATION/test_sha256_round_inverse.py:

\[
R^{-1}_{W,K}(R_{W,K}(S))=S,
\qquad
R_{W,K}(R^{-1}_{W,K}(S'))=S'.
\]

The fixed-schedule 64-round implementation tests both directions as well.

## 6. Feed-forward: the inference that must not be made

For a fixed message block M, let \(R_M(H)\) denote the final 64-round working state when the initial chaining state is H. The compression mapping is

\[
C_M(H)=H+R_M(H).
\]

The addition map \((x,y)\mapsto x+y\) is bijective in x if y is fixed, and in y if x is fixed. This fact alone does **not** prove that \(H\mapsto H+R_M(H)\) is bijective, because the second operand depends on H.

The logical gap has a simple counterexample on \(\mathbb Z/2^{32}\mathbb Z\). Let \(P(x)=-x\). P is bijective, while

\[
x+P(x)=0
\]

is constant and therefore not bijective. This disproves the general inference “P bijective implies x+P(x) bijective”. It is **not** a counterexample to the specific SHA-256 compression function.

Consequently:
- the one-round bijection is established;
- the fixed-schedule 64-round working-state bijection is established;
- feed-forward addition is invertible when one operand is independently fixed;
- complete SHA-256 compression bijectivity in its initial chaining state for a fixed block is **not established by this proof**.

The specific compression question remains open unless a separate proof or concrete counterexample is produced. Do not mark CL-007 accepted from this derivation.

## 7. Explicit non-claims

This derivation does not establish:
- recovery of an unknown message block;
- practical inversion of an arbitrary SHA-256 digest;
- recovery of an arbitrary SHA-256d preimage;
- a weakness in SHA-256;
- bijectivity of feed-forward compression as a function of its initial chaining state;
- cryptographic security or insecurity.

## 8. Required tests and observed local result

Coverage includes:
- all 64 fixed SHA-256 round constants with deterministic W values;
- zero, all-ones, alternating-bit and boundary-value states;
- 2,048 deterministic random single-round states and arbitrary output states;
- both inverse identities;
- fixed 64-round schedule inversion in both directions;
- 64-word message-schedule length;
- Genesis C1 compression state;
- selected SHA-256 known-answer examples (empty message, abc and a multi-block message);
- padding-boundary messages of 0, 1, 55, 56, 63, 64, 65, 119, 120, 127, 128 and 129 bytes compared with Python hashlib;
- Genesis SHA-256 and SHA-256d reference values;
- input type and 32-bit range validation.

Local execution: 9 tests passed for round inversion, selected SHA-256 examples and Genesis references. GitHub Actions validation is tracked separately by the PR. Local tests do not constitute independent external proof review.

## 9. Acceptance gates

Mathematical acceptance of the single-round theorem requires independent review of the algebra. Implementation acceptance requires reproducible tests and exact 32-bit arithmetic. Acceptance of CL-007 requires a separate complete-compression proof or counterexample; it is outside the acceptance scope of CL-004 and CL-005.

## 10. Normative reference

NIST, FIPS PUB 180-4, Secure Hash Standard:
- §3.2: 32-bit words and addition modulo \(2^{32}\);
- §4.1.2: SHA-256 Boolean and sigma functions;
- §6.2: SHA-256 64-word message schedule and 64 rounds.

Official publication: https://doi.org/10.6028/NIST.FIPS.180-4


## 11. NIST publication-status check — 2026-12-07

The SHA-256 definition used here remains referenced to **NIST FIPS PUB 180-4**, especially §§3.2, 4.1.2 and 6.2. The current NIST Hash Functions publications index lists FIPS 180-4 as **Final**. The official index checked for this note does not list a published or public-draft FIPS 180-5 replacement.

NIST announced on 2023-03-07 that it had decided to revise FIPS 180-4. The announced scope included removing SHA-1, incorporating applicable material from SP 800-107, improving editorial quality and updating references. That announcement stated the revision effort had not yet begun and would follow the normal draft-for-public-comment process. The later publication index still identifies FIPS 180-4 as Final; do not cite FIPS 180-5 as an issued standard unless NIST subsequently publishes it.

Status sources (checked 2026-12-07):
- NIST FIPS 180-4 publication record: https://csrc.nist.gov/pubs/fips/180-4/upd1/final
- NIST Hash Functions publications index: https://csrc.nist.gov/Projects/Hash-Functions/publications
- NIST decision to revise FIPS 180-4 (2023-03-07): https://csrc.nist.gov/News/2023/decision-to-revise-fips-180-4

This is a bibliographic status note only. It does not alter the SHA-256 algorithm, the proof assumptions, or the proof boundary stated above.
