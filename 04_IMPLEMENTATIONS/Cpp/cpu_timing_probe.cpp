// ARAKR CPU timing probe — instrumentation only, not an RNG.
// Measures RDTSCP timestamp deltas around a deterministic memory-access workload.
// TSC ticks are not assumed to be core cycles or a direct live core-frequency reading.

#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
#include <chrono>
#include <ctime>

#if defined(_MSC_VER)
  #include <intrin.h>
  #include <immintrin.h>
#elif defined(__i386__) || defined(__x86_64__)
  #include <cpuid.h>
#else
  #error "cpu_timing_probe requires x86/x86-64 RDTSCP support"
#endif

#if !defined(_M_IX86) && !defined(_M_X64) && !defined(__i386__) && !defined(__x86_64__)
  #error "cpu_timing_probe supports x86/x86-64 only"
#endif

struct CpuFeatures {
    bool rdtscp = false;
    bool invariant_tsc = false;
    std::string brand = "unknown";
};

static void cpuid(unsigned int leaf, unsigned int subleaf,
                  unsigned int& eax, unsigned int& ebx,
                  unsigned int& ecx, unsigned int& edx) {
#if defined(_MSC_VER)
    int regs[4] = {0, 0, 0, 0};
    __cpuidex(regs, static_cast<int>(leaf), static_cast<int>(subleaf));
    eax = static_cast<unsigned int>(regs[0]);
    ebx = static_cast<unsigned int>(regs[1]);
    ecx = static_cast<unsigned int>(regs[2]);
    edx = static_cast<unsigned int>(regs[3]);
#else
    __cpuid_count(leaf, subleaf, eax, ebx, ecx, edx);
#endif
}

static CpuFeatures detect_cpu_features() {
    CpuFeatures f;
    unsigned int eax=0, ebx=0, ecx=0, edx=0;
    cpuid(0x80000000U, 0, eax, ebx, ecx, edx);
    const unsigned int max_ext = eax;

    if (max_ext >= 0x80000001U) {
        cpuid(0x80000001U, 0, eax, ebx, ecx, edx);
        f.rdtscp = (edx & (1U << 27)) != 0;
    }
    if (max_ext >= 0x80000007U) {
        cpuid(0x80000007U, 0, eax, ebx, ecx, edx);
        f.invariant_tsc = (edx & (1U << 8)) != 0;
    }
    if (max_ext >= 0x80000004U) {
        char brand[49] = {};
        for (unsigned int leaf = 0x80000002U; leaf <= 0x80000004U; ++leaf) {
            cpuid(leaf, 0, eax, ebx, ecx, edx);
            const std::size_t offset = static_cast<std::size_t>(leaf - 0x80000002U) * 16U;
            std::memcpy(brand + offset + 0, &eax, sizeof(eax));
            std::memcpy(brand + offset + 4, &ebx, sizeof(ebx));
            std::memcpy(brand + offset + 8, &ecx, sizeof(ecx));
            std::memcpy(brand + offset + 12, &edx, sizeof(edx));
        }
        f.brand = brand;
        while (!f.brand.empty() && f.brand.back() == ' ') f.brand.pop_back();
    }
    return f;
}

static inline std::uint64_t read_tsc_ordered(std::uint32_t& aux) {
#if defined(_MSC_VER)
    _mm_lfence();
    const unsigned __int64 value = __rdtscp(reinterpret_cast<unsigned int*>(&aux));
    _mm_lfence();
    return static_cast<std::uint64_t>(value);
#else
    std::uint32_t lo = 0, hi = 0;
    asm volatile("lfence\n\trdtscp\n\tlfence"
                 : "=a"(lo), "=d"(hi), "=c"(aux)
                 :
                 : "memory");
    return (static_cast<std::uint64_t>(hi) << 32) | lo;
#endif
}

static std::uint64_t parse_u64(const char* s, const char* name) {
    char* end = nullptr;
    const unsigned long long v = std::strtoull(s, &end, 10);
    if (s == end || *end != '\0' || v == 0ULL) {
        throw std::runtime_error(std::string("Invalid value for ") + name);
    }
    return static_cast<std::uint64_t>(v);
}

struct Options {
    std::uint64_t samples = 100000;
    std::uint64_t iterations = 256;
    std::uint64_t warmup = 10000;
    std::uint64_t working_set_kib = 64;
    std::string output = "cpu_timing_probe.csv";
};

static Options parse_args(int argc, char** argv) {
    Options o;
    for (int i = 1; i < argc; ++i) {
        const std::string a(argv[i]);
        if (a == "--help" || a == "-h") {
            std::cout << "Usage: cpu_timing_probe [--samples N] [--iterations N] "
                         "[--warmup N] [--working-set-kib N] [--output FILE]\n";
            std::exit(0);
        }
        if (i + 1 >= argc) throw std::runtime_error("Missing value after " + a);
        const char* v = argv[++i];
        if (a == "--samples") o.samples = parse_u64(v, "--samples");
        else if (a == "--iterations") o.iterations = parse_u64(v, "--iterations");
        else if (a == "--warmup") o.warmup = parse_u64(v, "--warmup");
        else if (a == "--working-set-kib") o.working_set_kib = parse_u64(v, "--working-set-kib");
        else if (a == "--output") o.output = v;
        else throw std::runtime_error("Unknown argument: " + a);
    }
    if (o.samples > 10000000ULL) throw std::runtime_error("--samples limit is 10,000,000");
    if (o.iterations > 10000000ULL) throw std::runtime_error("--iterations limit is 10,000,000");
    if (o.working_set_kib > (1024ULL * 1024ULL)) throw std::runtime_error("--working-set-kib limit is 1,048,576");
    return o;
}

static volatile std::uint64_t g_sink = 0;

static std::uint64_t run_workload(volatile std::uint64_t* data,
                                  std::size_t mask,
                                  std::uint64_t iterations,
                                  std::uint64_t state) {
    std::uint64_t acc = state | 1ULL;
    for (std::uint64_t i = 0; i < iterations; ++i) {
        // Deterministic address walk: deliberately not a random-number source.
        state ^= state << 13;
        state ^= state >> 7;
        state ^= state << 17;
        const std::size_t index = static_cast<std::size_t>(state) & mask;
        const std::uint64_t v = data[index];
        acc = (acc << 9) | (acc >> (64 - 9));
        acc ^= (v + 0x9e3779b97f4a7c15ULL + i);
        data[index] = v ^ acc;
    }
    g_sink = acc;
    return acc;
}

static std::string utc_now() {
    const std::time_t now = std::time(nullptr);
    std::tm tm{};
#if defined(_MSC_VER)
    gmtime_s(&tm, &now);
#else
    gmtime_r(&now, &tm);
#endif
    std::ostringstream s;
    s << std::put_time(&tm, "%Y-%m-%dT%H:%M:%SZ");
    return s.str();
}

int main(int argc, char** argv) {
    try {
        const Options o = parse_args(argc, argv);
        const CpuFeatures cpu = detect_cpu_features();
        if (!cpu.rdtscp) {
            std::cerr << "ERROR: RDTSCP is not reported by CPUID; no samples collected.\n";
            return 2;
        }
        const std::uint64_t bytes64 = o.working_set_kib * 1024ULL;
        if (bytes64 < sizeof(std::uint64_t) || bytes64 > (1ULL << 34)) {
            throw std::runtime_error("Working set is outside supported bounds");
        }
        const std::size_t words = static_cast<std::size_t>((bytes64 + 7ULL) / 8ULL);
        std::size_t capacity = 1;
        while (capacity < words) capacity <<= 1;
        const std::size_t mask = capacity - 1;
        std::vector<std::uint64_t> storage(capacity);
        std::uint64_t init = 0x4152414b525f5231ULL;
        for (std::size_t i = 0; i < capacity; ++i) {
            init ^= init << 13; init ^= init >> 7; init ^= init << 17;
            storage[i] = init;
        }
        volatile std::uint64_t* data = storage.data();

        std::ofstream out(o.output, std::ios::out | std::ios::trunc);
        if (!out) throw std::runtime_error("Cannot open output file: " + o.output);
        out << "sample_index,tsc_start,tsc_end,delta_ticks,aux_start,aux_end,aux_match,iterations,working_set_bytes\n";

        for (std::uint64_t i = 0; i < o.warmup; ++i) {
            (void)run_workload(data, mask, o.iterations, 0x9e3779b97f4a7c15ULL ^ i);
        }

        const auto start_wall = utc_now();
        for (std::uint64_t sample = 0; sample < o.samples; ++sample) {
            std::uint32_t aux0 = 0, aux1 = 0;
            const std::uint64_t t0 = read_tsc_ordered(aux0);
            (void)run_workload(data, mask, o.iterations,
                               0xd1b54a32d192ed03ULL ^ (sample + 1ULL));
            const std::uint64_t t1 = read_tsc_ordered(aux1);
            out << sample << ',' << t0 << ',' << t1 << ',' << (t1 - t0) << ','
                << aux0 << ',' << aux1 << ',' << (aux0 == aux1 ? 1 : 0) << ','
                << o.iterations << ',' << (capacity * sizeof(std::uint64_t)) << '\n';
            if (!out) throw std::runtime_error("Write failure while recording samples");
        }
        out.close();

        std::ofstream meta(o.output + ".meta.txt", std::ios::out | std::ios::trunc);
        if (!meta) throw std::runtime_error("Cannot write metadata sidecar");
        meta << "schema=ARAKR-CPU-TIMING-PROBE-R1\n"
             << "timestamp_utc=" << start_wall << "\n"
             << "cpu_brand=" << cpu.brand << "\n"
             << "rdtscp_supported=" << (cpu.rdtscp ? "true" : "false") << "\n"
             << "invariant_tsc_reported=" << (cpu.invariant_tsc ? "true" : "false") << "\n"
             << "samples=" << o.samples << "\n"
             << "warmup=" << o.warmup << "\n"
             << "iterations_per_sample=" << o.iterations << "\n"
             << "working_set_bytes=" << (capacity * sizeof(std::uint64_t)) << "\n"
             << "timer=RDTSCP TSC ticks\n"
             << "interpretation=raw timestamp delta only; not assumed to be core cycles or live core frequency\n"
             << "security_status=instrumentation only; no entropy estimate, RNG, key, or cryptographic output\n";

        std::cerr << "Wrote " << o.samples << " samples to " << o.output << "\n"
                  << "CPU: " << cpu.brand << "\n"
                  << "Invariant TSC: " << (cpu.invariant_tsc ? "reported" : "not reported") << "\n"
                  << "NOTE: timestamp deltas are not a min-entropy estimate or a direct core-frequency measurement.\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "ERROR: " << e.what() << "\n";
        return 1;
    }
}
