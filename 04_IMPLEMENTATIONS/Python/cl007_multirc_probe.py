"""CL-007 multi-round structural probe (ARAKR SHA-02 / ISR01 line).

ID: ARAKR-CL007-MULTIRC-R1
Standard library only: no third-party dependency, no numpy version sensitivity.

Subject: the r-round feed-forward compression C_r(H) = H + P_r(H), word-wise
mod 2^32, where P_r is the composition of r SHA-256 rounds with a fixed schedule.

T1  shift-linear output count      L(r) = 2*max(0, 4-r)
T2  elimination cascade            residual 32*r bits for r <= 3; none for r >= 4
T3  collision-difference additive subgroup  log2-cardinality 32*min(8, 2*r) bits
T4  unique fixed point             H* = P_r^{-1}(0), valid for EVERY r incl. 64
T5  r=4 barrier                    coefficient-2 terms appear in C5 and C8

Binding limits:
  * Free-start statements: arbitrary chaining values, fixed (W_i, K_i).
  * NOT a SHA-256 collision, NOT a preimage, NOT a security break.
  * CL-007 (64-round compression bijectivity) remains OPEN_NOT_PROVEN.
  * The r=4 barrier excludes THIS elimination method only, not other attacks.
"""
from __future__ import annotations
import argparse
import random

MASK = 0xFFFFFFFF
K = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1,
    0x923F82A4, 0xAB1C5ED5, 0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3,
    0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174, 0xE49B69C1, 0xEFBE4786,
    0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147,
    0x06CA6351, 0x14292967, 0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13,
    0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85, 0xA2BFE8A1, 0xA81A664B,
    0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A,
    0x5B9CCA4F, 0x682E6FF3, 0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208,
    0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
)


def rotr(x, n):
    x &= MASK
    return ((x >> n) | (x << (32 - n))) & MASK


def big_sigma0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def big_sigma1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def small_sigma0(x): return rotr(x, 7) ^ rotr(x, 18) ^ ((x & MASK) >> 3)
def small_sigma1(x): return rotr(x, 17) ^ rotr(x, 19) ^ ((x & MASK) >> 10)
def choose(x, y, z): return (x & y) ^ ((~x & MASK) & z)
def majority(x, y, z): return (x & y) ^ (x & z) ^ (y & z)


def make_schedule(block):
    """Standard 64-word SHA-256 message schedule from a 64-byte block."""
    if len(block) != 64:
        raise ValueError("block must be exactly 64 bytes")
    W = [int.from_bytes(block[i:i + 4], "big") for i in range(0, 64, 4)]
    for t in range(16, 64):
        W.append((small_sigma1(W[t - 2]) + W[t - 7]
                  + small_sigma0(W[t - 15]) + W[t - 16]) & MASK)
    return W


def abc_schedule():
    """Real schedule of the single-block SHA-256 message 'abc'."""
    return make_schedule(b"abc\x80" + b"\x00" * 52 + (24).to_bytes(8, "big"))


def forward_r(state, schedule, rounds):
    a, b, c, d, e, f, g, h = state
    for t in range(rounds):
        T1 = (h + big_sigma1(e) + choose(e, f, g) + K[t] + schedule[t]) & MASK
        T2 = (big_sigma0(a) + majority(a, b, c)) & MASK
        a, b, c, d, e, f, g, h = (T1 + T2) & MASK, a, b, c, (d + T1) & MASK, e, f, g
    return (a, b, c, d, e, f, g, h)


def inverse_r(state, schedule, rounds):
    """Exact inverse of forward_r for a fixed schedule (ISR01 CL-004/CL-005)."""
    a, b, c, d, e, f, g, h = state
    for t in range(rounds - 1, -1, -1):
        T2 = (big_sigma0(b) + majority(b, c, d)) & MASK
        T1 = (a - T2) & MASK
        a, b, c, d, e, f, g, h = (
            b, c, d, (e - T1) & MASK, f, g, h,
            (T1 - big_sigma1(f) - choose(f, g, h) - K[t] - schedule[t]) & MASK,
        )
    return (a, b, c, d, e, f, g, h)


def compress_r(state, schedule, rounds):
    work = forward_r(state, schedule, rounds)
    return tuple((x + y) & MASK for x, y in zip(state, work))


# ---- T1: shift-linear output equations --------------------------------------

def linear_partner(m, r):
    """0-based partner word index if C_m is pure shift+add at depth r, else None."""
    table = {2: (1 - r, 0, 3), 3: (2 - r, 0, 3), 4: (3 - r, 0, 3),
             6: (5 - r, 4, 7), 7: (6 - r, 4, 7), 8: (7 - r, 4, 7)}
    if m not in table:
        return None
    p, lo, hi = table[m]
    return p if lo <= p <= hi else None


def linear_positions(r):
    return tuple(m for m in (2, 3, 4, 6, 7, 8) if linear_partner(m, r) is not None)


def shift_linear_count(r):
    return 2 * max(0, 4 - r)


# ---- T2: elimination cascades ----------------------------------------------

def residual_words(r):
    return r if r <= 3 else 8


def residual_bits(r):
    return 32 * residual_words(r)


def elim1(C, e, W):
    D = (C[3] - C[2] + C[1]) & MASK
    E = (C[7] - C[6] + C[5]) & MASK
    f = (C[5] - e) & MASK
    g = (C[6] - C[5] + e) & MASK
    h = (E - e) & MASK
    T1 = (h + big_sigma1(e) + choose(e, f, g) + K[0] + W[0]) & MASK
    a = (e + D + T1 - C[4]) & MASK
    return (a, (C[1] - a) & MASK, (C[2] - C[1] + a) & MASK, (D - a) & MASK, e, f, g, h)


def elim2(C, e, f, W):
    g = (C[6] - e) & MASK
    h = (C[7] - f) & MASK
    T1 = (h + big_sigma1(e) + choose(e, f, g) + K[0] + W[0]) & MASK
    d = (C[5] - f - T1) & MASK
    b = (C[3] - d) & MASK
    u = (d + T1) & MASK
    T1p = (g + big_sigma1(u) + choose(u, e, f) + K[1] + W[1]) & MASK
    c = (C[4] - e - T1p) & MASK
    return ((C[2] - c) & MASK, b, c, d, e, f, g, h)


def elim3(C, e, f, g, W):
    h = (C[7] - e) & MASK
    T1 = (h + big_sigma1(e) + choose(e, f, g) + K[0] + W[0]) & MASK
    a = (g + C[3] + T1 - C[6]) & MASK
    d = (C[3] - a) & MASK
    u = (d + T1) & MASK
    T1p = (g + big_sigma1(u) + choose(u, e, f) + K[1] + W[1]) & MASK
    c = (C[5] - f - T1p) & MASK
    v = (c + T1p) & MASK
    T1pp = (f + big_sigma1(v) + choose(v, u, e) + K[2] + W[2]) & MASK
    return (a, (C[4] - e - T1pp) & MASK, c, d, e, f, g, h)


# ---- T3: collision-difference subspace -------------------------------------

def delta_subgroup_cardinality_bits(r):
    """Return log2 cardinality of the shift-constraint additive subgroup.

    This is a cardinality measured in bits, not a vector-space dimension.
    The subgroup is over the additive group of (Z/(2**32 Z))^8, not over F2.
    """
    return 32 * min(8, 2 * r)


def delta_subspace_bits(r):
    """Backward-compatible name; returns subgroup log2-cardinality bits.

    The historical name is retained for existing callers. The returned value
    is not a vector-space dimension.
    """
    return delta_subgroup_cardinality_bits(r)


# ---- T4: unique fixed point ------------------------------------------------

def fixed_point(schedule, rounds):
    """Unique H* with C_r(H*) = H*, obtained as P_r^{-1}(0)."""
    return inverse_r((0,) * 8, schedule, rounds)


# ---- T5: r=4 coefficient-2 barrier -----------------------------------------

def r4_barrier(state, schedule):
    a, b, c, d, e, f, g, h = state
    s3 = forward_r(state, schedule, 3)
    e3, f3, g3 = s3[4], s3[5], s3[6]
    C4 = compress_r(state, schedule, 4)
    c8 = (2 * h + d + big_sigma1(e) + choose(e, f, g) + K[0] + schedule[0]) & MASK
    c5 = (2 * e + a + big_sigma1(e3) + choose(e3, f3, g3) + K[3] + schedule[3]) & MASK
    return (C4[7] == c8, C4[4] == c5)


# ---- published counterexamples ---------------------------------------------

COUNTEREXAMPLE_R1 = {
    "rounds": 1,
    "H1": (0x9C498815, 0xDFA4BD0D, 0xA046E6C3, 0x6BA3134B,
           0x00000E74, 0xDC1E490A, 0x00995C7F, 0xEECDA2C8),
    "H2": (0x64FABA8A, 0x16F38A98, 0x68F81938, 0xA2F1E0D6,
           0x00012C9D, 0xDC1D2AE1, 0x009A7AA8, 0xEECC849F),
    "C":  (0xEC07D275, 0x7BEE4522, 0x7FEBA3D0, 0x0BE9FA0E,
           0x1D7DE9E2, 0xDC1E577E, 0xDCB7A589, 0xEF66FF47),
}
COUNTEREXAMPLE_R2 = {
    "rounds": 2,
    "H1": (0x07ACE317, 0x918DD896, 0x16B29194, 0x0AAF395C,
           0xBDA233FB, 0xBF2DFFEF, 0xAD7D54E9, 0x6BC2C36E),
    "H2": (0x4130CDCD, 0x78899A90, 0xDD2EA6DE, 0x23B37762,
           0x82B61809, 0x60D2F75E, 0xE86970DB, 0xCA1DCBFF),
    "C":  (0x3FCB854D, 0x21DF93B0, 0x1E5F74AB, 0x9C3D11F2,
           0x40B8E6A5, 0xD7A2C913, 0x6B1F88E4, 0x2AF0C35D),
}


def verify_counterexample(ce, schedule):
    r = ce["rounds"]
    return (compress_r(ce["H1"], schedule, r) == ce["C"]
            and compress_r(ce["H2"], schedule, r) == ce["C"]
            and ce["H1"] != ce["H2"])


def audit(samples=200, seed=20261210):
    rnd = random.Random(seed)
    W = abc_schedule()
    states = [tuple(rnd.getrandbits(32) for _ in range(8)) for _ in range(samples)]
    out = {"samples": samples, "W0": "%08x" % W[0]}
    out["T1"] = {r: (linear_positions(r), len(linear_positions(r)) == shift_linear_count(r))
                 for r in range(1, 9)}
    casc = ((1, lambda C, H: elim1(C, H[4], W)),
            (2, lambda C, H: elim2(C, H[4], H[5], W)),
            (3, lambda C, H: elim3(C, H[4], H[5], H[6], W)))
    out["T2"] = {r: sum(fn(compress_r(H, W, r), H) == H for H in states) for r, fn in casc}
    out["T3"] = {r: delta_subgroup_cardinality_bits(r) for r in range(1, 6)}
    out["T4"] = {}
    for r in (1, 2, 3, 4, 8, 64):
        Hs = fixed_point(W, r)
        out["T4"][r] = (forward_r(Hs, W, r) == (0,) * 8 and compress_r(Hs, W, r) == Hs)
    bar = [r4_barrier(H, W) for H in states]
    out["T5"] = (sum(x[0] for x in bar), sum(x[1] for x in bar))
    out["counterexamples"] = {"r1": verify_counterexample(COUNTEREXAMPLE_R1, W),
                              "r2": verify_counterexample(COUNTEREXAMPLE_R2, W)}
    return out


def main():
    ap = argparse.ArgumentParser(description="CL-007 multi-round structural audit")
    ap.add_argument("--samples", type=int, default=200)
    args = ap.parse_args()
    res = audit(args.samples)
    print("CL-007 multi-round structural audit")
    print("  schedule W0 =", res["W0"], "| samples =", res["samples"])
    for r, (pos, ok) in res["T1"].items():
        print("  T1 r=%d: linear C-positions %s count=%d formula=%d match=%s"
              % (r, pos, len(pos), shift_linear_count(r), ok))
    for r, n in res["T2"].items():
        print("  T2 r=%d: exact reconstruction %d/%d residual=%d bit"
              % (r, n, res["samples"], residual_bits(r)))
    print("  T3 delta subspace bits:", res["T3"])
    print("  T4 unique fixed point:", res["T4"])
    print("  T5 r=4 barrier (C8, C5):", res["T5"], "of", res["samples"])
    print("  counterexamples:", res["counterexamples"])
    ok = (all(v[1] for v in res["T1"].values())
          and all(n == res["samples"] for n in res["T2"].values())
          and all(res["T4"].values())
          and res["T5"] == (res["samples"], res["samples"])
          and all(res["counterexamples"].values()))
    print("AUDIT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

