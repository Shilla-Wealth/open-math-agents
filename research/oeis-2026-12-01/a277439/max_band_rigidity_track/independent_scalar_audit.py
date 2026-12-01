#!/usr/bin/env python3
"""Targeted independent checks of the prime-companion family deduction.

The canonical side is an integer scalar sieve from the original recurrence.
The coefficient side uses complete Laurent polynomials, not a gcd-kernel
call or any implementation imported from the family author's checker.
This is not a consecutive A277439 verification.
"""

from collections import defaultdict
from math import gcd, isqrt
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent


CASES = [
    # Exact equality in either side of the strict-band threshold.
    (2, 3, -1, 1, 7, "strict_isolation"),
    (2, 3, 1, 1, 11, "strict_isolation"),
    (4, 3, 3, 1, 23, "strict_isolation"),
    (4, 3, -3, 1, 19, "strict_isolation"),
    # Unit offsets and dyadic endpoints at distinct dyadic depths.
    (8, 3, 1, -1, 29, "strict_isolation"),
    (8, 3, 7, 1, 47, "strict_isolation"),
    (16, 5, 1, 1, 89, "strict_isolation"),
    (16, 5, 15, -1, 157, "strict_isolation"),
    # The weaker support threshold allows additional eligible bands.
    (4, 3, 3, 1, 17, "support_isolation"),
    (32, 7, 31, 1, 331, "support_isolation"),
    # Sign-only refinement and a counterexample to dropping its sign.
    (32, 7, 27, 1, 227, "sign_only"),
    (32, 7, 25, -1, 227, "overweakening_counterexample"),
    # a=2^s*q^t extension, including a zero endpoint coefficient.
    (6, 3, 1, 1, 23, "strict_isolation"),
    (6, 3, 5, 1, 37, "strict_isolation"),
    (12, 3, 1, -1, 41, "strict_isolation"),
]

ENDPOINT_CASES = [
    (4, 5, -1, False),
    (16, 17, -1, False),
    (28, 29, -1, False),
    (28, 29, -1, True),
    (144, 149, -1, False),
    (144, 149, -1, True),
    # Odd 2-adic exponent: the proposed sign alignment would be false.
    (224, 227, 1, False),
]


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def prime_factors(n):
    out = []
    for p in range(2, isqrt(n) + 1):
        while n % p == 0:
            out.append(p)
            n //= p
    if n > 1:
        out.append(n)
    return out


def endpoint(n):
    factors = sorted(prime_factors(n), reverse=True)
    value, prefix = 0, 1
    for p in factors:
        value += prefix
        prefix *= p
    return value


def canonical_scalar(limit, prime_):
    values = [0] * (limit + 1)
    divisor_products = [0] * (limit + 2)
    for n in range(2, limit + 1):
        source, rest = 0, n
        while rest % prime_ == 0:
            source += 1
            rest //= prime_
        value = source - divisor_products[n - 1] - divisor_products[n + 1]
        values[n] = value
        for multiple in range(2 * n, limit + 2, n):
            divisor_products[multiple] += value
    return values


def all_polynomials(limit):
    polynomials = [{} for _ in range(limit + 1)]
    for a in range(1, limit + 1):
        value = defaultdict(int, {0: 1})
        for quotient in range(2, a + 1):
            if a % quotient:
                continue
            for offset, coefficient in polynomials[a // quotient].items():
                value[quotient * offset - 1] -= coefficient
                value[quotient * offset + 1] -= coefficient
        polynomials[a] = {b: c for b, c in value.items() if c}
    return polynomials


def main():
    max_for_prime = defaultdict(int)
    for a, q, b, epsilon, p, kind in CASES:
        max_for_prime[p] = max(max_for_prime[p], q * (a * p + b) + epsilon)
    for A, p, sign, second in ENDPOINT_CASES:
        B = sign * (endpoint(A) - 2 * int(second))
        max_for_prime[p] = max(max_for_prime[p], A * p + B)
    scalar = {p: canonical_scalar(limit, p) for p, limit in max_for_prime.items()}
    polynomials = all_polynomials(max(a * q + 1 for a, q, *_ in CASES))
    output = []
    for a, q, b, epsilon, p, kind in CASES:
        assert prime(q) and q % 2 and prime(p)
        assert a >= 2 and a % 2 == 0 and b % 2 and abs(b) < a and gcd(a, b) == 1
        assert epsilon in (-1, 1)
        rest, s, t = a, 0, 0
        while rest % 2 == 0:
            s += 1
            rest //= 2
        while rest % q == 0:
            t += 1
            rest //= q
        assert s >= 1 and rest == 1
        A, B = q * a, q * b + epsilon
        n = A * p + B
        assert 0 < abs(B) < A < p and n < p * p and n % p != 0
        assert gcd(A, B - epsilon) == q and gcd(A, B + epsilon) == 1
        small_coefficient = polynomials[a].get(b, 0)
        central = polynomials[A].get(B, 0)
        assert central == -small_coefficient
        lower, upper = n // (p + 1) + 1, (n - 1) // (p - 1)
        aliases = [{"a": k, "offset": n - k * p,
                    "coefficient": polynomials[k].get(n - k * p, 0)}
                   for k in range(lower, upper + 1)]
        value = scalar[p][n]
        assert sum(row["coefficient"] for row in aliases) == value
        assert all(abs(row["a"] - A) <= 1 for row in aliases)
        assert all(row["coefficient"] <= 0 for row in aliases if row["a"] != A)
        strict_threshold = A + abs(B + 1)
        support_threshold = A // 2 + max(-B, B + 1)
        if kind == "strict_isolation":
            assert p >= strict_threshold and lower == upper == A
            assert value == central
        elif kind == "support_isolation":
            assert A < p < strict_threshold and p >= support_threshold
            assert value == central
        elif kind == "sign_only":
            assert small_coefficient > 0 and value <= -small_coefficient < 0
            assert value != central
        elif kind == "overweakening_counterexample":
            assert small_coefficient == -1 and central == 1 and value == 0
            assert n == 51022 and aliases == [{"a": 224, "offset": 174, "coefficient": 1},
                                              {"a": 225, "offset": -53, "coefficient": -1}]
        if t == 0 and abs(b) == 1 and kind in ("strict_isolation", "support_isolation"):
            assert value == (s + 1) // 2
        if t == 0 and abs(b) == a - 1 and kind in ("strict_isolation", "support_isolation"):
            assert value == (-1) ** (s + 1)
        output.append({"a": a, "q": q, "b": b, "epsilon": epsilon, "p": p,
                       "dyadic_exponent": s, "q_exponent_in_a": t, "A": A, "B": B,
                       "n": n, "kind": kind, "strict_threshold": strict_threshold,
                       "support_threshold": support_threshold, "C_a_b": small_coefficient,
                       "canonical_valuation": value, "aliases": aliases})
    endpoint_output = []
    for A, p, sign, second in ENDPOINT_CASES:
        factors = prime_factors(A)
        s = factors.count(2)
        u = A // (2 ** s)
        r = len(factors) - s
        H = endpoint(A)
        B = sign * (H - 2 * int(second))
        n = A * p + B
        orientation = (-1) ** len(factors)
        assert prime(p) and p > A and 0 < abs(B) < A and n < p * p and n % p
        assert H % 2 == (r + 1) % 2
        central = polynomials[A].get(B, 0)
        assert orientation * central >= 1
        aliases = [{"a": k, "offset": n - k * p,
                    "coefficient": polynomials[k].get(n - k * p, 0)}
                   for k in range(n // (p + 1) + 1, (n - 1) // (p - 1) + 1)]
        value = scalar[p][n]
        assert sum(row["coefficient"] for row in aliases) == value
        if s % 2 == 0:
            assert s >= 2 and (not second or u > 1)
            assert orientation == (-1) ** (H + 1)
            assert all(orientation * row["coefficient"] >= 0 for row in aliases)
            assert orientation * value >= 1
        else:
            assert A == 224 and H == 218 and n == 51066 and value == -2 and orientation == 1
        endpoint_output.append({"A": A, "p": p, "v2_A": s, "odd_part": u,
                                "Omega_odd_part": r, "H": H, "B": B, "n": n,
                                "protected_second_offset": second, "lambda_A": orientation,
                                "canonical_valuation": value, "aliases": aliases,
                                "positive_even_v2_hypothesis": s >= 2 and s % 2 == 0})
    result = {"cases": output, "case_count": len(output),
              "endpoint_cases": endpoint_output, "endpoint_case_count": len(endpoint_output),
              "canonical_method": "Forward integer scalar recurrence; no imported kernel or author-checker code.",
              "coefficient_method": "Complete finite Laurent polynomial recurrence.",
              "exactly_verified": True, "range_extension": False,
              "warning": "Finite checks support the accompanying all-parameter proof; this is not a proof of unrestricted A277439."}
    (HERE / "independent_scalar_audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
