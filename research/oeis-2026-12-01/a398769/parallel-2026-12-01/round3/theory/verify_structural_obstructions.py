#!/usr/bin/env python3
"""Exact checks for structural obstructions; not a counterexample to A398769."""

from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path


def v3(n: int) -> int:
    assert n > 0
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def describe(n: int) -> dict:
    digits = list(map(int, str(n)))
    value = v3(n)
    return {
        "number": str(n),
        "digits": sorted(set(digits)),
        "length": len(digits),
        "digit_sum": sum(digits),
        "valuation": value,
        "unit_quotient": str(n // 3**value),
        "unit_quotient_mod_3": (n // 3**value) % 3,
        "weighted_inequality_holds": 2 * value <= sum(digits) - 1,
    }


def shifted_coefficients(n: int) -> list[int]:
    digits = list(map(int, reversed(str(n))))
    return [
        sum(digits[i] * comb(i, j) for i in range(j, len(digits)))
        for j in range(len(digits))
    ]


def profile_pair(low: int, high: int) -> dict:
    ml, mh = shifted_coefficients(low), shifted_coefficients(high)
    vl, vh = list(map(v3, ml)), list(map(v3, mh))
    assert vl == vh
    assert sum(x * 9**i for i, x in enumerate(ml)) == low
    assert sum(x * 9**i for i, x in enumerate(mh)) == high
    assert set(str(low)) <= {"1", "3"} and set(str(high)) <= {"1", "3"}
    assert sum(map(int, str(low))) == sum(map(int, str(high)))
    assert v3(low) < v3(high)
    return {
        "low": describe(low),
        "high": describe(high),
        "shifted_coefficients_low": ml,
        "shifted_coefficients_high": mh,
        "common_shifted_coefficient_valuation_profile": vl,
        "difference": str(high - low),
        "difference_valuation": v3(high - low),
    }


def f(x: int) -> int:
    return x**4 + 3 * x**3 + 3 * x**2 + x + 1


def derivative_f(x: int) -> int:
    return 4 * x**3 + 9 * x**2 + 6 * x + 1


def hensel_bases(last_precision: int) -> list[dict]:
    root, modulus = 10, 27
    assert v3(f(root)) == 3 and derivative_f(root) % 3 != 0
    results = []
    for precision in range(3, last_precision + 1):
        if precision > 3:
            new_modulus = 3 * modulus
            lifts = [root + k * modulus for k in range(3)
                     if f(root + k * modulus) % new_modulus == 0]
            assert len(lifts) == 1
            root, modulus = lifts[0], new_modulus
        base = root if root % 2 == 0 else root + modulus
        assert base > 3 and base % 2 == 0 and base % 27 == 10
        assert v3(base - 1) == 2 and v3(f(base)) >= precision
        results.append({
            "precision": precision,
            "modulus": modulus,
            "least_root": root,
            "even_base": base,
            "value": str(f(base)),
            "value_valuation": v3(f(base)),
            "coefficient_sum": 9,
            "base_minus_one_valuation": 2,
        })
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    positive_relaxations = [describe(n) for n in (1112211, 13122)]
    assert all(not x["weighted_inequality_holds"] for x in positive_relaxations)
    boundary_relaxation = describe(21111111)
    assert not boundary_relaxation["weighted_inequality_holds"]
    assert 31111111 == 21111111 + 10**7
    data = {
        "status": "obstructions to proposed proof relaxations; original inequalities remain open",
        "positive_coefficient_relaxations": positive_relaxations,
        "partial_endpoint_relaxation": boundary_relaxation,
        "taylor_profile_pairs": [
            profile_pair(111311111313, 111311111331),
            profile_pair(311111111111111131113, 313111111111111131111),
        ],
        "fixed_polynomial": {
            "coefficients_constant_first": [1, 1, 3, 3, 1],
            "value_at_10": f(10),
            "valuation_at_10": v3(f(10)),
            "derivative_at_10": derivative_f(10),
            "hensel_bases": hensel_bases(30),
        },
    }
    if args.output:
        args.output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({
        "verified": True,
        "positive_relaxation_valuations": [x["valuation"] for x in positive_relaxations],
        "partial_endpoint_valuation": boundary_relaxation["valuation"],
        "identical_taylor_profiles": len(data["taylor_profile_pairs"]),
        "hensel_bases_checked": len(data["fixed_polynomial"]["hensel_bases"]),
        "note": "No listed value is a counterexample to the exact base-10 {1,3} inequality or A398769.",
    }, indent=2))


if __name__ == "__main__":
    main()
