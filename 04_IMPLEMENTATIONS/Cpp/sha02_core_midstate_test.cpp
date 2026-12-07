// Test-only probe for Bitcoin Core v27.0's internal SHA-256 chaining state.
// Built against the exact upstream commit with ARAKR_SHA256_TEST_ACCESSOR enabled.
#include <crypto/sha256.h>

#include <array>
#include <cstddef>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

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

static_assert(GENESIS_HEADER.size() == 80, "Genesis block header must be 80 bytes");
static_assert(GENESIS_HEADER.size() >= 64, "First SHA-256 compression block must exist");

constexpr char EXPECTED_C1[] =
    "bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b";

std::string Hex(const unsigned char* data, std::size_t size)
{
    std::ostringstream stream;
    stream << std::hex << std::setfill('0');
    for (std::size_t i = 0; i < size; ++i) {
        stream << std::setw(2) << static_cast<unsigned int>(data[i]);
    }
    return stream.str();
}

bool Check(bool condition, const char* label)
{
    std::cout << (condition ? "PASS: " : "FAIL: ") << label << '\n';
    return condition;
}

} // namespace

int main()
{
    std::array<unsigned char, CSHA256::OUTPUT_SIZE> one_shot_midstate{};
    CSHA256 one_shot;
    one_shot.Write(GENESIS_HEADER.data(), 64);
    one_shot.ExportMidstateForTest(one_shot_midstate.data());

    const std::string one_shot_hex = Hex(one_shot_midstate.data(), one_shot_midstate.size());
    std::cout << "CORE_C1_ONE_SHOT=" << one_shot_hex << '\n';
    if (!Check(one_shot_hex == EXPECTED_C1,
               "Core CSHA256 internal chaining state after Genesis header block 0 equals C1")) {
        return 1;
    }

    std::array<unsigned char, CSHA256::OUTPUT_SIZE> chunked_midstate{};
    CSHA256 chunked;
    chunked.Write(GENESIS_HEADER.data(), 13);
    chunked.Write(GENESIS_HEADER.data() + 13, 64 - 13);
    chunked.ExportMidstateForTest(chunked_midstate.data());

    const std::string chunked_hex = Hex(chunked_midstate.data(), chunked_midstate.size());
    std::cout << "CORE_C1_CHUNKED=" << chunked_hex << '\n';
    if (!Check(chunked_midstate == one_shot_midstate,
               "Core CSHA256 buffered and one-shot full-block writes produce identical midstates")) {
        return 1;
    }

    std::cout << "PINNED_GENESIS_BLOCK_BYTES=" << 64 << '\n';
    std::cout << "RESULT=PASS\n";
    return 0;
}
