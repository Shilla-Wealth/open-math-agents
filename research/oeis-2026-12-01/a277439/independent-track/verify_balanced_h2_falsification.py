#!/usr/bin/env python3
"""Independently verify the saved determinant failure by exact recursion.

This uses trial divisors, memoized rational arithmetic, and a separate
memoized valuation/sector recursion, rather than multiple-propagation sieves.
It does not extend the searched range.
"""

from fractions import Fraction
from functools import cache
from math import isqrt
from pathlib import Path
import json


@cache
def proper_divisors(m):
    result = set()
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            result.add(d)
            result.add(m // d)
    return tuple(sorted(result))


def valuation(n, p):
    count = 0
    while n and n % p == 0:
        count += 1
        n //= p
    return count


def factor(n):
    result = {}
    p = 2
    while p * p <= n:
        count = 0
        while n % p == 0:
            n //= p
            count += 1
        if count:
            result[p] = count
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = 1
    return result


@cache
def state(n):
    if n <= 1:
        return (0, 0, 0, 0)
    e2, e3 = valuation(n, 2), valuation(n, 3)
    o2, o3 = int(n % 2 == 0), valuation(n, 3) * (n % 2)
    for m in (n - 1, n + 1):
        for d in proper_divisors(m):
            f2, f3, b2, b3 = state(d)
            e2 -= f2
            e3 -= f3
            if (m // d) % 2:
                o2 += b2
                o3 += b3
    return e2, e3, o2, o3


@cache
def rational_c(n):
    if n <= 1:
        return Fraction(1)
    result = Fraction(n)
    for m in (n - 1, n + 1):
        for d in proper_divisors(m):
            result /= rational_c(d)
    return result


def main():
    source = Path(__file__).with_name("balanced_h2_falsification_results.json")
    saved = json.loads(source.read_text())
    witness = saved["first_nonpositive"]
    if witness is None:
        raise ValueError("The saved run has no witness to verify")
    n = witness["n"]
    assert n % 6 == 0
    e2, e3, o2, o3 = state(n)
    s = [valuation(n, 2) - e2, valuation(n, 3) - e3]
    u = [1 - o2, o3]
    v = [s[0] - u[0], s[1] - u[1]]
    det = u[0] * v[1] - u[1] * v[0]
    neighbors = []
    for m in (n - 1, n + 1):
        factors = factor(m)
        is_prime = factors == {m: 1}
        gpf = max(factors)
        satisfies_h2 = is_prime or gpf * gpf < n + 1
        assert satisfies_h2
        ds = proper_divisors(m)
        neighbors.append({
            "m": m,
            "factorization": factors,
            "prime": is_prime,
            "largest_prime_factor": gpf,
            "largest_prime_factor_squared": gpf * gpf,
            "H2_condition": satisfies_h2,
            "proper_divisors": ds,
            "D_valuations": [sum(state(d)[i] for d in ds) for i in (0, 1)],
        })
    assert not all(row["prime"] for row in neighbors)
    assert u != [0, 0] and det <= 0
    assert [e2, e3] == witness["e"]
    assert [o2, o3] == witness["O"]
    assert s == witness["S"] and u == witness["U"] and v == witness["V"]
    assert det == witness["determinant"]
    c = rational_c(n)
    fraction_e = [valuation(c.numerator, p) - valuation(c.denominator, p)
                  for p in (2, 3)]
    assert fraction_e == [e2, e3]
    output = {
        "verified": True,
        "method": "Independent trial-divisor recursion, plus literal Fraction recurrence",
        "n": n,
        "n_factorization": factor(n),
        "neighbors": neighbors,
        "e": [e2, e3],
        "O": [o2, o3],
        "S": s,
        "U": u,
        "V": v,
        "determinant": det,
        "fraction_valuations": fraction_e,
        "fraction_numerator_bits": c.numerator.bit_length(),
        "fraction_denominator_bits": c.denominator.bit_length(),
        "recursion_nodes": state.cache_info().currsize,
        "fraction_recursion_nodes": rational_c.cache_info().currsize,
        "weaker_min_S_negative": min(s) < 0,
        "original_fixed_point": c == n,
    }
    path = Path(__file__).with_name("balanced_h2_falsification_verification.json")
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
