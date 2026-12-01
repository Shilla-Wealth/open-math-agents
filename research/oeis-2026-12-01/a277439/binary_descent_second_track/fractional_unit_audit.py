"""Exact feasible point for the full binary-odd LP relaxation.

Reuses the frozen 31-term positive odd unit relation and independently
recomputes its canonical valuation columns with the existing trial-divisor
checker.  There is no search, solver, numerical rounding, or new prefix
verification.  No frozen certificate or checker is modified.
"""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
from verify_capacity_certificate import vector


def main():
    here = Path(__file__).resolve().parent
    source = here.parent / "independent-track/odd_unit_relation.json"
    relation = json.loads(source.read_text())
    coefficients = {row["n"]: row["multiplicity"] for row in relation["terms"]}
    assert len(coefficients) == len(relation["terms"]) == 31
    assert max(coefficients) == 723
    assert all(n >= 3 and n % 2 and isinstance(a, int) and a > 0
               for n, a in coefficients.items())
    columns = {n: dict(vector(n)) for n in coefficients}
    for row in relation["terms"]:
        assert columns[row["n"]] == {int(p): e for p, e in row["prime_exponents"].items()}

    integer_sums = defaultdict(int)
    for n, a in coefficients.items():
        for p, e in columns[n].items():
            integer_sums[p] += a * e
    assert all(value == 0 for value in integer_sums.values())

    maximum = max(coefficients.values())
    x = {n: Fraction(a, maximum) for n, a in coefficients.items()}
    seeds = [n for n in coefficients if x[n] == 1]
    assert maximum == 8906678027 and seeds == [99]
    assert all(0 < value <= 1 for value in x.values())
    assert any(value < 1 for value in x.values())
    mass = sum(x.values(), start=Fraction(0))
    assert mass >= 1
    fractional_sums = {
        p: sum((x[n] * columns[n].get(p, 0) for n in x), start=Fraction(0))
        for p in integer_sums
    }
    assert all(value == 0 for value in fractional_sums.values())
    result = {
        "status": "The full box-plus-valuation LP relaxation is exactly feasible; no binary integral product is exhibited.",
        "source": "../independent-track/odd_unit_relation.json",
        "support_size": len(x), "maximum_index": max(x),
        "maximum_multiplicity": maximum, "unit_coordinate_seeds": seeds,
        "total_fractional_mass": [mass.numerator, mass.denominator],
        "canonical_prime_coordinates_checked": len(integer_sums),
        "integer_valuation_sums": dict(sorted(integer_sums.items())),
        "all_fractional_prime_sums_exactly_zero": True,
        "all_box_constraints_and_nonemptiness_satisfied": True,
        "fractional_point": [
            {"n": n, "numerator": value.numerator, "denominator": value.denominator}
            for n, value in sorted(x.items())
        ],
        "scope": [
            "All unlisted odd-index variables are zero, so the point extends to every ambient prefix at least 723.",
            "The point satisfies x_99=1 and every prime valuation equality, hence also every prime nonnegativity inequality.",
            "It is nonbinary and is not a counterexample to binary odd nonintegrality or A277439.",
            "It does not satisfy the separate fixed seed x_83=x_165=1 and does not contradict the restricted block-capacity certificate.",
        ],
    }
    here.joinpath("fractional_unit_audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ("fractional_point", "integer_valuation_sums")}, indent=2))


if __name__ == "__main__":
    main()
