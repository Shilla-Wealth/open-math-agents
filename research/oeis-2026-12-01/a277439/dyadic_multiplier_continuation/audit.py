#!/usr/bin/env python3
"""Exact, fixed-parameter audits of the general dyadic multiplier theorem."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt
import json


@lru_cache(None)
def divisors_gt_one(n):
    out = []
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    if n >= 2:
        out.append(n)
    return tuple(sorted(out))


@lru_cache(None)
def kernel(a, b):
    if abs(b) >= a:
        return 0
    return int(b == 0) - sum(
        kernel(a // k, (b - e) // k)
        for e in (-1, 1)
        for k in divisors_gt_one(gcd(a, b - e))
    )


def polynomial_kernels(limit):
    """Independent forward Laurent construction, retaining whole polynomials."""
    polynomials = [None] * (limit + 1)
    for a in range(1, limit + 1):
        p = defaultdict(int)
        p[0] = 1
        for q in range(2, a + 1):
            if a % q == 0:
                for b, value in polynomials[a // q].items():
                    p[q * b - 1] -= value
                    p[q * b + 1] -= value
        polynomials[a] = {b: value for b, value in p.items() if value}
    return polynomials


def ingredients(a, b, u):
    ds = (1,) + divisors_gt_one(u)
    r = kernel(a * u, b * u)
    h = sum(kernel(a * d, b * d) for d in ds)
    g = {
        delta: sum(
            kernel(a * u // (1 << j), (b * u + delta) // (1 << j))
            for j in range(1, a.bit_length())
            if (b * u + delta) % (1 << j) == 0
        )
        for delta in (-1, 1)
    }
    return r, h, g


def predicted(a, b, u, t, epsilon):
    r, h, g = ingredients(a, b, u)
    j = int(u == 1 and b == -epsilon)
    if t == 0:
        return h - r - j
    if t % 2:
        return j - g[-epsilon]
    return h + g[-epsilon] - j


@lru_cache(None)
def vp_c(n, p):
    if n == 1:
        return 0
    x, source = n, 0
    while x % p == 0:
        x //= p
        source += 1
    return source - sum(
        vp_c(d, p)
        for m in (n - 1, n + 1)
        for d in divisors_gt_one(m)
        if d < m
    )


@lru_cache(None)
def literal_c(n):
    """Literal canonical recurrence, using quotient-loop divisor enumeration."""
    if n == 1:
        return Fraction(1)
    result = Fraction(n)
    for m in (n - 1, n + 1):
        for q in range(2, m):
            if m % q == 0:
                result /= literal_c(m // q)
    return result


def integer_vp(x, p):
    value = 0
    while x % p == 0:
        x //= p
        value += 1
    return value


def main():
    polys = polynomial_kernels(80)
    polynomial_checks = 0
    for a in range(1, 81):
        for b in range(-a, a + 1):
            assert kernel(a, b) == polys[a].get(b, 0), (a, b)
            polynomial_checks += 1

    formula_checks = 0
    for s in range(1, 6):
        a = 1 << s
        for b in range(1 - a, a, 2):
            for u in (1, 3, 5, 7, 9, 15, 21, 25, 35):
                r, h, g = ingredients(a, b, u)
                assert r == -g[-1] - g[1]
                for t in range(5):
                    for epsilon in (-1, 1):
                        target = -kernel(a * (1 << t) * u,
                                         b * (1 << t) * u + epsilon)
                        assert predicted(a, b, u, t, epsilon) == target, (
                            a, b, u, t, epsilon, target)
                        formula_checks += 1

    assert ingredients(8, 3, 5) == (1, 3, {-1: -2, 1: 1})
    complete_checks, literal_checks, examples = 0, 0, []
    for t, p in ((0, 59), (1, 83), (2, 163), (3, 331)):
        for sigma in (-1, 1):
            for epsilon in (-1, 1):
                n = 5 * (1 << t) * (8 * p + 3 * sigma) + epsilon
                f = predicted(8, 3 * sigma, 5, t, epsilon)
                assert p > 40 * (1 << t) and n % p != 0 and f != 0
                observed = -vp_c(n, p)
                assert observed == f, (n, p, f, observed)
                complete_checks += 1
                if t <= 1:
                    rat = literal_c(n)
                    observed_literal = -(integer_vp(rat.numerator, p)
                                         - integer_vp(rat.denominator, p))
                    assert observed_literal == f and rat != n
                    literal_checks += 1
                examples.append(dict(n=n, t=t, p=p, sigma=sigma,
                                     epsilon=epsilon, denominator_vp=f))

    # This is a check of the separate smooth-path lemma's implication,
    # not its proof. All choices are declared here, not enlarged adaptively.
    rough_branch_checks = 0
    for a, b, u in ((4, 1, 17), (4, 1, 85), (8, 3, 17), (8, 3, 85),
                    (8, 5, 133), (16, 7, 37), (16, 7, 111)):
        r, h, g = ingredients(a, b, u)
        assert r == 0 and g == {-1: 0, 1: 0}
        rough_branch_checks += 1
    for t, p in ((0, 683), (2, 2729)):
        for sigma in (-1, 1):
            for epsilon in (-1, 1):
                u = 85  # 5 times the first prime >= 2a=16.
                n = u * (1 << t) * (8 * p + 3 * sigma) + epsilon
                assert p > 8 * u * (1 << t)
                assert predicted(8, 3 * sigma, u, t, epsilon) == 3
                assert -vp_c(n, p) == 3
                complete_checks += 1
    report = dict(polynomial_coefficient_checks=polynomial_checks,
                  general_multiplier_checks=formula_checks,
                  complete_canonical_valuation_checks=complete_checks,
                  literal_fraction_checks=literal_checks,
                  rough_branch_checks=rough_branch_checks,
                  family_examples=examples,
                  scope="Fixed diagnostics; not a new consecutive interval or full proof")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
