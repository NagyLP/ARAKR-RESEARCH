"""CL-007 one-round compression injectivity probe (ARAKR SHA-02 / ISR01 line).

ID: ARAKR-CL007-PROBE-R1
Question: for FIXED (W,K), is C(H) = H + R_{W,K}(H) injective on (Z/2^32)^8 ?
Result: NO. A verified 32-bit counterexample is reproduced by this module using the
REAL SHA-256 first-round constants K0 = 0x428a2f98 and W0 = 0x61626380 ("abc" block).

Scope limits (binding):
  * ONE round only. The full 64-round compression question (CL-007) stays OPEN.
  * This is NOT a SHA-256 collision, NOT a preimage, NOT a security break.
  * The round map R itself IS bijective (ISR01 CL-004); the feed-forward sum is not.

Structural lemma (derived): if C(H1) = C(H2) then, word-wise mod 2^32,
  H1 - H2 = (d, -d, d, -d, e, -e, e, -e) for some d, e in Z/2^32.
"""
from __future__ import annotations
import argparse
import numpy as np

u = np.uint32
np.seterr(over='ignore')  # uint32 wraparound is intended arithmetic
K0 = u(0x428A2F98)          # real SHA-256 round constant 0
W0_ABC = u(0x61626380)      # real first schedule word of the "abc" message block


def rotr(x, r):
    x = np.asarray(x, dtype=np.uint32); r = u(r)
    return (x >> r) | (x << u(32 - int(r)))

def Sigma0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def Sigma1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def Ch(e, f, g): return (e & f) ^ (~e & g)
def Maj(a, b, c): return (a & b) ^ (a & c) ^ (b & c)


def round_forward(S, W=W0_ABC, K=K0):
    a, b, c, d, e, f, g, h = [u(v) for v in S]
    T1 = h + Sigma1(e) + Ch(e, f, g) + u(K) + u(W)
    T2 = Sigma0(a) + Maj(a, b, c)
    return np.array([T1 + T2, a, b, c, d + T1, e, f, g], dtype=np.uint32)


def round_inverse(Sp, W=W0_ABC, K=K0):
    ap, bp, cp, dp, ep, fp, gp, hp = [u(v) for v in Sp]
    a, b, c = bp, cp, dp
    e, f, g = fp, gp, hp
    T2 = Sigma0(a) + Maj(a, b, c)
    T1 = ap - T2
    d = ep - T1
    h = T1 - Sigma1(e) - Ch(e, f, g) - u(K) - u(W)
    return np.array([a, b, c, d, e, f, g, h], dtype=np.uint32)


def compress_one_round(S, W=W0_ABC, K=K0):
    return (np.asarray(S, dtype=np.uint32) + round_forward(S, W, K)).astype(np.uint32)


def reduction_constants(C):
    C = [u(v) for v in C]
    return (C[3] - C[2] + C[1]), (C[7] - C[6] + C[5])   # D, E


def reconstruct_state(C, e, W=W0_ABC, K=K0):
    """From C2..C8 and a chosen e, rebuild the unique candidate preimage state."""
    C = [u(v) for v in C]; e = u(e)
    D, E = reduction_constants(C)
    f = C[5] - e; g = C[6] - C[5] + e; h = E - e
    T1 = h + Sigma1(e) + Ch(e, f, g) + u(K) + u(W)
    a = e + D + T1 - C[4]
    b = C[1] - a; c = C[2] - C[1] + a; d = D - a
    return np.array([a, b, c, d, e, f, g, h], dtype=np.uint32)


def F_of_e(e, C, W=W0_ABC, K=K0):
    """Vectorised residual: F(e) must equal C1 + C5 - D for a genuine preimage."""
    C = [u(v) for v in C]; e = np.asarray(e, dtype=np.uint32)
    D, E = reduction_constants(C)
    f = C[5] - e; g = C[6] - C[5] + e; h = E - e
    T1 = h + Sigma1(e) + Ch(e, f, g) + u(K) + u(W)
    a = e + D + T1 - C[4]
    b = C[1] - a; c = C[2] - C[1] + a
    T2 = Sigma0(a) + Maj(a, b, c)
    return (e + u(2) * T1 + T2).astype(np.uint32)


def residual_target(C):
    C = [u(v) for v in C]; D, _ = reduction_constants(C)
    return C[0] + C[4] - D


def find_collision(seed=31415, n=1 << 18, W=W0_ABC, K=K0):
    """Birthday search on F(e). Any duplicate value gives two preimages of one output."""
    rng = np.random.default_rng(seed)
    tail = rng.integers(0, 2**32, size=7, dtype=np.uint64).astype(np.uint32)
    C = np.concatenate([np.zeros(1, dtype=np.uint32), tail])
    D, _ = reduction_constants(C)
    e = np.arange(n, dtype=np.uint32)
    Fv = F_of_e(e, C, W, K)
    order = np.argsort(Fv, kind="stable"); Fs = Fv[order]
    dup = np.flatnonzero(Fs[1:] == Fs[:-1])
    for i in dup:
        e1 = u(e[order[i]]); e2 = u(e[order[i + 1]])
        if e1 == e2:
            continue
        C[0] = u(Fs[i]) + D - C[4]
        H1 = reconstruct_state(C, e1, W, K); H2 = reconstruct_state(C, e2, W, K)
        if (np.array_equal(compress_one_round(H1, W, K), C)
                and np.array_equal(compress_one_round(H2, W, K), C)
                and not np.array_equal(H1, H2)):
            return {"H1": H1, "H2": H2, "C": C.copy(), "pairs": int(len(dup))}
    return None


COUNTEREXAMPLE = {
    "W": 0x61626380, "K": 0x428A2F98,
    "H1": [0x9C498815, 0xDFA4BD0D, 0xA046E6C3, 0x6BA3134B,
           0x00000E74, 0xDC1E490A, 0x00995C7F, 0xEECDA2C8],
    "H2": [0x64FABA8A, 0x16F38A98, 0x68F81938, 0xA2F1E0D6,
           0x00012C9D, 0xDC1D2AE1, 0x009A7AA8, 0xEECC849F],
    "C":  [0xEC07D275, 0x7BEE4522, 0x7FEBA3D0, 0x0BE9FA0E,
           0x1D7DE9E2, 0xDC1E577E, 0xDCB7A589, 0xEF66FF47],
}


def verify_counterexample():
    ce = COUNTEREXAMPLE
    H1 = np.array(ce["H1"], dtype=np.uint32); H2 = np.array(ce["H2"], dtype=np.uint32)
    C = np.array(ce["C"], dtype=np.uint32)
    W, K = u(ce["W"]), u(ce["K"])
    return (np.array_equal(compress_one_round(H1, W, K), C)
            and np.array_equal(compress_one_round(H2, W, K), C)
            and not np.array_equal(H1, H2))


def main() -> int:
    ap = argparse.ArgumentParser(description="CL-007 one-round compression probe")
    ap.add_argument("--seed", type=int, default=31415)
    ap.add_argument("--n", type=int, default=1 << 18)
    a = ap.parse_args()
    ok = verify_counterexample()
    print("published counterexample verifies:", ok)
    hit = find_collision(a.seed, a.n)
    if hit:
        hx = lambda S: " ".join("%08x" % int(x) for x in S)
        print("search pairs:", hit["pairs"])
        print("H1 =", hx(hit["H1"])); print("H2 =", hx(hit["H2"])); print("C  =", hx(hit["C"]))
    return 0 if (ok and hit) else 1


if __name__ == "__main__":
    raise SystemExit(main())

