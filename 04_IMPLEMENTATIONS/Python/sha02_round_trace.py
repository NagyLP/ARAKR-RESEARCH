"""Instrument every SHA-256 compression round for Bitcoin Genesis SHA-256d."""
from __future__ import annotations
import argparse, hashlib, json, struct
from pathlib import Path
from sha02_genesis_reference import (
    SHA256_IV, SHA256_K, genesis_header,
    EXPECTED_C1, EXPECTED_C2, EXPECTED_C3, EXPECTED_DISPLAY_HASH,
)
EXPECTED_TRACE_SHA256 = "74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739"
EXPECTED_TRACE_BYTES = 61666

def rotr32(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF

def state_hex(state) -> str:
    return "".join(f"{word:08x}" for word in state)

def compress_block(state, block: bytes, hash_stage: str, block_index: int):
    if len(state) != 8 or len(block) != 64:
        raise ValueError("Expected eight SHA-256 state words and one 64-byte block")
    w = list(struct.unpack(">16I", block)) + [0] * 48
    for i in range(16, 64):
        s0 = rotr32(w[i-15], 7) ^ rotr32(w[i-15], 18) ^ (w[i-15] >> 3)
        s1 = rotr32(w[i-2], 17) ^ rotr32(w[i-2], 19) ^ (w[i-2] >> 10)
        w[i] = (w[i-16] + s0 + w[i-7] + s1) & 0xFFFFFFFF
    initial = tuple(state)
    a, b, c, d, e, f, g, h = state
    records = []
    for r in range(64):
        before = (a, b, c, d, e, f, g, h)
        sigma1 = rotr32(e, 6) ^ rotr32(e, 11) ^ rotr32(e, 25)
        choose = (e & f) ^ ((~e) & g)
        t1 = (h + sigma1 + choose + SHA256_K[r] + w[r]) & 0xFFFFFFFF
        sigma0 = rotr32(a, 2) ^ rotr32(a, 13) ^ rotr32(a, 22)
        majority = (a & b) ^ (a & c) ^ (b & c)
        t2 = (sigma0 + majority) & 0xFFFFFFFF
        a, b, c, d, e, f, g, h = (
            (t1+t2) & 0xFFFFFFFF, a, b, c, (d+t1) & 0xFFFFFFFF, e, f, g)
        after = (a, b, c, d, e, f, g, h)
        records.append({
            "block_index": block_index, "hash_stage": hash_stage,
            "message_schedule_word": f"{w[r]:08x}",
            "round_constant": f"{SHA256_K[r]:08x}", "round_index": r,
            "state_after": state_hex(after), "state_before": state_hex(before),
            "t1": f"{t1:08x}", "t2": f"{t2:08x}"})
    output = tuple((x+y) & 0xFFFFFFFF for x,y in zip(initial,(a,b,c,d,e,f,g,h)))
    return output, records

def canonical_jsonl(records) -> bytes:
    lines = [json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
             for row in records]
    return ("\n".join(lines) + "\n").encode("ascii")

def trace_genesis():
    header = genesis_header()
    if len(header) != 80:
        raise AssertionError("Genesis header must be 80 bytes")
    block0 = header[:64]
    block1 = header[64:] + b"\x80" + bytes(39) + (640).to_bytes(8, "big")
    state1, rows0 = compress_block(SHA256_IV, block0, "sha256_first", 0)
    state2, rows1 = compress_block(state1, block1, "sha256_first", 1)
    c1, c2 = struct.pack(">8I", *state1), struct.pack(">8I", *state2)
    block2 = c2 + b"\x80" + bytes(23) + (256).to_bytes(8, "big")
    state3, rows2 = compress_block(SHA256_IV, block2, "sha256_second", 0)
    c3 = struct.pack(">8I", *state3)
    records = rows0 + rows1 + rows2
    display = c3[::-1].hex()
    payload = canonical_jsonl(records)
    if len(records) != 192:
        raise AssertionError(f"Expected 192 rounds, got {len(records)}")
    if (c1.hex(),c2.hex(),c3.hex(),display) != (
        EXPECTED_C1,EXPECTED_C2,EXPECTED_C3,EXPECTED_DISPLAY_HASH):
        raise AssertionError("SHA-02 Genesis checkpoint differs from MASTER-R1")
    if hashlib.sha256(header).digest() != c2:
        raise AssertionError("C2 differs from hashlib.sha256(header)")
    if hashlib.sha256(c2).digest() != c3:
        raise AssertionError("C3 differs from hashlib.sha256(C2)")
    return {"header":header,"blocks":(block0,block1,block2),
            "states":(SHA256_IV,state1,state2,state3),"c1":c1,"c2":c2,
            "c3":c3,"display":display,"records":records,"payload":payload,
            "trace_sha256":hashlib.sha256(payload).hexdigest()}

def main() -> int:
    parser=argparse.ArgumentParser(description="Generate the 192-round Bitcoin Genesis SHA-256d trace.")
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    result=trace_genesis()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_bytes(result["payload"])
    print(f"round_records={len(result['records'])}")
    print(f"header_bytes={len(result['header'])}")
    print(f"C1={result['c1'].hex()}")
    print(f"C2={result['c2'].hex()}")
    print(f"C3={result['c3'].hex()}")
    print(f"DISPLAYED_GENESIS_HASH={result['display']}")
    print(f"trace_bytes={len(result['payload'])}")
    print(f"trace_sha256={result['trace_sha256']}")
    print(f"trace_path={args.output.as_posix()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
