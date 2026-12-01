#!/usr/bin/env python3
"""Exact fixed-input audit of a negative largest-own-prime coordinate.

This implementation uses literal fractions and exhaustive trial divisors.
It reads no discovery state and performs no interval or parameter search.
"""

from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
import json


@cache
def divisors(n):
    out = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return tuple(sorted(out))


def proper(n):
    return tuple(d for d in divisors(n) if 1 < d < n)


@cache
def c(n):
    if n == 1:
        return Fraction(1)
    return Fraction(n) / prod(c(d) for m in (n - 1, n + 1) for d in proper(m))


def valuation(x, p):
    a, b = x.numerator, x.denominator
    value = 0
    while a % p == 0:
        a //= p
        value += 1
    while b % p == 0:
        b //= p
        value -= 1
    return value


@cache
def centered(a, b):
    if abs(b) >= a:
        return 0
    result = int(b == 0)
    for sign in (-1, 1):
        for k in divisors(gcd(a, b + sign)):
            if k > 1:
                result -= centered(a // k, (b + sign) // k)
    return result


def rational(x):
    return {"numerator": str(x.numerator), "denominator": str(x.denominator),
            "numerator_bits": x.numerator.bit_length(),
            "denominator_bits": x.denominator.bit_length()}


def main():
    m, n = 298351, 298350
    own = (73, 67, 61)
    assert prod(own) == m
    assert all(divisors(p) == (1, p) for p in (*own, m - 2))
    assert max(own) ** 2 < n + 1
    children = proper(m)
    assert children == (61, 67, 73, 4087, 4453, 4891)
    terms = [c(d) for d in children]
    denominator_product = prod(terms)
    own_rows = {str(p): [valuation(x, p) for x in terms] for p in own}
    assert own_rows["73"] == [0, 0, 1, -4, 1, 1]
    totals = {str(p): valuation(denominator_product, p) for p in own}
    assert totals == {"73": -1, "67": 1, "61": 0}
    assert denominator_product.numerator.bit_length() == 306
    assert denominator_product.denominator.bit_length() == 853
    assert 4087 == 56 * 73 - 1
    aliases = list(range(4087 // 74 + 1, (4087 - 1) // 72 + 1))
    assert aliases == [56]
    assert centered(56, -1) == -4
    kernel_chain = {str(a): centered(a, 1) for a in (7, 14, 28, 56)}
    assert kernel_chain == {"7": -1, "14": -2, "28": -3, "56": -4}
    root_value = c(n)
    assert root_value == Fraction(n) / denominator_product
    assert valuation(root_value, 67) == -1 and n % 67 != 0
    out = {
        "scope": "One exact auxiliary counterexample; A277439 remains unsolved.",
        "root": n, "composite_neighbor": m, "prime_neighbor": m - 2,
        "neighbor_factorization": list(own), "h2": True,
        "primality_method": "Exhaustive integer trial division through each square root.",
        "children": list(children), "own_prime_rows": own_rows,
        "own_prime_totals": totals, "D_m": rational(denominator_product),
        "c_root": rational(root_value), "kernel_aliases_at_4087_prime_73": aliases,
        "centered_kernel_chain": kernel_chain,
        "external_audit": "../principal_gap_review/audit_principal_gaps.py",
        "canonical_fraction_states": c.cache_info().currsize,
        "original_counterexample": False, "exact_checks_passed": True,
    }
    destination = Path(__file__).with_name("squarefree_failure_checks.json")
    destination.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"root": n, "own_prime_totals": totals,
                      "exact_checks_passed": True}, indent=2))


if __name__ == "__main__":
    main()
