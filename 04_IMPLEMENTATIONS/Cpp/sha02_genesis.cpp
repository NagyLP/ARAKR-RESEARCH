#include <crypto/sha256.h>

#include <array>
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

constexpr char EXPECTED_C2[] =
    "af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d";
constexpr char EXPECTED_C3[] =
    "6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000";
constexpr char EXPECTED_DISPLAY[] =
    "000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f";

std::string Hex(const unsigned char* data, std::size_t size, bool reverse = false)
{
    std::ostringstream out;
    out << std::hex << std::setfill('0');
    for (std::size_t i = 0; i < size; ++i) {
        const std::size_t index = reverse ? size - 1 - i : i;
        out << std::setw(2) << static_cast<unsigned int>(data[index]);
    }
    return out.str();
}

std::array<unsigned char, CSHA256::OUTPUT_SIZE> DoubleSha256(const unsigned char* data, std::size_t size)
{
    std::array<unsigned char, CSHA256::OUTPUT_SIZE> first{};
    std::array<unsigned char, CSHA256::OUTPUT_SIZE> second{};
    CSHA256().Write(data, size).Finalize(first.data());
    CSHA256().Write(first.data(), first.size()).Finalize(second.data());
    return second;
}

} // namespace

int main()
{
    // Force Bitcoin Core's own runtime implementation selection and its
    // internal SHA-256 self-test. The CI build defines DISABLE_OPTIMIZED_SHA256
    // so the portable reference implementation is selected.
    const std::string implementation = SHA256AutoDetect();

    std::array<unsigned char, CSHA256::OUTPUT_SIZE> first{};
    CSHA256().Write(GENESIS_HEADER.data(), GENESIS_HEADER.size()).Finalize(first.data());
    const auto second = DoubleSha256(GENESIS_HEADER.data(), GENESIS_HEADER.size());

    // Verify that chunked Write() boundaries produce the same first digest.
    std::array<unsigned char, CSHA256::OUTPUT_SIZE> streamed_first{};
    CSHA256 stream;
    stream.Write(GENESIS_HEADER.data(), 1);
    stream.Write(GENESIS_HEADER.data() + 1, 63);
    stream.Write(GENESIS_HEADER.data() + 64, 7);
    stream.Write(GENESIS_HEADER.data() + 71, 9);
    stream.Finalize(streamed_first.data());

    const std::string c2 = Hex(first.data(), first.size());
    const std::string c3 = Hex(second.data(), second.size());
    const std::string displayed = Hex(second.data(), second.size(), true);

    std::cout << "implementation=" << implementation << '\n';
    std::cout << "header_bytes=" << GENESIS_HEADER.size() << '\n';
    std::cout << "C2=" << c2 << '\n';
    std::cout << "C3=" << c3 << '\n';
    std::cout << "DISPLAYED_GENESIS_HASH=" << displayed << '\n';
    std::cout << "streaming_c2=" << Hex(streamed_first.data(), streamed_first.size()) << '\n';

    if (c2 != EXPECTED_C2) {
        std::cerr << "FAIL: first SHA-256 digest mismatch\n";
        return 1;
    }
    if (c3 != EXPECTED_C3) {
        std::cerr << "FAIL: second SHA-256 digest mismatch\n";
        return 1;
    }
    if (displayed != EXPECTED_DISPLAY) {
        std::cerr << "FAIL: displayed Genesis hash byte order mismatch\n";
        return 1;
    }
    if (Hex(streamed_first.data(), streamed_first.size()) != c2) {
        std::cerr << "FAIL: chunked Write() result differs from one-shot Write()\n";
        return 1;
    }

    std::cout << "RESULT=PASS\n";
    return 0;
}
