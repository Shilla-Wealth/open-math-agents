#!/usr/bin/env python3
"""Exact, bounded audits of exceptional-square source identities.

No interval scan or parameter search is performed.  The four small prime
parameters and two auxiliary failures are evaluated by the literal source
recurrence.  The existing r=43 input is checked only by its short alias
certificate; its full source vector is deliberately not computed.
"""

from functools import cache
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
import json


@cache
def factorization(n):
    assert n >= 1
    factors = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            multiplicity = 0
            while n % q == 0:
                n //= q
                multiplicity += 1
            factors.append((q, multiplicity))
        q = 3 if q == 2 else q + 2
    if n > 1:
        factors.append((n, 1))
    return tuple(factors)


@cache
def divisors(n):
    result = [1]
    for p, multiplicity in factorization(n):
        previous = tuple(result)
        for exponent in range(1, multiplicity + 1):
            result.extend(d * p**exponent for d in previous)
    return tuple(sorted(result))


@cache
def proper_divisors(n):
    return divisors(n)[1:-1] if n >= 2 else ()


@cache
def children(n):
    # Concatenation preserves multiplicities across the two branches.
    return proper_divisors(n - 1) + proper_divisors(n + 1)


def ord2(n):
    assert n >= 1
    return (n & -n).bit_length() - 1


def tau(n):
    return prod(e + 1 for _, e in factorization(n))


@cache
def scalar_valuation(n):
    if n < 2:
        return 0
    return ord2(n) - sum(scalar_valuation(d) for d in children(n))


@cache
def source_vector(n):
    """All F_(2^j)(n), for 1 <= j <= floor(log2(n))."""
    if n < 2:
        return ()
    length = n.bit_length() - 1
    values = [int(j <= ord2(n)) for j in range(1, length + 1)]
    for d in children(n):
        for j, value in enumerate(source_vector(d)):
            values[j] -= value
    return tuple(values)


@cache
def literal_c(n):
    if n <= 1:
        return Fraction(1)
    return Fraction(n) / prod(literal_c(d) for d in children(n))


@cache
def kernel(a, b):
    b = abs(b)
    if a < 1 or b >= a:
        return 0
    # The odd-index support bound is an established theorem. It keeps
    # the large r=43 outer aliases independent of large factor searches.
    if a % 2 and b > (a - 1) // 2:
        return 0
    # For a=2u with u odd, h(a)<=u+(u-1)/2=(3a-2)/4.
    if a % 4 == 2 and 4 * b > 3 * a - 2:
        return 0
    return int(b == 0) - sum(
        kernel(a // h, (b + sign) // h)
        for sign in (-1, 1)
        for h in divisors(gcd(a, b + sign))
        if h > 1
    )


def alias_rows(n, q):
    lo = n // (q + 1) + 1
    hi = (n - 1) // (q - 1)
    return [
        {"a": a, "b": n - a * q, "coefficient": kernel(a, n - a * q)}
        for a in range(lo, hi + 1)
    ]


def audit_top(r):
    assert r == 1 or r % 4 == 3
    t = 2**r
    p = 3 * t - 1
    n = p * p + 1
    w = 3 * t // 2 - 1
    q = 2 * t
    rows = alias_rows(n, q)
    top = sum(row["coefficient"] for row in rows)
    assert top == tau(w) - 1
    high_rows = []
    for j in range(r + 2, n.bit_length()):
        row = alias_rows(n, 2**j)
        assert sum(x["coefficient"] for x in row) == 0
        high_rows.append({"j": j, "aliases": row})
    if r >= 3:
        a = 9 * t // 2 - 3
        assert gcd(a - 1, 2 * t + 1) == 1
        assert gcd(a - 1, 2 * t + 3) == 1
        assert gcd(a + 1, 2 * t - 1) == 1
        assert gcd(a + 1, 2 * t - 3) == 1
    return {
        "r": r,
        "p": p,
        "n": n,
        "w": w,
        "w_factors": factorization(w),
        "top_source_modulus": q,
        "top_source_value": top,
        "top_aliases": rows,
        "higher_sources": high_rows,
    }


def main():
    modular_residues = {
        "2^14 mod43": pow(2, 14, 43),
        "20^14 mod43": pow(20, 14, 43),
        "2^9 mod19": pow(2, 9, 19),
        "11^9 mod19": pow(11, 9, 19),
    }
    assert tuple(modular_residues.values()) == (1, 36, 18, 1)

    expected = {
        1: [5, 1],
        3: [23, 9, 2, 1],
        7: [788, 251, 100, 36, 9, 4, 3, 1],
        11: [21861, 6562, 2096, 606, 253, 100, 63, 30, 16, 12, 4, 3],
    }
    small_parameters = []
    for r, prefix in expected.items():
        audit = audit_top(r)
        n = audit["n"]
        p = audit["p"]
        assert factorization(p) == ((p, 1),)
        vector = source_vector(n)
        assert list(vector[: len(prefix)]) == prefix
        assert all(x == 0 for x in vector[len(prefix) :])
        assert sum(vector) == scalar_valuation(n)
        assert vector[r] == audit["top_source_value"]
        assert all(x == 0 for x in vector[r + 1 :])
        audit.update(
            source_vector=vector,
            valuation_2=sum(vector),
            lower_aggregate=sum(vector[:r]),
            denominator_valuation_2=ord2(n) - sum(vector),
        )
        small_parameters.append(audit)

    assert literal_c(26) == Fraction(832, 27)

    failures = []
    for n, expected_prefix in (
        (27890, [175, 42, 15, 2, -4, -2]),
        (47450, [-51, -15, -2, -6, -1, -2, -1]),
    ):
        vector = source_vector(n)
        assert list(vector[: len(expected_prefix)]) == expected_prefix
        assert all(x == 0 for x in vector[len(expected_prefix) :])
        assert sum(vector) == scalar_valuation(n)
        rational = literal_c(n)
        literal_valuation = ord2(rational.numerator) - ord2(rational.denominator)
        assert literal_valuation == sum(vector)
        failures.append(
            {
                "n": n,
                "source_vector": vector,
                "negative_tail_sums": [
                    {"j": j, "sum": sum(vector[j - 1 :])}
                    for j in range(1, len(vector) + 1)
                    if sum(vector[j - 1 :]) < 0
                ],
                "valuation_2": sum(vector),
                "denominator_valuation_2": ord2(n) - sum(vector),
                "literal_numerator_bits": rational.numerator.bit_length(),
                "literal_denominator_bits": rational.denominator.bit_length(),
            }
        )
    assert factorization(167) == ((167, 1),)
    assert 167 % 8 == 7 and 167**2 + 1 == 27890
    assert 47450 % 24 == 2

    large_top = audit_top(43)
    assert large_top["w_factors"] == ((11, 1), (2389, 1), (502079209, 1))
    assert large_top["top_source_value"] == 7
    # factorization() uses exhaustive trial division; each remaining
    # factor is prime after the loop has passed its square-root bound.
    assert all(factorization(q) == ((q, 1),) for q, _ in large_top["w_factors"])

    report = {
        "scope": "Four fixed prime parameters, two fixed auxiliary failures, and the top-source certificate at the existing r=43 H2 input. No prefix scan; no family noncancellation claim.",
        "modular_residues": modular_residues,
        "small_parameters": small_parameters,
        "r1_literal_value": str(literal_c(26)),
        "auxiliary_failures": failures,
        "r43_top_source_only": large_top,
        "cache_sizes": {
            "source_vector": source_vector.cache_info().currsize,
            "scalar_valuation": scalar_valuation.cache_info().currsize,
            "literal_c": literal_c.cache_info().currsize,
            "kernel": kernel.cache_info().currsize,
        },
        "all_assertions_passed": True,
    }
    output = Path(__file__).with_name("source_checks.json")
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"output": str(output), "all_assertions_passed": True, "cache_sizes": report["cache_sizes"]}, indent=2))


if __name__ == "__main__":
    main()
