"""Exact bounded checks of the odd floor-carry construction.

The all-N theorem is proved in CARRY_CONSTRUCTION.md.  This script checks
only its finite boundary N=2,...,11 and the two predeclared examples
N=284,22575.  It does not search for an A277439 counterexample, solve an
optimization model, or extend an original-conjecture verification prefix.

Small cases use the literal rational recurrence with trial divisors.  The
two larger checks independently propagate one canonical prime coordinate;
they do not assume the upper-band formula used in the written proof.
"""

from fractions import Fraction
from functools import cache
from math import isqrt
from pathlib import Path
import json


SMALL_WITNESSES = ((2, 2), (3, 3), (4, 3), (5, 5), (6, 5),
                   (7, 5), (8, 7), (9, 7), (10, 7), (11, 11))
DECLARED_LARGE_WITNESSES = ((284, 283), (22575, 22571))


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def vp_integer(n, p):
    assert n > 0 and p >= 2
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def vp_rational(x, p):
    return vp_integer(x.numerator, p) - vp_integer(x.denominator, p)


@cache
def proper_divisors(n):
    result = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            result.update((d, n // d))
    return tuple(sorted(result))


@cache
def canonical_fraction(n):
    if n < 2:
        return Fraction(1)
    denominator = Fraction(1)
    for m in (n - 1, n + 1):
        for d in proper_divisors(m):
            assert 1 < d < n
            denominator *= canonical_fraction(d)
    return Fraction(n) / denominator


def carry(a, b, d):
    value = (a + b) // d - a // d - b // d
    assert value in (0, 1)
    return value


def small_fraction(n):
    result = Fraction(1)
    selected = []
    for d in range(3, 2 * n + 1, 2):
        if carry(n, n, d):
            result *= canonical_fraction(d)
            selected.append(d)
    return result, selected


def canonical_coordinate(limit, p):
    """Ascending proper-divisor propagation, with Python integers."""
    values = [0] * (limit + 1)
    proper_sums = [0] * (limit + 2)
    for n in range(2, limit + 1):
        values[n] = (vp_integer(n, p) - proper_sums[n - 1]
                     - proper_sums[n + 1])
        for multiple in range(2 * n, limit + 2, n):
            proper_sums[multiple] += values[n]
    return values


def main():
    small = []
    for n, p in SMALL_WITNESSES:
        assert prime(p)
        value, selected = small_fraction(n)
        expected = -1 if n == 2 or p == n else -2
        assert value.denominator > 1
        assert vp_rational(value, p) == expected
        if n > 2:
            assert p % 2 == 1 and 2 * n < 3 * p and p <= n
        small.append({
            "N": n, "prime": p, "selected_indices": selected,
            "numerator": value.numerator, "denominator": value.denominator,
            "prime_valuation": expected,
        })

    large = []
    for n, p in DECLARED_LARGE_WITNESSES:
        assert prime(p) and p % 2 == 1 and 2 * n < 3 * p and p < n
        values = canonical_coordinate(2 * n, p)
        nonzero_odd = [(d, values[d]) for d in range(3, 2 * n + 1, 2)
                       if values[d]]
        assert nonzero_odd == [(p, 1), (2 * p - 1, -1), (2 * p + 1, -1)]
        at_n = sum((n // d) * values[d] for d in range(3, n + 1, 2))
        at_2n = sum((2 * n // d) * values[d] for d in range(3, 2 * n + 1, 2))
        product_valuation = sum(carry(n, n, d) * values[d]
                                for d in range(3, 2 * n + 1, 2))
        assert (at_n, at_2n, product_valuation) == (1, 0, -2)
        assert product_valuation == at_2n - 2 * at_n
        large.append({
            "N": n, "prime": p,
            "nonzero_odd_c_coordinates": nonzero_odd,
            "valuation_F_odd_N": at_n,
            "valuation_F_odd_2N": at_2n,
            "valuation_binary_carry_product": product_valuation,
            "number_of_selected_indices": sum(carry(n, n, d)
                                               for d in range(3, 2 * n + 1, 2)),
            "method": "independent canonical scalar propagation",
        })

    result = {
        "status": "The doubled odd floor-carry product is nonintegral for every N>=2, by the written theorem; A277439 remains open.",
        "all_parameter_external_input": "Nagura 1952, p.180: x>=8 implies a prime x<p<3x/2. Apply x=2N/3 for N>=12.",
        "small_literal_rational_checks": small,
        "two_predeclared_large_checks": large,
        "scope": [
            "Only N=2,...,11 and the two declared large examples were evaluated.",
            "The infinite conclusion uses the written upper-band proof and the cited prime-interval theorem, not a finite scan.",
            "The general asymmetric carry family and arbitrary binary odd products remain unresolved.",
        ],
    }
    target = Path(__file__).with_name("carry_construction_results.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
