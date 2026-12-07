#!/usr/bin/env python3
"""Apply a narrow, test-only observability overlay to pinned Bitcoin Core v27.0."""
from __future__ import annotations

import argparse
from pathlib import Path


def replace_exactly_once(path: Path, old: str, new: str) -> None:
    source = path.read_text(encoding="utf-8")
    count = source.count(old)
    if count != 1:
        raise SystemExit(
            f"REFUSED: expected exactly one anchor in {path}, found {count}; "
            "the pinned upstream source does not match the reviewed baseline"
        )
    path.write_text(source.replace(old, new, 1), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--core-source", type=Path, default=Path("bitcoin-core"))
    args = parser.parse_args()
    root = args.core_source

    header = root / "src/crypto/sha256.h"
    cpp = root / "src/crypto/sha256.cpp"

    header_anchor = "    CSHA256& Reset();\n};"
    header_replacement = """    CSHA256& Reset();
#if defined(ARAKR_SHA256_TEST_ACCESSOR)
    /** Test-only: export the chaining state after complete input blocks. */
    void ExportMidstateForTest(unsigned char hash[OUTPUT_SIZE]) const;
#endif
};"""

    cpp_anchor = """CSHA256& CSHA256::Reset()
{
    bytes = 0;
    sha256::Initialize(s);
    return *this;
}

void SHA256D64"""
    cpp_replacement = """CSHA256& CSHA256::Reset()
{
    bytes = 0;
    sha256::Initialize(s);
    return *this;
}

#if defined(ARAKR_SHA256_TEST_ACCESSOR)
void CSHA256::ExportMidstateForTest(unsigned char hash[OUTPUT_SIZE]) const
{
    // This accessor is compiled only into the isolated ARAKR test binary.
    // A SHA-256 chaining state is meaningful here only after complete blocks.
    assert(bytes >= 64 && bytes % 64 == 0);
    WriteBE32(hash, s[0]);
    WriteBE32(hash + 4, s[1]);
    WriteBE32(hash + 8, s[2]);
    WriteBE32(hash + 12, s[3]);
    WriteBE32(hash + 16, s[4]);
    WriteBE32(hash + 20, s[5]);
    WriteBE32(hash + 24, s[6]);
    WriteBE32(hash + 28, s[7]);
}
#endif

void SHA256D64"""

    replace_exactly_once(header, header_anchor, header_replacement)
    replace_exactly_once(cpp, cpp_anchor, cpp_replacement)

    if "ExportMidstateForTest" not in header.read_text(encoding="utf-8"):
        raise SystemExit("REFUSED: header accessor declaration missing after patch")
    if "ExportMidstateForTest" not in cpp.read_text(encoding="utf-8"):
        raise SystemExit("REFUSED: cpp accessor implementation missing after patch")

    print("TEST_ONLY_OVERLAY=APPLIED")
    print("AFFECTED_FILES=src/crypto/sha256.h,src/crypto/sha256.cpp")
    print("PRODUCTION_CORE_SOURCE=UNCHANGED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
