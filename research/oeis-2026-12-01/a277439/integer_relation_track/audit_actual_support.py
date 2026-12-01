"""Literal rational audit of the actual-support maximum obstruction.

Declared inputs only: ell=7,11,13 with offsets -4,-2,2,4; the q=5
case n=126; and the two failed ell=5 endpoint extensions n=26,34.
No search, scalar sieve, optimizer or previous evaluator is imported.
"""

from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


@cache
def proper(m):
    return tuple(d for d in range(2, m) if m % d == 0)


def prime(p):
    return p >= 2 and not any(p % d == 0 for d in range(2, isqrt(p) + 1))


@cache
def c(n):
    if n < 2:
        return Fraction(1)
    denominator = prod((c(d) for d in proper(n - 1)), start=Fraction(1))
    denominator *= prod((c(d) for d in proper(n + 1)), start=Fraction(1))
    return Fraction(n) / denominator


def vp(x, p):
    numerator, denominator = x.numerator, x.denominator
    result = 0
    while numerator % p == 0:
        numerator //= p
        result += 1
    while denominator % p == 0:
        denominator //= p
        result -= 1
    return result


def record(n, ell, branch, expected):
    assert n > 2 and n % 2 == 0 and prime(ell)
    left, right = proper(n - 1), proper(n + 1)
    assert set(left).isdisjoint(right)
    children = sorted(left + right)
    maximum = max(children)
    assert branch in (n - 1, n + 1) and branch % maximum == 0
    q = branch // maximum
    assert maximum in (2 * ell - 1, 2 * ell + 1)
    denominator = prod((c(d) for d in children), start=Fraction(1))
    assert denominator * c(n) == n
    assert vp(denominator, ell) == expected
    assert vp(c(n), ell) == -expected and vp(Fraction(n), ell) == 0
    if expected == -1:
        assert q + 2 < ell
        assert ell not in children
        companions = [d for d in (2 * ell - 1, 2 * ell + 1) if d in children]
        assert companions == [maximum]
        assert denominator.denominator > 1 and c(n) != n
    else:
        assert q + 2 == ell and ell in children
        assert denominator != 1
    return {
        "n": n, "ell": ell, "selected_branch": branch,
        "child_maximum": maximum, "maximum_composite": not prime(maximum),
        "branch_cofactor": q, "cofactor_plus_two_less_than_ell": q + 2 < ell,
        "actual_children": children,
        "ell_coordinate_each_child": [[d, vp(c(d), ell)] for d in children],
        "S_n": [str(denominator.numerator), str(denominator.denominator)],
        "c_n": [str(c(n).numerator), str(c(n).denominator)],
        "valuation_S": expected, "valuation_c": -expected,
    }


def main():
    families = []
    for ell in (7, 11, 13):
        for delta in (-4, -2, 2, 4):
            branch = 6 * ell - 3 if delta < 0 else 6 * ell + 3
            families.append(record(6 * ell + delta, ell, branch, -1))
    cofactor_five = record(126, 13, 125, -1)
    assert cofactor_five["branch_cofactor"] == 5
    assert cofactor_five["maximum_composite"]
    assert prime(127)
    failed_extensions = [record(26, 5, 27, 0), record(34, 5, 33, 0)]
    result = {
        "status": "The declared actual-support theorem cases and sharp failed endpoint extensions are exactly verified; A277439 remains open.",
        "declared_primes": [7, 11, 13], "declared_offsets": [-4, -2, 2, 4],
        "family_cases": families, "cofactor_five_case": cofactor_five,
        "failed_ell_five_endpoint_extensions": failed_extensions,
        "scope": "Fifteen specified roots only; no prefix scan and no original counterexample.",
    }
    Path(__file__).with_name("actual_support_audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "family_roots": [row["n"] for row in families],
        "family_valuations_S": [row["valuation_S"] for row in families],
        "cofactor_five": {key: cofactor_five[key]
                          for key in ("n", "ell", "child_maximum", "branch_cofactor", "valuation_S")},
        "failed_extensions": [{key: row[key] for key in ("n", "ell", "valuation_S")}
                              for row in failed_extensions],
    }, indent=2))


if __name__ == "__main__":
    main()
