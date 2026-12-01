#!/usr/bin/env python3
"""Independent exact audit of two fixed prime-basis residual values.

Canonical values are recursive Fraction products; prime weights are
reconstructed from those fractions. No originating routines or saved
factorization/valuation records are loaded.
"""

from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


def prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


@cache
def proper(n: int) -> tuple[int, ...]:
    if n < 4:
        return ()
    out = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            out.add(d)
            out.add(n // d)
    return tuple(sorted(out))


@cache
def D(n: int) -> Fraction:
    return prod((c(d) for d in proper(n)), start=Fraction(1))


@cache
def c(n: int) -> Fraction:
    return Fraction(n) / (D(n - 1) * D(n + 1)) if n >= 2 else Fraction(1)


def record(q: Fraction) -> dict:
    return {"numerator": q.numerator, "denominator": q.denominator}


def coordinates(q: Fraction, primes: list[int]) -> dict[int, int]:
    num, den = q.numerator, q.denominator
    result = {}
    for p in primes:
        e = 0
        while num % p == 0:
            num //= p
            e += 1
        while den % p == 0:
            den //= p
            e -= 1
        if e:
            result[p] = e
    assert num == den == 1, (num, den)
    return result


def main() -> None:
    roots = (26, 18230)
    products = {n: D(n - 1) * D(n + 1) for n in roots}
    # This is an exact support bound from the fixed actual child sets.
    child_bound = max(d for n in roots for m in (n - 1, n + 1) for d in proper(m))
    assert child_bound == 6077
    primes = [p for p in range(2, child_bound + 1) if prime(p)]
    vectors = {n: coordinates(q, primes) for n, q in products.items()}
    needed_prime = max(p for v in vectors.values() for p in v)
    assert needed_prime == 1013
    weights = {2: 1}
    checks = []
    for p in primes:
        if p > needed_prime:
            break
        cp = coordinates(c(p), [q for q in primes if q <= p])
        assert cp[p] == 1 and max(cp) == p
        if p != 2:
            weights[p] = -sum(e * weights[q] for q, e in cp.items() if q != p)
            assert sum(e * weights[q] for q, e in cp.items()) == 0
            checks.append(p)
    result_rows = []
    for n in roots:
        terms = {p: e * weights[p] for p, e in vectors[n].items()}
        total = sum(terms.values())
        expected = -2 if n == 26 else 8
        assert total == expected
        for m in (n - 1, n + 1):
            fs = coordinates(Fraction(m), [p for p in range(2, m + 1) if prime(p)])
            assert prime(m) or all(p * p < n + 1 for p in fs)
        result_rows.append({
            "n": n, "H2": True, "S": record(products[n]),
            "prime_coordinates": vectors[n],
            "weighted_coordinate_contributions": terms,
            "T_S": total,
            "children": {str(m): list(proper(m)) for m in (n - 1, n + 1)},
        })
    output = {
        "method": "independent recursive Fraction recurrence and triangular rational-prime basis",
        "scope": "two fixed previously saved H2 roots; no prefix extension",
        "definition": "T(2)=1 and T(c(p))=0 for every odd prime p",
        "largest_required_weight_prime": needed_prime,
        "all_odd_prime_basis_constraints_checked": checks,
        "prime_weights": weights,
        "cases": result_rows,
        "all_checks_passed": True,
    }
    path = Path(__file__).with_name("prime_basis_independent_checks.json")
    path.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"output": str(path), "root_residuals": {r["n"]: r["T_S"] for r in result_rows},
                      "all_checks_passed": True}, indent=2))


if __name__ == "__main__":
    main()
