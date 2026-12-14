# SHA-256d Hierarchical Computation Graph and Local Tensor Factors — R1

**Model ID:** ARAKR-SHA256D-GRAPH-MODEL-R1  
**Classification:** PROPOSED_ARCHITECTURE + EXACT REPRESENTATION SPECIFICATION  
**Status:** R1 model and graph builder submitted for CI conformance; external graph/tensor review pending  
**Parent reference:** SHA-02 Bitcoin Core v27.0, commit d82283950f5ff3b2116e705f931c6e89e5fdd0be

## 1. Purpose and boundary

This document defines the first explicit hierarchical directed-acyclic computation graph for SHA-256d: SHA256d(M)=SHA256(SHA256(M)).

The graph makes message padding, block chaining, schedule expansion, round transitions, feed-forward, digest serialization and the second hash's dependency explicit. It is a representation of the standard algorithm, not a replacement hash function, attack, cryptanalytic shortcut, or security claim.

The first version uses operation-level round nodes connected to word-level schedule and state nodes. A local Boolean tensor-factor catalogue describes the bit-level relations from which a future expanded factor graph could be built. The complete tensor network is not contracted in R1.

## 2. Exact functional definition

Let the SHA-256 word ring be R32 = Z/(2^32 Z).

For each 64-byte padded message block B_j, let W_0...W_63 be its message schedule, and let S_0=H_in be the eight-word initial working state.

For 0 <= t < 64:

T1_t = h_t + Sigma1(e_t) + Ch(e_t,f_t,g_t) + K_t + W_t mod 2^32

T2_t = Sigma0(a_t) + Maj(a_t,b_t,c_t) mod 2^32

S_(t+1) = (T1_t+T2_t, a_t, b_t, c_t, d_t+T1_t, e_t, f_t, g_t).

The compression output is the feed-forward sum:

H_out[i] = H_in[i] + S_64[i] mod 2^32, for i=0,...,7.

The message schedule starts from sixteen big-endian 32-bit block words. For t >= 16:

W_t = sigma1(W_(t-2)) + W_(t-7) + sigma0(W_(t-15)) + W_(t-16) mod 2^32.

The padding operator for an input byte string X of bit length L=8|X| is:

Pad(X) = X || 80_hex || 00^k || BE64(L),

where k is the smallest nonnegative integer for which the padded length is a multiple of 64 bytes.

The first digest serializes the final eight state words in big-endian order. The outer SHA-256 starts from the standard IV and independently pads the 32-byte inner digest. This outer input always occupies one 64-byte block.

## 3. Hierarchical graph

The graph is a typed directed acyclic graph G=(V,E,tau_V,tau_E,lambda), where vertices are typed computational modules or intermediate values, directed edges carry producer-to-consumer dependencies, and lambda stores fixed parameters and port semantics.

### 3.1 Top-level modules

1. message_bytes: exact input byte sequence.
2. inner_padding: exact SHA-256 padding of the original message.
3. inner_block[j]: each 64-byte padded inner block.
4. compression[j]: one SHA-256 compression subgraph per inner block.
5. inner_digest_serialization: big-endian serialization of the final inner chaining state.
6. outer_padding: padding of exactly 32 digest bytes.
7. outer_block[0]: the one 64-byte outer block.
8. outer_compression: one further SHA-256 compression subgraph from the standard IV.
9. final_digest_serialization: big-endian final 32-byte digest.

The dependency between the two hash invocations is explicit: the inner digest-serialization node feeds the outer-padding node. The two hash invocations are not merged into one opaque compression node.

### 3.2 Compression subgraph

Each compression module contains one initial eight-word state node, 64 schedule-word nodes W_0...W_63, 64 ordered round nodes, and one feed-forward node.

For expanded schedule words, the graph has edges from W_(t-2), W_(t-7), W_(t-15), W_(t-16) to W_t. Each round node R_t depends on the previous round state R_(t-1), its schedule word W_t, and the fixed constant K_t. The first round depends on the initial state. The feed-forward node depends on both the initial state and round-63 output.

A feed-forward node's output is the next block's initial chaining state for the inner hash. The outer hash starts from the standard IV, not from the inner final state; the inner final state is first serialized to digest bytes and padded as the outer message.

## 4. Bitcoin Genesis instantiation

The Bitcoin block header is 80 bytes. Its first SHA-256 invocation therefore has two compression blocks:

- block 0: first 64 header bytes;
- block 1: remaining 16 header bytes plus SHA-256 padding and the 640-bit message length.

The inner digest is 32 bytes. The outer invocation has one compression block:

- block 0: 32 digest bytes, 0x80, 23 zero bytes, and the 256-bit message length.

Hence the graph must contain exactly 3 compression modules and 192 round transitions.

The known raw Genesis SHA-256d digest is:

6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000

The conventional displayed block hash reverses the raw digest byte order:

000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f

The graph-builder tests compare the raw digest with Python's independently implemented hashlib double-SHA256 and the stored Core reference. This verifies the known-answer dataflow instantiation; it does not mean that graph contraction itself computed the digest.

## 5. Local Boolean tensor-factor catalogue

A tensor factor is an indicator relation T_g over Boolean indices:

T_g(x_1,...,x_n,y) = 1 when y=g(x_1,...,x_n), and 0 otherwise.

The R1 catalogue contains the following local relations:

| Factor | Arity | Exact relation |
|---|---:|---|
| XOR2 | 3 | z = x XOR y |
| AND2 | 3 | z = x AND y |
| NOT1 | 2 | z = NOT x |
| CH3 | 4 | z = (x AND y) XOR ((NOT x) AND w) |
| MAJ3 | 4 | z = majority(x,y,w) |
| FULL_ADDER | 5 | x + y + carry_in = sum + 2*carry_out over {0,1} |

A 32-bit modular addition is composed from 32 full-adder factors with initial carry c_0=0. The final carry c_32 is discarded, implementing addition modulo 2^32. A right rotation is a permutation of bit wires; a right shift is a wire permutation with fixed-zero boundary factors.

The graph's round node references this local factor catalogue as its bit-level realization. R1 does not materialize every bit wire and does not claim that a tensor contraction of the complete SHA-256d network is tractable.

## 6. Semantics of tensor contraction

If every internal bit is represented by a shared Boolean index and every local factor is an exact 0/1 indicator, contraction over the nonnegative-integer semiring counts satisfying assignments for the external boundary values. A positive count establishes existence for that fixed boundary assignment; a zero count establishes no satisfying assignment only if the network includes every constraint and the contraction is exact.

A zero result over a finite field F_p is not by itself an UNSAT certificate: the number of satisfying assignments may be a positive multiple of p. A future solver bridge must use an existence-preserving semiring or separately certified exact counting, and must preserve all carry and rotation dependencies.

## 7. Executable graph schema

The Python graph builder provides deterministic SHA-256 padding and message-schedule expansion; a typed node/edge schema and stable hierarchical node identifiers; one schedule and round subgraph per compression module; exact compression chaining and inner-to-outer digest dependency; graph integrity checks; JSON and Graphviz DOT serialization; and a small tensor-factor metadata catalogue.

This is the first graph model, not yet a bit-level tensor-network compiler.

## 8. Required next refinements

1. Expand one SHA-256 round into a fully bit-indexed factor graph, first for r=1, then compare with the Python and Z3 BitVec references.
2. Materialize carry-chain factors for each modular addition and test their truth-table relation exhaustively.
3. Derive and measure graph treewidth and contraction-order bounds on reduced-round subgraphs before attempting full SHA-256d contraction.
4. Define a SAT/SMT export preserving exactly the same Boolean constraints.
5. Bind the graph module interfaces to the archived 192-record Bitcoin Genesis trace.
6. Obtain independent graph-schema and mathematical review.

## 9. Explicit non-claims

- No SHA-256 or SHA-256d weakness, collision, preimage or inversion result.
- No proof of injectivity/non-injectivity of the full 64-round compression map.
- No practical tensor-network contraction or solver speedup.
- No production-ready hash implementation.
- No accepted integrated AI–GI–CRYPTO architecture.

All source, derivation, test, run, artifact and review statuses remain separately recorded in the central Evidence Graph.
