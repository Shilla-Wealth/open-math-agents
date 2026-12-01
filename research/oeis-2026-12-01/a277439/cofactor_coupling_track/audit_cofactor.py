"""Independent exact audit of the A277439 cofactor-band note.

Standard library only.  The scalar-valuation implementation enumerates
divisors from a trial factorization; the literal-rational implementation
uses paired trial divisors.  Neither imports prior search code or data.
The finite checks audit the written arguments; they do not prove A277439.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


@cache
def factor(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            exponent = 0
            while n % d == 0:
                n //= d
                exponent += 1
            out.append((d, exponent))
        d += 1 if d == 2 else 2
    if n > 1:
        out.append((n, 1))
    return tuple(out)


def is_prime(n):
    return n >= 2 and factor(n) == ((n, 1),)


@cache
def divisors_from_factorization(n):
    out = [1]
    for p, exponent in factor(n):
        out = [d * p**j for d in out for j in range(exponent + 1)]
    return tuple(sorted(out))


def proper_divisors_trial(n):
    # Does not use factor() or divisors_from_factorization().
    out = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            out.add(d)
            out.add(n // d)
    return tuple(sorted(out))


def natural_valuation(p, n):
    assert n > 0
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


@cache
def scalar_valuation(p, n):
    assert n >= 1 and is_prime(p)
    if n == 1:
        return 0
    result = natural_valuation(p, n)
    for neighbor in (n - 1, n + 1):
        for d in divisors_from_factorization(neighbor)[1:-1]:
            result -= scalar_valuation(p, d)
    return result


@cache
def rational_c(n):
    assert n >= 1
    value = Fraction(n)
    for neighbor in (n - 1, n + 1):
        for d in proper_divisors_trial(neighbor):
            assert 1 < d < neighbor and d < n
            value /= rational_c(d)
    return value


def rational_valuation(p, value):
    return natural_valuation(p, abs(value.numerator)) - natural_valuation(
        p, value.denominator
    )


def rational_D(n):
    return prod((rational_c(d) for d in proper_divisors_trial(n)), start=Fraction(1))


def scalar_D(p, n):
    return sum(scalar_valuation(p, d) for d in divisors_from_factorization(n)[1:-1])


def endpoint(a):
    result = 1
    while a > 1 and a % 2 == 0:
        a //= 2
        result *= -1
    return result if a == 1 else 0


@cache
def kernel(a, b):
    if abs(b) >= a:
        return 0
    result = int(b == 0)
    for q in divisors_from_factorization(a)[1:]:
        for epsilon in (-1, 1):
            if (b - epsilon) % q == 0:
                result -= kernel(a // q, (b - epsilon) // q)
    return result


def whole_kernel_polynomials(limit):
    polys = {1: {0: 1}}
    for a in range(2, limit + 1):
        result = Counter({0: 1})
        for q in range(2, a + 1):
            if a % q == 0:
                for b, value in polys[a // q].items():
                    result[q * b - 1] -= value
                    result[q * b + 1] -= value
        polys[a] = {b: value for b, value in result.items() if value}
    return polys


def alias_valuation(p, n):
    total = 0
    power = p
    while power <= n:
        lo = n // (power + 1) + 1
        hi = (n - 1) // (power - 1)
        for a in range(lo, hi + 1):
            total += kernel(a, n - a * power)
        power *= p
    return total


def main():
    polys = whole_kernel_polynomials(10)
    minima = []
    minimum_two_positions = []
    polynomial_checks = 0
    for a in range(1, 11):
        eligible = []
        for b in range(-a, a + 1):
            assert kernel(a, b) == polys[a].get(b, 0), (a, b)
            polynomial_checks += 1
            if abs(b) < a and (a + b) % 2:
                eligible.append(kernel(a, b))
                if kernel(a, b) == -2:
                    minimum_two_positions.append([a, b])
        minima.append(min(eligible))
    assert minima == [1, -1, 0, -1, 0, -2, 0, -2, 0, -2]
    assert minimum_two_positions == [[6, -1], [6, 1], [8, -1], [8, 1], [10, -1], [10, 1]]

    primes = [p for p in range(3, 100) if is_prime(p)]
    cofactor_checks = []
    zeros = []
    for p in primes:
        if p < 23:
            continue
        for t in range(3, 11 * (p - 1), 2):
            ds = divisors_from_factorization(t)
            if len(ds) <= 2 or t % p == 0 or ds[-2] >= p:
                continue
            actual = scalar_D(p, p * t)
            expected = len(ds) - 1 + scalar_valuation(p, t)
            literal = rational_valuation(p, rational_D(p * t))
            assert actual == expected == literal, (p, t, actual, expected, literal)
            assert actual >= len(ds) - 3
            assert (actual == 0) == (len(ds) == 3 and t == 10 * p - 1)
            if actual == 0:
                zeros.append([p, t])
            cofactor_checks.append([p, t, len(ds), scalar_valuation(p, t), actual])

    repeated_checks = []
    for p in primes:
        for q in primes:
            if q >= p:
                continue
            actual = scalar_D(p, p * p * q)
            expected = 4 + endpoint(p + 1)
            literal = rational_valuation(p, rational_D(p * p * q))
            assert actual == expected == literal, (p, q, actual, expected, literal)
            repeated_checks.append([p, q, actual])

    p, q, m, n = 281, 53, 789329, 789330
    assert p * q * q == m == n - 1 and q * q == 10 * p - 1
    assert is_prime(p) and is_prime(q) and is_prime(n + 1)
    ds = divisors_from_factorization(m)[1:-1]
    assert ds == (53, 281, 2809, 14893)
    rows = {
        str(prime): [[d, scalar_valuation(prime, d)] for d in ds]
        for prime in (p, q)
    }
    denominator = rational_D(n - 1) * rational_D(n + 1)
    c_value = rational_c(n)
    assert c_value * denominator == n
    expected_D = {p: 0, q: 3}
    coordinate_checks = []
    for prime in (p, q):
        for d in tuple(ds) + (n,):
            recursive = scalar_valuation(prime, d)
            literal = rational_valuation(prime, rational_c(d))
            alias = alias_valuation(prime, d)
            assert recursive == literal == alias, (prime, d, recursive, literal, alias)
            coordinate_checks.append([prime, d, recursive])
        assert rational_valuation(prime, denominator) == expected_D[prime]
        assert rational_valuation(prime, c_value) == -expected_D[prime]
    assert p * p < n + 1
    assert c_value != n

    output = {
        "status": "Independent exact checks passed; this is not a proof of unrestricted A277439.",
        "kernel_minima": minima,
        "kernel_minimum_minus_two_positions": minimum_two_positions,
        "independent_polynomial_coefficient_checks": polynomial_checks,
        "cofactor_scope": "23 <= prime p < 100; odd composite 3 <= t < 11(p-1); p does not divide t; largest proper divisor of t < p",
        "cofactor_cases": len(cofactor_checks),
        "cofactor_zero_cases": zeros,
        "repeated_largest_prime_scope": "distinct odd primes q < p < 100",
        "repeated_largest_prime_cases": len(repeated_checks),
        "exception": {
            "n": n,
            "neighbors": {str(n - 1): [[q, 2], [p, 1]], str(n + 1): [[n + 1, 1]]},
            "proper_divisor_valuations": rows,
            "three_method_coordinate_checks": coordinate_checks,
            "denominator_valuations": {str(prime): expected_D[prime] for prime in (p, q)},
            "c_n_numerator": str(c_value.numerator),
            "c_n_denominator": str(c_value.denominator),
            "c_n_numerator_bits": c_value.numerator.bit_length(),
            "c_n_denominator_bits": c_value.denominator.bit_length(),
            "trial_division_primality": True,
            "h2": True,
        },
        "cofactor_records": cofactor_checks,
        "repeated_largest_prime_records": repeated_checks,
        "failures": [],
    }
    path = Path(__file__).with_name("cofactor_independent_audit.json")
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({k: v for k, v in output.items() if k not in (
        "cofactor_records", "repeated_largest_prime_records"
    )}, indent=2))


if __name__ == "__main__":
    main()
