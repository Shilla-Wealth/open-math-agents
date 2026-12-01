#!/usr/bin/env python3
"""Independent literal-rational audit of fixed primitive-divisor failures.

This uses a forward proper-divisor product sieve, rather than the
originating memoized scalar valuation recurrence. No search is performed.
"""

from fractions import Fraction
from math import prod
from pathlib import Path
import json


def valuation(q: Fraction, p: int) -> int:
    a, b = q.numerator, q.denominator
    result = 0
    while a % p == 0:
        a //= p
        result += 1
    while b % p == 0:
        b //= p
        result -= 1
    return result


def record(q: Fraction) -> dict:
    return {"numerator": q.numerator, "denominator": q.denominator}


def main() -> None:
    bound = 6860
    c = [Fraction(1) for _ in range(bound)]
    D = [Fraction(1) for _ in range(bound + 1)]
    for n in range(2, bound):
        c[n] = Fraction(n) / (D[n - 1] * D[n + 1])
        for m in range(2 * n, bound + 1, n):
            D[m] *= c[n]

    terms = [c[17 ** j] for j in (1, 2, 3)]
    product = prod(terms, start=Fraction(1))
    values = [valuation(q, 7) for q in terms]
    branches = [valuation(D[m], 7) for m in (4912, 4914)]
    assert values == [0, 0, 0]
    assert branches == [7, -7]
    assert valuation(product, 7) == 0
    assert valuation(c[81], 11) == -1
    residues17 = [pow(17, j, 7) for j in range(1, 7)]
    residues3 = [pow(3, j, 11) for j in range(1, 6)]
    assert residues17 == [3, 2, 6, 4, 5, 1]
    assert residues3 == [3, 9, 5, 4, 1]
    assert 4912 == 2 ** 4 * 307
    assert 4914 == 2 * 3 ** 3 * 7 * 13

    support_checks = 0
    divisor_checks = 0
    for ell in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        for m in range(1, ell * ell):
            if m % ell not in (1, ell - 1):
                continue
            assert valuation(D[m], ell) == 0
            support_checks += 1
            for d in range(2, m):
                if m % d == 0:
                    assert valuation(c[d], ell) == 0
                    divisor_checks += 1
    # These boundaries explain hypotheses in the corrected theorem.
    assert valuation(D[10], 3) == -1  # 10=3^2+1 is outside the bound.
    assert valuation(D[8], 5) == 0  # 4+1=5 is prime, not composite.

    values19 = [valuation(c[19 ** j], 7) for j in (1, 2, 3)]
    assert values19 == [0, 1, 4]
    product19 = prod((c[19 ** j] for j in (1, 2, 3)), start=Fraction(1))
    assert valuation(product19, 7) == 5
    assert 19 * 19 - 19 + 1 == 7 ** 3

    band_counts = {"first": 0, "second": 0}
    for ell in (5, 7, 11, 19):
        for n in range(3, 8 * ell - 7, 2):
            own = valuation(Fraction(n), ell)
            first = own - sum(n == 2 * ell + s for s in (-1, 1))
            if n < 4 * ell - 3:
                assert valuation(c[n], ell) == first
                band_counts["first"] += 1
            second = (first
                      - sum(n == 4 * ell + s for s in (-1, 1))
                      + sum(n == 4 * ell + 3 * s for s in (-1, 1))
                      - 2 * sum(n == 6 * ell + s for s in (-1, 1))
                      + sum(n == 6 * ell + 3 * s for s in (-1, 1)))
            assert valuation(c[n], ell) == second
            band_counts["second"] += 1

    result = {
        "method": "standalone forward Fraction divisor-product sieve",
        "scope": "fixed auxiliary failures and declared support/band identities, no search",
        "base17_mod7": {
            "residues_exponents_1_through_6": residues17,
            "ordinary_order": 6,
            "first_signed_order": 3,
            "c_values": {str(17 ** j): record(c[17 ** j]) for j in (1, 2, 3)},
            "term_7_valuations": values,
            "D4912": record(D[4912]),
            "D4914": record(D[4914]),
            "neighbor_D_7_valuations": branches,
            "D17pow4": record(product),
            "D17pow4_7_valuation": 0,
        },
        "base3_mod11": {
            "residues_exponents_1_through_5": residues3,
            "ordinary_and_first_signed_order": 5,
            "c81": record(c[81]),
            "c81_11_valuation": -1,
        },
        "support_theorem_checks": {
            "primes": [2, 3, 5, 7, 11, 13, 17, 19, 23, 29],
            "M_cases": support_checks,
            "individual_proper_divisor_cases": divisor_checks,
            "v3_D10_outside_size_bound": -1,
            "v5_D8_missing_composite_neighbor": 0,
        },
        "base19_mod7_positive_sign": {
            "Phi6_19": 343,
            "term_7_valuations": values19,
            "D19pow4": record(product19),
            "D19pow4_7_valuation": 5,
        },
        "local_order_band_checks": {"primes": [5, 7, 11, 19], "counts": band_counts},
        "all_checks_passed": True,
    }
    path = Path(__file__).with_name("primitive_independent_checks.json")
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"output": str(path), "all_checks_passed": True}, indent=2))


if __name__ == "__main__":
    main()
