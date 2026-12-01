#!/usr/bin/env python3
"""Separate literal-rational review of two externally reported inputs.

No code is imported from external_note_audit.  Divisors and primality
are checked by exhaustive integer trial division; canonical c-values
are calculated as reduced Python Fractions rather than source vectors.
"""

from functools import cache
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
import json


@cache
def proper_divisors(m):
    values = []
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            values.append(d)
            if d * d != m:
                values.append(m // d)
    return tuple(sorted(values))


@cache
def canonical(n):
    return Fraction(n) / prod(
        canonical(d)
        for m in (n - 1, n + 1)
        for d in proper_divisors(m)
    )


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def valuation(value, p):
    def order(m):
        result = 0
        while m % p == 0:
            result += 1
            m //= p
        return result

    return order(value.numerator) - order(value.denominator)


def main():
    here = Path(__file__).resolve().parent
    expected = json.loads(
        (here.parent / "external_note_audit/reported_examples_audit.json").read_text()
    )
    cases = []
    for case in expected["cases"]:
        n = case["n"]
        factors = case["neighbor_factors"]
        for offset, factorization in zip((-1, 1), factors):
            assert prod(p**e for p, e in factorization) == n + offset
            assert all(is_prime(p) for p, _ in factorization)
        children = proper_divisors(n - 1) + proper_divisors(n + 1)
        assert list(children) == case["children"]
        rows = [
            [valuation(canonical(d), p) for p in case["coordinates"]]
            for d in children
        ]
        assert rows == case["child_valuation_rows"]
        value = prod(canonical(d) for d in children)
        coordinates = [valuation(value, p) for p in case["coordinates"]]
        assert coordinates == case["S_valuations"]
        h2 = all(
            p * p < n + 1
            for factorization in factors
            if sum(e for _, e in factorization) > 1
            for p, _ in factorization
        )
        assert h2 == case["H2"]
        cases.append(
            {
                "n": n,
                "neighbor_factors": factors,
                "lower_neighbor_trial_bound": isqrt(n - 1),
                "children": children,
                "coordinates": case["coordinates"],
                "child_valuation_rows": rows,
                "S_valuations": coordinates,
                "H2": h2,
                "S_numerator_bits": value.numerator.bit_length(),
                "S_denominator_bits": value.denominator.bit_length(),
                "factor_squares": [
                    {"p": p, "square": p * p}
                    for factorization in factors
                    if sum(e for _, e in factorization) > 1
                    for p, _ in factorization
                ],
                "literal_rational_audit_passed": True,
            }
        )
    assert [row["n"] for row in cases] == [420039750, 323755688688]
    result = {
        "method": "Separate exhaustive trial-divisor and literal Fraction implementation; no imported audit code or symbolic primality oracle.",
        "scope": "Exactly the two supplied examples; mathematical data reviewed, external authorship attribution not re-researched.",
        "cases": cases,
        "canonical_states": canonical.cache_info().currsize,
        "all_assertions_passed": True,
    }
    output = here / "external_examples_review.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(output), "all_assertions_passed": True}))


if __name__ == "__main__":
    main()
