"""Targeted exact test of primitive-order protection in D(p^(j+1)).

The five declared parameter pairs were chosen to include small primitive
prime divisors (not a parameter-prefix scan). Candidate primes must have
their first occurrence of p^i == +1 or -1 modulo ell at exponent j.
Thus the familiar even-order/half-order ambiguity is explicitly removed.
All scalar values come from the original proper-divisor recurrence.
"""

from functools import cache
from math import isqrt
from pathlib import Path
import json


DECLARED_CASES = ((3, 5), (5, 3), (5, 5), (11, 3), (17, 3))
# Added after deriving the exact cyclotomic factorization Phi_6(19)=7^3:
# it tests the stronger scenario with only one primitive plus-prime.
DECLARED_SINGLE_PRIMITIVE_CASE = (19, 3)


def factors(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            exponent = 0
            while n % d == 0:
                n //= d
                exponent += 1
            out.append((d, exponent))
        d += 1
    if n > 1:
        out.append((n, 1))
    return out


@cache
def proper_divisors(n):
    out = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            out.add(d)
            out.add(n // d)
    return tuple(sorted(out))


def vp(n, ell):
    value = 0
    while n % ell == 0:
        n //= ell
        value += 1
    return value


@cache
def coordinate(n, ell):
    if n < ell:
        return 0
    if (n + 1) // 2 < ell:
        return vp(n, ell)
    return (vp(n, ell)
            - sum(coordinate(d, ell) for d in proper_divisors(n - 1))
            - sum(coordinate(d, ell) for d in proper_divisors(n + 1)))


def first_signed_order(p, ell):
    assert ell != p
    x = 1
    for j in range(1, ell):
        x = x * p % ell
        if x == 1 or x == ell - 1:
            return j, (1 if x == 1 else -1)
    raise AssertionError((p, ell))


def main():
    cases = []
    for p, j in DECLARED_CASES + (DECLARED_SINGLE_PRIMITIVE_CASE,):
        top = p ** j
        candidates = sorted({ell for eps in (-1, 1)
                             for ell, _ in factors(top - eps)
                             if ell != 2 and ell != p
                             and first_signed_order(p, ell)[0] == j})
        rows = []
        for ell in candidates:
            signed_order, sign = first_signed_order(p, ell)
            terms = [coordinate(p ** i, ell) for i in range(1, j + 1)]
            rows.append({
                "ell": ell,
                "first_signed_order": signed_order,
                "sign_at_first_order": sign,
                "ordinary_multiplicative_order": j if sign == 1 else 2 * j,
                "term_valuations": terms,
                "D_valuation": sum(terms),
                "earlier_nonzero_exponents": [i for i in range(1, j)
                                              if terms[i - 1]],
            })
        cases.append({"base_prime": p, "top_power_exponent": j,
                      "top_index": top,
                      "neighbors_factorizations": {
                          str(top - 1): factors(top - 1),
                          str(top + 1): factors(top + 1),
                      }, "candidate_checks": rows})
    out = {
        "declared_cases": DECLARED_CASES,
        "targeted_followup": {
            "case": DECLARED_SINGLE_PRIMITIVE_CASE,
            "reason": "Phi_6(19)=7^3 has exactly one primitive plus-prime",
        },
        "method": "exact original scalar recurrence with paired trial divisors",
        "cases": cases,
        "scope": "Targeted tests of an auxiliary order-protection lemma; no A277439 counterexample is claimed.",
    }
    Path(__file__).with_name("primitive_probe_results.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
