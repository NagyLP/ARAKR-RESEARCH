"""Run the Z3-to-exhaustive finite-fiber equivalence demonstration."""
from itertools import product

from finite_fiber import enumerate_fibers
from finite_fiber_z3 import (
    FiniteIntModel,
    classify_property_with_solver,
    check_global_injectivity,
    compare_fiber_to_exhaustive,
)


SUM_MODEL = FiniteIntModel(
    model_id="toy-z3-sum-mod-3-r1",
    variable_domains=((0, 1, 2), (0, 1, 2)),
    output_arity=1,
    forward_python=lambda state: ((state[0] + state[1]) % 3,),
    forward_symbolic=lambda state: ((state[0] + state[1]) % 3,),
)


def main() -> int:
    domain = tuple(product(*SUM_MODEL.variable_domains))
    reference = enumerate_fibers(domain, SUM_MODEL.python_output)

    print("MODEL:", SUM_MODEL.model_id)
    print("EXPLICIT_DOMAIN_SIZE:", SUM_MODEL.domain_size)
    print("SOLVER:", "Z3", "VERSIONED IN RESULT METADATA")
    print("REFERENCE:", "complete exhaustive enumeration")

    all_match = True
    for target in ((0,), (1,), (2,), (9,)):
        comparison = compare_fiber_to_exhaustive(
            SUM_MODEL, target, reference
        )
        solver_result = comparison.solver_result
        print()
        print("OBSERVATION:", target)
        print("COMPARISON:", comparison.status)
        print("REFERENCE_PREIMAGES:", comparison.reference_preimages)
        print("Z3_PREIMAGES:", solver_result.preimages)
        print("Z3_STATUS:", solver_result.status)
        print("COMPLETE:", solver_result.complete)
        print("CHECKS:", solver_result.check_count)
        print("FORMULA_SHA256:", solver_result.formula_sha256)
        if comparison.status != "MATCH":
            all_match = False

    properties = (
        ("a", lambda state: state[0], lambda state: state[0]),
        ("b", lambda state: state[1], lambda state: state[1]),
        (
            "sum_mod_3",
            lambda state: (state[0] + state[1]) % 3,
            lambda state: (state[0] + state[1]) % 3,
        ),
    )
    print()
    print("PROPERTY IDENTIFIABILITY FOR OBSERVATION (1,):")
    for name, python_property, symbolic_property in properties:
        result = classify_property_with_solver(
            SUM_MODEL, (1,), python_property, symbolic_property
        )
        print(
            "  %s: %s (feasibility=%s)"
            % (name, result.status, result.feasibility)
        )
        if result.status == "AMBIGUOUS":
            print("    witness pair:", result.witness_pair)
            print("    formula sha256:", result.ambiguity_formula_sha256)

    injectivity = check_global_injectivity(SUM_MODEL)
    print()
    print("GLOBAL INJECTIVITY:", injectivity.status)
    print("COLLISION WITNESS:", injectivity.witness_pair)
    print("FORMULA_SHA256:", injectivity.formula_sha256)

    return 0 if all_match and injectivity.status == "NONINJECTIVE" else 1


if __name__ == "__main__":
    raise SystemExit(main())
