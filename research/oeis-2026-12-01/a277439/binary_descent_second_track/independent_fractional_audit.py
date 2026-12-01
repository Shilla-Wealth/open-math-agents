"""Check the saved unit relation by forward canonical divisor propagation.

Independent of the trial-divisor recursion in fractional_unit_audit.py.
This checks one saved relation and its exact scaling, not a new search.
"""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json


def main():
    here = Path(__file__).resolve().parent
    relation = json.loads((here.parent / "independent-track/odd_unit_relation.json").read_text())
    weights = {r["n"]: r["multiplicity"] for r in relation["terms"]}
    limit = max(weights)
    spf = list(range(limit + 1))
    for p in range(2, limit + 1):
        if spf[p] == p:
            for k in range(p * p, limit + 1, p):
                if spf[k] == k:
                    spf[k] = p
    products = [defaultdict(int) for _ in range(limit + 2)]
    columns = [{} for _ in range(limit + 1)]
    for n in range(2, limit + 1):
        v = defaultdict(int)
        m = n
        while m > 1:
            p = spf[m]
            v[p] += 1
            m //= p
        for neighbor in (n - 1, n + 1):
            for p, e in products[neighbor].items():
                v[p] -= e
        columns[n] = {p: e for p, e in v.items() if e}
        for multiple in range(2 * n, limit + 2, n):
            for p, e in columns[n].items():
                products[multiple][p] += e
    for row in relation["terms"]:
        assert columns[row["n"]] == {int(p): e for p, e in row["prime_exponents"].items()}
    totals = defaultdict(int)
    for n, a in weights.items():
        assert n >= 3 and n % 2 == 1 and a > 0
        for p, e in columns[n].items():
            totals[p] += a * e
    assert len(weights) == 31 and len(totals) == 30 and not any(totals.values())
    maximum = max(weights.values())
    point = {n: Fraction(a, maximum) for n, a in weights.items()}
    assert maximum == 8906678027
    assert [n for n in point if point[n] == 1] == [99]
    assert all(0 < x <= 1 for x in point.values())
    assert any(x < 1 for x in point.values())
    mass = sum(point.values(), Fraction(0))
    assert mass == Fraction(42758915695, 8906678027) and mass >= 1
    saved = json.loads((here / "fractional_unit_audit.json").read_text())
    assert point == {r["n"]: Fraction(r["numerator"], r["denominator"])
                     for r in saved["fractional_point"]}
    assert point[83] < 1 and point[165] < 1
    result = {
        "status": "passed",
        "method": "independent SPF source factorization and forward canonical divisor propagation",
        "saved_columns_checked": len(weights),
        "participating_prime_coordinates": len(totals),
        "all_integer_valuation_sums_zero": True,
        "maximum_index": limit,
        "maximum_weight": maximum,
        "unit_coordinate": 99,
        "total_fractional_mass": [mass.numerator, mass.denominator],
        "scope": "Exact feasible nonbinary point for the full box-plus-valuation LP and x_99=1; no integral binary product or A277439 counterexample.",
    }
    (here / "independent_fractional_audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
