# CPU Timing Probe — R1

## Purpose

This tool records raw x86/x86-64 RDTSCP timestamp deltas around a deterministic memory-access workload. It is an instrumentation probe for timing behavior, **not an entropy source implementation or random-number generator**.

## What it records

- Starting and ending TSC timestamp values.
- Their difference in TSC ticks.
- RDTSCP AUX values before and after the workload (a diagnostic that may help reveal CPU migration; interpretation is OS-dependent).
- Iteration count and effective working-set size.
- CPU brand string, RDTSCP support, invariant-TSC CPUID flag, sample settings, UTC start time, and explicit security-status metadata.

## Important limits

- TSC ticks are not assumed to be core cycles.
- An invariant TSC may keep a constant tick rate while the CPU core changes frequency. This tool does not read the live core frequency.
- RDTSCP/TSC deltas are not a direct measurement of internal PLL phase noise.
- The deterministic workload is an experimental stimulus, not a random source.
- Scheduler activity, interrupts, cache state, memory latency, migration, virtualization, power management, and instrumentation overhead can affect measurements.
- AUX equality is only a diagnostic; it does not prove that the thread was pinned or that the system was free of interference.
- The program does not estimate Shannon entropy or min-entropy, condition samples, perform NIST SP 800-90B assessment, or output keys/random bits.

Never use this CSV directly as cryptographic key material or as evidence of entropy.

## Build

GCC or Clang on x86-64 Linux:

~~~bash
g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic \
  04_IMPLEMENTATIONS/Cpp/cpu_timing_probe.cpp \
  -o cpu_timing_probe
~~~

MSVC x64 Developer Command Prompt:

~~~bat
cl /std:c++17 /O2 /EHsc 04_IMPLEMENTATIONS\Cpp\cpu_timing_probe.cpp /Fe:cpu_timing_probe.exe
~~~

The source checks CPUID for RDTSCP. If the feature is not reported, it exits without sampling.

## Run

~~~bash
./cpu_timing_probe --samples 100000 --iterations 256 --warmup 10000 --working-set-kib 64 --output run1.csv
~~~

Windows:

~~~bat
cpu_timing_probe.exe --samples 100000 --iterations 256 --warmup 10000 --working-set-kib 64 --output run1.csv
~~~

The tool creates:
- `run1.csv` — raw measurements.
- `run1.csv.meta.txt` — run metadata and interpretation constraints.

Working-set size is rounded up to a power-of-two number of 64-bit words. The actual byte size is recorded in both files.

## Experimental procedure

1. Preserve the raw CSV and metadata file unchanged.
2. Record CPU model/stepping, microcode, BIOS/UEFI, OS/kernel, hypervisor status, power policy, CPU affinity policy, ambient and package temperature, and workload.
3. Repeat with separate processes/restarts and under controlled idle/load conditions.
4. Treat TSC-delta distributions and frequency counters as separate observables.
5. Compare the probe with an established Jitterentropy version on the same host if the aim is to study the JENT family.
6. Obtain raw-source samples in the format required by SP 800-90B before making any entropy claim.

A successful CI smoke test only shows that the program compiles, executes, and writes a structurally valid CSV. It does not validate jitter quality or entropy.

## Optional effective-frequency telemetry (Linux / Intel)

The probe in this repository records RDTSCP elapsed ticks only. It does **not** read APERF/MPERF. On a Linux host using `intel_pstate` active mode, a separate diagnostic sample may be obtained through the kernel's tracepoint:

~~~bash
sudo sh -c 'echo 1 > /sys/kernel/tracing/events/power/pstate_sample/enable'
sudo sh -c 'echo 1 > /sys/kernel/tracing/events/power/cpu_frequency/enable'
sudo cat /sys/kernel/tracing/trace_pipe
~~~

The availability of tracefs and the `pstate_sample` event depends on kernel configuration and `intel_pstate` active mode. This is not a portable x86 or Windows interface. For direct APERF/MPERF reads, use a supported, privileged OS/performance-monitoring path; do not make an application issue privileged MSR instructions directly.

Record the effective-frequency telemetry in a separate file and align the measurement time window with the probe run. Never concatenate APERF/MPERF values into timestamp deltas or treat frequency-state changes as entropy.

