#include <primitives/block.h>
#include <streams.h>
#include <crypto/sha256.h>
#include <pow.h>
#include <arith_uint256.h>

#include <algorithm>
#include <array>
#include <cstdint>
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

bool Check(bool condition, const char* label)
{
    std::cout << (condition ? "PASS: " : "FAIL: ") << label << '\n';
    return condition;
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

bool RejectsCompactTarget(const uint256& zero_hash,
                          unsigned int nBits,
                          const Consensus::Params& params)
{
    return !CheckProofOfWork(zero_hash, nBits, params);
}

} // namespace

int main()
{
    // Use the real CBlockHeader type and pinned Bitcoin Core serializer/hash path.
    const CBlockHeader header = MakeGenesisHeader();

    std::vector<unsigned char> serialized;
    VectorWriter writer(serialized, 0);
    ::Serialize(writer, header);

    std::cout << "implementation=" << SHA256AutoDetect() << '\n';
    std::cout << "serialized_header_bytes=" << serialized.size() << '\n';

    if (!Check(serialized.size() == GENESIS_HEADER.size(),
               "CBlockHeader serializes to 80 bytes")) return 1;
    if (!Check(std::equal(serialized.begin(), serialized.end(), GENESIS_HEADER.begin()),
               "serialized header equals canonical Genesis bytes")) {
        std::cerr << "actual_header=" << Hex(serialized.data(), serialized.size()) << '\n';
        return 1;
    }

    const uint256 hash = header.GetHash();
    const std::string raw_c3 = Hex(hash.begin(), hash.size());
    const std::string displayed = Hex(hash.begin(), hash.size(), true);

    std::cout << "SERIALIZED_HEADER=" << Hex(serialized.data(), serialized.size()) << '\n';
    std::cout << "C3_RAW=" << raw_c3 << '\n';
    std::cout << "DISPLAYED_GENESIS_HASH=" << displayed << '\n';

    if (!Check(raw_c3 == EXPECTED_C3, "CBlockHeader::GetHash raw C3")) return 1;
    if (!Check(displayed == EXPECTED_DISPLAY, "displayed Genesis hash byte order")) return 1;

    // Execute Bitcoin Core's actual compact-target decoder and PoW predicate.
    bool negative = false;
    bool overflow = false;
    arith_uint256 genesis_target;
    genesis_target.SetCompact(header.nBits, &negative, &overflow);

    if (!Check(!negative && !overflow && genesis_target != 0,
               "Genesis nBits decodes to a positive, non-overflowing target")) return 1;

    Consensus::Params params{};
    params.powLimit = ArithToUint256(genesis_target);

    if (!Check(CheckProofOfWork(hash, header.nBits, params),
               "Genesis block hash satisfies CheckProofOfWork")) return 1;

    const uint256 hash_equal_target = ArithToUint256(genesis_target);
    if (!Check(CheckProofOfWork(hash_equal_target, header.nBits, params),
               "PoW accepts hash exactly equal to target")) return 1;

    arith_uint256 target_minus_one = genesis_target;
    target_minus_one -= 1;
    if (!Check(CheckProofOfWork(ArithToUint256(target_minus_one), header.nBits, params),
               "PoW accepts hash below target")) return 1;

    arith_uint256 target_plus_one = genesis_target;
    target_plus_one += 1;
    if (!Check(!CheckProofOfWork(ArithToUint256(target_plus_one), header.nBits, params),
               "PoW rejects hash above target")) return 1;

    const uint256 zero_hash{};
    if (!Check(RejectsCompactTarget(zero_hash, 0x1d80ffff, params),
               "PoW rejects negative compact target")) return 1;
    if (!Check(RejectsCompactTarget(zero_hash, 0x00000000, params),
               "PoW rejects zero compact target")) return 1;

    const std::array<unsigned int, 3> overflow_bits = {
        0x23000001, // exponent > 34
        0x22000100, // exponent > 33 with mantissa > 0xff
        0x21010000  // exponent > 32 with mantissa > 0xffff
    };
    for (const unsigned int bits : overflow_bits) {
        bool is_negative = false;
        bool is_overflow = false;
        arith_uint256 decoded;
        decoded.SetCompact(bits, &is_negative, &is_overflow);
        if (!Check(is_overflow && RejectsCompactTarget(zero_hash, bits, params),
                   "PoW rejects compact-target overflow boundary")) return 1;
    }

    if (!Check(RejectsCompactTarget(zero_hash, 0x1d010000, params),
               "PoW rejects target above the configured powLimit")) return 1;

    // Verify the exact little-endian byte-to-limb interpretation used by UintToArith256.
    std::array<unsigned char, 32> raw_bytes{};
    for (std::size_t i = 0; i < raw_bytes.size(); ++i) {
        raw_bytes[i] = static_cast<unsigned char>(i);
    }
    uint256 raw_uint256;
    std::copy(raw_bytes.begin(), raw_bytes.end(), raw_uint256.begin());

    arith_uint256 expected_integer = 0;
    for (int i = static_cast<int>(raw_bytes.size()) - 1; i >= 0; --i) {
        expected_integer <<= 8;
        expected_integer += raw_bytes[static_cast<std::size_t>(i)];
    }

    if (!Check(UintToArith256(raw_uint256) == expected_integer,
               "UintToArith256 interprets internal bytes as little-endian limbs")) return 1;
    if (!Check(ArithToUint256(expected_integer) == raw_uint256,
               "ArithToUint256 reverses the limb conversion exactly")) return 1;

    std::cout << "RESULT=PASS" << '\n';
    return 0;
}
