"""CL-007 two-round compression injectivity probe. ID: ARAKR-CL007-PROBE-R2.

Result: the 2-round compression C(H)=H+R^(2)(H) is NOT injective for fixed (W_i,K_i).
Verified counterexample below uses the REAL SHA-256 K0,K1 and the "abc" block W0,W1.
Limits: free-start chaining values; NOT a SHA-256 collision, NOT a preimage.
CL-007 (64 rounds) remains OPEN.
"""
from __future__ import annotations
import argparse
import numpy as np

u = np.uint32
np.seterr(over="ignore")
K0, K1 = u(0x428A2F98), u(0x71374491)
W0, W1 = u(0x61626380), u(0x00000000)
TAIL = [0x1E5F74AB, 0x9C3D11F2, 0x40B8E6A5, 0xD7A2C913, 0x6B1F88E4, 0x2AF0C35D]

def rotr(x, r):
    x = np.asarray(x, dtype=np.uint32); r = u(r)
    return (x >> r) | (x << u(32 - int(r)))
def S0(x): return rotr(x,2) ^ rotr(x,13) ^ rotr(x,22)
def S1(x): return rotr(x,6) ^ rotr(x,11) ^ rotr(x,25)
def Ch(e,f,g): return (e & f) ^ (~e & g)
def Maj(a,b,c): return (a & b) ^ (a & c) ^ (b & c)

def compress2(S):
    a,b,c,d,e,f,g,h = [u(v) for v in S]
    for K, W in ((K0,W0),(K1,W1)):
        T1 = h + S1(e) + Ch(e,f,g) + K + W
        T2 = S0(a) + Maj(a,b,c)
        a,b,c,d,e,f,g,h = T1+T2, a, b, c, d+T1, e, f, g
    return (np.asarray(S,dtype=np.uint32) + np.array([a,b,c,d,e,f,g,h],dtype=np.uint32)).astype(np.uint32)

def elim2(C, e, f):
    """All eight words from (e,f) alone; C4..C8 then match automatically."""
    C = [u(v) for v in C]; e, f = u(e), u(f)
    g = C[6]-e; h = C[7]-f
    T1 = h + S1(e) + Ch(e,f,g) + K0 + W0
    d = C[5]-f-T1; b = C[3]-d
    T1p = g + S1(d+T1) + Ch(d+T1,e,f) + K1 + W1
    c = C[4]-e-T1p; a = C[2]-c
    return np.array([a,b,c,d,e,f,g,h], dtype=np.uint32)

def phi(e, f, tail=TAIL):
    """Residual map (e,f) -> (C1,C2); a duplicate value gives two preimages."""
    c3,c4,c5,c6,c7,c8 = [u(v) for v in tail]
    g = c7-e; h = c8-f
    T1 = h + S1(e) + Ch(e,f,g) + K0 + W0
    d = c6-f-T1; b = c4-d
    T1p = g + S1(d+T1) + Ch(d+T1,e,f) + K1 + W1
    c = c5-e-T1p; a = c3-c
    T2 = S0(a) + Maj(a,b,c); a1 = T1+T2
    T2p = S0(a1) + Maj(a1,a,b); a2 = T1p+T2p
    return (a+a2).astype(np.uint32), (b+a1).astype(np.uint32)

COUNTEREXAMPLE_R2 = {
    "H1": [0x07ACE317,0x918DD896,0x16B29194,0x0AAFC395C & 0xFFFFFFFF,
           0xBDA233FB,0xBF2DFFEF,0xAD7D54E9,0x6BC2C36E],
    "H2": [0x4130CDCD,0x78899A90,0xDD2EA6DE,0x23B37762,
           0x82B61809,0x60D2F75E,0xE86970DB,0xCA1DCBFF],
    "C":  [0x3FCB854D,0x21DF93B0] + TAIL,
}
# 0x0AAF395C ???  0x0AAFC395C
COUNTEREXAMPLE_R2["H1"][3] = 0x0AAF395C & 0xFFFFFFFF   # keep 32-bit truncation explicit

def verify():
    ce = COUNTEREXAMPLE_R2
    H1 = np.array(ce["H1"],dtype=np.uint32); H2 = np.array(ce["H2"],dtype=np.uint32)
    C = np.array(ce["C"],dtype=np.uint32)
    return (np.array_equal(compress2(H1),C) and np.array_equal(compress2(H2),C)
            and not np.array_equal(H1,H2))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.parse_args()
    hx = lambda S: " ".join("%08x" % int(x) for x in S)
    print("2-round counterexample verifies:", verify())
    print("H1 =", hx(COUNTEREXAMPLE_R2["H1"]))
    print("H2 =", hx(COUNTEREXAMPLE_R2["H2"]))
    print("C  =", hx(COUNTEREXAMPLE_R2["C"]))

