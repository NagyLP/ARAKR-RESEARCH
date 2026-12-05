#include <primitives/block.h>
#include <streams.h>
#include <crypto/sha256.h>

#include <algorithm>
#include <array>
#include <iostream>
#include <string>
#include <vector>

namespace {

constexpr std::array<unsigned char, 80> GENESIS_HEADER = {
    0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x3b, 0xa3, 0xed, 0xfd,
    0x7a, 0x7b, 0x12, 0xb2, 0x7a, 0xc7, 0x2c, 0x3e,
    0x67, 0x76, 0x8f, 0x61, 0x7f, 0xc8, 0x1b, 0xc3,
    0x88, 0x8a, 0x51, 0x32, 0x3a, 0x9f, 0xb8, 0xaa,
    0x4b, 0x1e, 0x5e, 0x4a, 0x29, 0xab, 0x5f, 0x49,
    0xff, 0xff, 0x00, 0x1d, 0x1d, 0xac, 0x2b, 0x7c
};

constexpr char EXPECTED_C3[] =
    "6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000";
constexpr char EXPECTED_DISPLAY[] =
    "000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f";

std::string Hex(const unsigned char* data, std::size_t size, bool reverse = false)
{
    static constexpr char DIGITS[] = "0123456789abcdef";
    std::string result;
    result.reserve(size * 2);
    for (std::size_t i = 0; i < size; ++i) {
        const std::size_t index = reverse ? size - 1 - i : i;
        result.push_back(DIGITS[data[index] >> 4]);
        result.push_back(DIGITS[data[index] & 0x0f]);
    }
    return result;
}

CBlockHeader MakeGenesisHeader()
{
    CBlockHeader header;
    header.nVersion = 1;
    header.hashPrevBlock.SetNull();
    std::copy(GENESIS_HEADER.begin() + 36, GENESIS_HEADER.begin() + 68,
              header.hashMerkleRoot.begin());
    header.nTime = 1231006505;
    header.nBits = 0x1d00ffff;
    header.nNonce = 2083236893;
    return header;
}

} // namespace

int main()
{
    // Use the real CBlockHeader type and the pinned Bitcoin Core serializer.
    // CBlockHeader::GetHash() itself is defined in src/primitives/block.cpp.
    const CBlockHeader header = MakeGenesisHeader();

    std::vector<unsigned char> serialized;
    VectorWriter writer(serialized, 0);
    ::Serialize(writer, header);

    std::cout << "implementation=" << SHA256AutoDetect() << '\n';
    std::cout << "serialized_header_bytes=" << serialized.size() << '\n';

    if (serialized.size() != GENESIS_HEADER.size()) {
        std::cerr << "FAIL: serialized header length mismatch\n";
        return 1;
    }
    if (!std::equal(serialized.begin(), serialized.end(), GENESIS_HEADER.begin())) {
        std::cerr << "FAIL: CBlockHeader serialization differs from expected 80 bytes\n";
        std::cerr << "actual_header=" << Hex(serialized.data(), serialized.size()) << '\n';
        return 1;
    }

    const uint256 hash = header.GetHash();
    const std::string raw_c3 = Hex(hash.begin(), hash.size());
    const std::string displayed = Hex(hash.begin(), hash.size(), true);

    std::cout << "SERIALIZED_HEADER=" << Hex(serialized.data(), serialized.size()) << '\n';
    std::cout << "C3_RAW=" << raw_c3 << '\n';
    std::cout << "DISPLAYED_GENESIS_HASH=" << displayed << '\n';

    if (raw_c3 != EXPECTED_C3) {
        std::cerr << "FAIL: CBlockHeader::GetHash raw digest mismatch\n";
        return 1;
    }
    if (displayed != EXPECTED_DISPLAY) {
        std::cerr << "FAIL: displayed Genesis hash mismatch\n";
        return 1;
    }

    std::cout << "RESULT=PASS\n";
    return 0;
}
