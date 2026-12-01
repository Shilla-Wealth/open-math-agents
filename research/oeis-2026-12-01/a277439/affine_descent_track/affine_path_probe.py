#!/usr/bin/env python3
"""Exact affine-path lift; bounded graph-prototype test, not an interval extension.

C_n(t)=(n+t)/prod C_d(t/q), one factor for each exact edge n+/-1=q*d.
Each C_n is stored as K*prod(t+A)^e_A over rational K and positive integer A.
All original branch multiplicities are retained.
"""

from fractions import Fraction
from functools import cache
from math import isqrt
from pathlib import Path
import json
import sympy as sp


@cache
def proper_divisors(m):
    ds = set()
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            ds.update((d, m // d))
    return tuple(sorted(ds))


@cache
def direct_c(n):
    result = Fraction(n)
    for m in (n - 1, n + 1):
        for d in proper_divisors(m):
            result /= direct_c(d)
    return result


@cache
def affine_c(n):
    constant = Fraction(1)
    factors = {n: 1}
    for m in (n - 1, n + 1):
        for d in proper_divisors(m):
            q = m // d
            child_constant, child_factors = affine_c(d)
            degree = sum(e for _, e in child_factors)
            constant *= Fraction(q) ** degree / child_constant
            for a, e in child_factors:
                factors[q * a] = factors.get(q * a, 0) - e
    return constant, tuple(sorted((a, e) for a, e in factors.items() if e))


def affine_S(n):
    constant, factors = affine_c(n)
    result = {a: -e for a, e in factors}
    result[n] = result.get(n, 0) + 1
    return 1 / constant, tuple(sorted((a, e) for a, e in result.items() if e))


def evaluate(data, t):
    constant, factors = data
    result = constant
    for a, e in factors:
        result *= (Fraction(t) + a) ** e
    return result


@cache
def direct_affine_c(n, t):
    """Independent recursive evaluation, with no linear-factor collection."""
    result = Fraction(n) + t
    for m in (n - 1, n + 1):
        for d in proper_divisors(m):
            result /= direct_affine_c(d, t / (m // d))
    return result


def divisor_count(n):
    return 1 if n == 1 else len(proper_divisors(n)) + 2


def first_offset_multiplicity(a):
    r, u = 0, a
    while u % 2 == 0:
        r += 1
        u //= 2
    if u == 1:
        return r // 2
    return (r // 2 + 1) * divisor_count(u) - 2 * int(r % 2 == 0)


def polynomials(data, t):
    constant, factors = data
    numerator = sp.Integer(constant.numerator)
    denominator = sp.Integer(constant.denominator)
    for a, e in factors:
        if e > 0:
            numerator *= (t + a) ** e
        else:
            denominator *= (t + a) ** -e
    return sp.Poly(numerator, t), sp.Poly(denominator, t)


def main():
    t = sp.Symbol("t")
    examples = []
    for n in (10, 14, 26, 28):
        data = affine_S(n)
        numerator, denominator = polynomials(data, t)
        at_zero = evaluate(data, 0)
        assert at_zero == Fraction(n) / direct_c(n)
        for shift in (0, 1, 3, 4):
            direct = Fraction(n + shift) / direct_affine_c(n, Fraction(shift))
            assert direct == evaluate(data, shift)
        examples.append({
            "n": n,
            "constant": str(data[0]),
            "linear_factors_A_exponent": data[1],
            "value_at_zero": str(at_zero),
            "value_at_one": str(evaluate(data, 1)),
            "value_at_three": str(evaluate(data, 3)),
            "value_at_four": str(evaluate(data, 4)),
            "degree_at_infinity": numerator.degree() - denominator.degree(),
            "unit_equation_denominator_minus_numerator": str(
                (denominator - numerator).as_expr()),
        })
    # These are frozen dependency graphs with n<=100.  No canonical c-index
    # beyond 100 is searched, and roots are candidates for the lifted graph
    # only.  An original-recurrence counterexample would require all extra
    # divisors and every shifted-node integrality condition to be checked.
    roots = []
    tested = 0
    skipped_degree = []
    max_degree = 60
    multiplicity_checks = 0
    for n in range(2, 101):
        _, factors = affine_S(n)
        exponent = dict(factors)
        for a in (n - 1, n + 1):
            assert exponent.get(a, 0) == first_offset_multiplicity(a)
            multiplicity_checks += 1
    for n in range(3, 101):
        data = affine_S(n)
        assert evaluate(data, 0) == Fraction(n) / direct_c(n)
        if not data[1] and data[0] == 1:
            continue
        numerator, denominator = polynomials(data, t)
        equation = numerator - denominator
        if equation.degree() > max_degree:
            skipped_degree.append({"n": n, "degree": equation.degree()})
            continue
        tested += 1
        for root, multiplicity in sp.polys.polytools.ground_roots(equation).items():
            if root <= 0:
                continue
            rational = Fraction(int(sp.numer(root)), int(sp.denom(root)))
            assert evaluate(data, rational) == 1
            roots.append({"n": n, "positive_rational_shift": str(root),
                          "multiplicity": multiplicity,
                          "shifted_root": str(n + root)})
    output = {
        "examples": examples,
        "prototype_bound": 100,
        "degree_cap": max_degree,
        "nontrivial_prototypes_factored": tested,
        "first_offset_multiplicity_checks": multiplicity_checks,
        "direct_affine_evaluation_checks": 16,
        "skipped_degree": skipped_degree,
        "positive_rational_unit_shifts": roots,
        "canonical_scan_extension": False,
    }
    destination = Path(__file__).with_name("affine_path_probe_results.json")
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
