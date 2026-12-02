#!/usr/bin/env python3
"""Fixed exact checks of the new square-source persistence theorem.

This script checks the finite examples, not the universal proof. The proof
is in README.md. Every displayed valuation is compared with a complete
ordinary prime vector and a literal canonical Fraction.
"""

from functools import cache
from pathlib import Path
import json

from verify_fourth_power_failure import (
    as_fraction, canonical_fraction, canonical_vector, factored_divisors,
    factors, paired_divisors, prime,
)


@cache
def kernel(a, b):
    if a < 1 or abs(b) >= a:
        return 0
    result = int(b == 0)
    for q in (*factored_divisors(a), a):
        if q < 2:
            continue
        for eps in (-1, 1):
            if (b - eps) % q == 0:
                result -= kernel(a // q, (b - eps) // q)
    return result


def valuation_of_integer(n, ell):
    e = 0
    while n % ell == 0:
        n //= ell
        e += 1
    return e


def scalar_coordinate(ell):
    @cache
    def value(n):
        if n < ell:
            return 0
        return valuation_of_integer(n, ell) - sum(
            value(d) for m in (n - 1, n + 1) for d in paired_divisors(m))
    return value


def tau(n):
    result = 1
    for _, a in factors(n):
        result *= a + 1
    return result


def run_case(p, h, ell, theorem):
    assert prime(p) and prime(ell) and p*p + 1 == h * ell
    e = scalar_coordinate(ell)
    values = []
    for j in (1, 2, 3):
        n = p**j
        got = e(n)
        vector, fraction = canonical_vector(n), canonical_fraction(n)
        assert got == vector.get(ell, 0)
        assert as_fraction(vector) == fraction
        values.append(got)
    if theorem:
        assert p >= h * (h + 1)
        assert h % 4 == 2
        assert values == [0, -tau(h // 2), 0]
    other = p**4 - 2
    return {"p": p, "h": h, "ell": ell, "theorem_hypotheses": theorem,
            "term_valuations": values, "D_p4_valuation": sum(values),
            "p4_minus_two_factorization": factors(other),
            "p4_minus_two_is_prime": prime(other),
            "scalar_states": e.cache_info().currsize}


def main():
    # These are fixed structural cases, not a search or an input interval.
    rows = [run_case(p, h, ell, True) for p, h, ell in (
        (11, 2, 61), (113, 10, 1277), (367, 10, 13469), (941, 26, 34057))]
    assert rows[0]["p4_minus_two_is_prime"] and rows[2]["p4_minus_two_is_prime"]
    boundary = run_case(23, 10, 53, False)
    assert boundary["term_valuations"] == [0, -2, 2]
    assert kernel(230, -23) == 0
    aliases = []
    n, ell = 23**3, 53
    power = ell
    while power <= n:
        lo = n // (power + 1) + 1
        hi = (n - 1) // (power - 1)
        for a in range(lo, hi + 1):
            b = n - a * power
            aliases.append({"source_power": power, "a": a, "b": b,
                            "kernel": kernel(a, b)})
        power *= ell
    assert sum(row["kernel"] for row in aliases) == 2
    assert [(r["a"], r["b"], r["kernel"]) for r in aliases if r["kernel"]] == [
        (228, 83, 1), (231, -76, 1)]
    result = {"scope": "Four fixed theorem cases and one failed-threshold case; exact Fraction/vector/scalar agreement.",
              "theorem_cases": rows, "boundary_failure": boundary,
              "boundary_aliases": aliases,
              "universal_proof": "README.md, square-source persistence theorem"}
    destination = Path(__file__).with_name("persistence_family_results.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
