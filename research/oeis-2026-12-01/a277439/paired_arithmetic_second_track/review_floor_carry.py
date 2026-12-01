"""Independent finite audit of the doubled odd floor-carry theorem.

This program reads no originating research implementation or saved result.
It evaluates exactly N=2,...,11, the finite boundary of the written proof.
The rational recurrence is transcribed from statements/oeis-a277439.lean
using its literal i-indexed quotients, rather than a divisor sieve.
The infinite conclusion also uses the proved upper-band argument and the
published prime-interval theorem; this finite script does not prove it.
"""

from fractions import Fraction
from pathlib import Path
import json


def canonical_table(limit):
    values = [Fraction(0), Fraction(1)]
    for n in range(2, limit + 1):
        value = Fraction(n)
        for neighbor in (n + 1, n - 1):
            for i in range(1, n):
                quotient, remainder = divmod(neighbor, i + 1)
                if quotient < n and remainder == 0:
                    assert 1 <= quotient < n
                    value /= values[quotient]
        values.append(value)
    return values


def floor_product(n, values):
    value = Fraction(1)
    for d in range(3, n + 1, 2):
        value *= values[d] ** (n // d)
    return value


def valuation_integer(n, p):
    assert n > 0
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def valuation_rational(x, p):
    return (valuation_integer(x.numerator, p)
            - valuation_integer(x.denominator, p))


def main():
    values = canonical_table(22)
    witnesses = {2: 2, 3: 3, 4: 3, 5: 5, 6: 5,
                 7: 5, 8: 7, 9: 7, 10: 7, 11: 11}
    checks = []
    for n, p in witnesses.items():
        quotient = floor_product(2 * n, values) / floor_product(n, values) ** 2
        selected = []
        direct = Fraction(1)
        for d in range(3, 2 * n + 1, 2):
            weight = 2 * n // d - 2 * (n // d)
            assert weight in (0, 1)
            if weight:
                selected.append(d)
                direct *= values[d]
        assert direct == quotient
        assert quotient.denominator > 1
        exponent = valuation_rational(quotient, p)
        assert exponent == (-1 if n == 2 or p == n else -2)
        if n >= 3:
            assert 2 * n < 3 * p and p <= n
            observed = {d: valuation_rational(values[d], p)
                        for d in range(3, 2 * n + 1, 2)
                        if valuation_rational(values[d], p)}
            expected = {p: 1, 2 * p - 1: -1}
            if p < n:
                expected[2 * p + 1] = -1
            assert observed == expected
        checks.append({
            "N": n,
            "selected_odd_indices": selected,
            "numerator": quotient.numerator,
            "denominator": quotient.denominator,
            "witness_prime": p,
            "witness_valuation": exponent,
        })

    result = {
        "method": "literal i-indexed canonical Fraction recurrence; no imported research implementation",
        "evaluated_N": list(witnesses),
        "finite_boundary_checks": checks,
        "external_input": "Nagura 1952, printed p.180, theorem with n=2: 8<=x<p<(3/2)x for some prime p",
        "scope": "Independent finite boundary audit; written upper-band proof plus the cited prime-interval theorem gives all N>=2. Original A277439 is not proved.",
    }
    destination = Path(__file__).with_name("floor_carry_review_results.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
