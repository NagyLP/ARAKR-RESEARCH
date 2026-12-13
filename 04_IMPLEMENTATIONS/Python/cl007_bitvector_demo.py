"""CL-007 32-bit BitVec forward-model verification demonstration.

This demo validates the symbolic forward map against the Python reference.
The r=1/r=2 SAT checks explicitly pin the already-known alternate state; they
are formula-consistency checks, not new collision discoveries. No r=3 search
or full 64-round injectivity query is executed here.
"""
import random

import z3

import cl007_multirc_probe as python_ref
from cl007_bitvector import (
    build_fixed_target_alternate_preimage_query,
    evaluate_compress_bv,
    solve_fixed_target_alternate_preimage,
    verify_collision_pair,
)


SEED = 20261213


def main() -> int:
    schedule = python_ref.abc_schedule()
    rng = random.Random(SEED)

    print("MODEL: CL-007 SHA-256 compression, free-start, fixed abc schedule")
    print("ARITHMETIC: exact 32-bit Z3 BitVec operations")
    print("SCHEDULE_WORDS:", len(schedule))
    print("Z3_VERSION:", z3.get_version_string())
    print("SEED:", SEED)

    for rounds in (1, 2, 3, 64):
        sample_count = 6 if rounds < 64 else 2
        for sample in range(sample_count):
            state = tuple(rng.getrandbits(32) for _ in range(8))
            symbolic = evaluate_compress_bv(state, schedule, rounds)
            reference = python_ref.compress_r(state, schedule, rounds)
            if symbolic != reference:
                print("FORWARD_EQUIVALENCE: FAIL r=%d sample=%d" % (rounds, sample))
                return 1
        print(
            "FORWARD_EQUIVALENCE: PASS r=%d samples=%d"
            % (rounds, sample_count)
        )

    print()
    all_witness_checks_pass = True
    for name, example in (
        ("r=1", python_ref.COUNTEREXAMPLE_R1),
        ("r=2", python_ref.COUNTEREXAMPLE_R2),
    ):
        rounds = example["rounds"]
        output = verify_collision_pair(
            example["H1"], example["H2"], schedule, rounds
        )
        if output != example["C"]:
            print("KNOWN_PAIR_BITVEC_CHECK: FAIL", name)
            return 1

        # The alternate state is pinned deliberately. This checks that the
        # exact symbolic query accepts the archived Python collision witness.
        query = build_fixed_target_alternate_preimage_query(
            example["H1"], schedule, rounds, timeout_ms=10000
        )
        query.solver.add(
            *[
                query.candidate[i] == z3.BitVecVal(example["H2"][i], 32)
                for i in range(8)
            ]
        )
        result = solve_fixed_target_alternate_preimage(query)
        ok = (
            result.status == "ALTERNATE_PREIMAGE_FOUND"
            and result.alternate_preimage == example["H2"]
            and result.target == example["C"]
        )
        print(
            "KNOWN_PAIR_BITVEC_CHECK: %s %s"
            % ("PASS" if ok else "FAIL", name)
        )
        print("  TARGET:", " ".join("%08x" % word for word in result.target))
        print("  KNOWN_ALTERNATE_STATE_PINNED:", True)
        print("  SOLVER_STATUS:", result.status)
        print("  QUERY_SHA256:", result.formula_sha256)
        all_witness_checks_pass = all_witness_checks_pass and ok

    print()
    print("R3_COLLISION_SEARCH: NOT RUN")
    print("64_ROUND_INJECTIVITY_QUERY: NOT RUN")
    print("INTERPRETATION: forward-model equivalence and archived-witness formula checks only")
    final_ok = all_witness_checks_pass
    print("BITVECTOR_MODEL_AUDIT:", "PASS" if final_ok else "FAIL")
    return 0 if final_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
