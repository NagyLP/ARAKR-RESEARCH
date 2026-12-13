"""Demonstrate complete finite-fiber analysis on Z_3 x Z_3."""
from finite_fiber import enumerate_fibers


def main() -> int:
    domain = tuple((a, b) for a in range(3) for b in range(3))
    index = enumerate_fibers(domain, lambda state: (state[0] + state[1]) % 3)

    properties = {
        "a": lambda state: state[0],
        "b": lambda state: state[1],
        "sum_mod_3": lambda state: (state[0] + state[1]) % 3,
    }

    print("MODEL: X = Z_3 x Z_3; F(a,b) = (a+b) mod 3")
    print("domain states:", len(index.domain))
    print("distinct outputs:", len(index.fibers))
    print("global injective:", index.injectivity().is_injective)

    for observation in range(3):
        report = index.analyze(observation, properties)
        print()\n        print("y = %d: fiber size = %d" % (observation, len(report.preimages)))
        print("preimages:", report.preimages)
        for name, result in report.properties.items():
            print("  %-10s %-11s values=%s" % (name, result.status, result.values))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
