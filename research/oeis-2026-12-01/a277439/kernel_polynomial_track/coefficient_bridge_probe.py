"""Exact checks of the maximal-support coefficient bridge.

No original-index scan is performed. Kernel polynomials through a=300
check the all-index written formulas; only the 36 specified small-prime
exceptions to the four new families are evaluated by the original
valuation recurrence.
"""
from functools import lru_cache
from math import comb
from pathlib import Path
import json

from sympy import divisors, factorint


@lru_cache(None)
def ds(n):
    return tuple(map(int, divisors(n)))


@lru_cache(None)
def prime_list(n):
    return tuple(sorted((int(p) for p, e in factorint(n).items() for _ in range(int(e))), reverse=True))


def lam(n):
    return (-1) ** len(prime_list(n))


def endpoint(n):
    total, prefix = 0, 1
    for p in prime_list(n):
        total += prefix
        prefix *= p
    return total


def build_polynomials(limit):
    result = [{} for _ in range(limit + 1)]
    for a in range(1, limit + 1):
        poly = {0: 1}
        for q in ds(a)[1:]:
            for b, coefficient in result[a // q].items():
                for target in (q*b - 1, q*b + 1):
                    poly[target] = poly.get(target, 0) - coefficient
                    if not poly[target]:
                        del poly[target]
        result[a] = poly
    return result


@lru_cache(None)
def exact_c_valuation(n, p):
    if n == 1:
        return 0
    source, x = 0, n
    while x % p == 0:
        source += 1
        x //= p
    return source - sum(
        exact_c_valuation(d, p)
        for m in (n-1, n+1)
        for d in ds(m) if 1 < d < m
    )


def main():
    polys = build_polynomials(300)
    endpoint_checks = shell_checks = second_checks = x_checks = 0
    for a in range(1, 301):
        h, primes = endpoint(a), prime_list(a)
        poly = polys[a]
        assert max(map(abs, poly)) == h
        assert poly[h] == lam(a) and poly[-h] == lam(a)
        endpoint_checks += 1
        threshold = h - primes[0] if len(primes) >= 2 else 0
        for b, coefficient in poly.items():
            if abs(b) > threshold:
                assert lam(a) * coefficient >= 0
                shell_checks += 1
        if len(primes) >= 2 and primes[0] > 2:
            assert lam(a) * poly.get(h - 2, 0) > 0
            second_checks += 1
        if a <= 150:
            # z^d+z^-d-2 has the following explicit positive x coefficients.
            f = [0] * (h + 1)
            f[0] = lam(a) * sum(poly.values())
            for b in range(1, h + 1):
                c = poly.get(b, 0)
                for j in range(1, b + 1):
                    positive = comb(b+j, 2*j) + (comb(b+j-1, 2*j) if 2*j <= b+j-1 else 0)
                    f[j] += lam(a) * c * positive
            assert all(v >= 0 for v in f)
            assert f[-1] == 1
            # Check the alternating binomial conversion back to Laurent coefficients.
            for b in range(0, h + 1):
                recovered = sum((-1)**(j-b) * comb(2*j, j+b) * f[j] for j in range(b, h+1))
                assert recovered == lam(a) * poly.get(b, 0)
                x_checks += 1

    assert polys[20].get(14) == polys[20].get(16) == -1
    assert endpoint(19) == 1 and endpoint(20) == 16 and endpoint(21) == 8
    tail_counterexample = lam(8) * sum(c for b, c in polys[8].items() if b >= 2)
    parity_counterexample = lam(6) * sum(c for b, c in polys[6].items() if b > 0 and b % 2)
    assert tail_counterexample == -1
    assert parity_counterexample == -1
    assert polys[5][-endpoint(5)] + polys[6][-endpoint(6)] == 0

    # Ordering is offsets -16,-14,+14,+16. These are explicit certificates,
    # not primes chosen retrospectively from a large interval search.
    certificates = {
        2: [(5,-1),(3,-3),(11,-1),(19,-1)],
        3: [(5,-1),(5,-1),(3,-2),(11,-1)],
        5: [(17,-1),(29,-1),(23,-1),(23,-1)],
        7: [(41,-1),(5,-3),(31,-1),(31,-1)],
        11: [(41,-1),(41,-1),(47,-1),(79,-1)],
        13: [(3,-11),(19,-1),(7,-1),(11,-2)],
        17: [(17,-2),(17,-1),(17,-1),(17,-4)],
        19: [(19,-1),(19,-1),(19,-1),(19,-1)],
        23: [(23,-1),(23,-1),(23,-1),(23,-1)],
    }
    family_checks = []
    for p, rows in certificates.items():
        for b, (q, expected) in zip((-16,-14,14,16), rows):
            n = 20*p+b
            value = exact_c_valuation(n,q)
            assert value == expected < 0, (p,b,q,value,expected)
            assert n % q != 0
            family_checks.append({"p":p,"offset":b,"n":n,"denominator_prime":q,"valuation":value})

    result = {
        "status":"All exact checks passed. Written coefficient theorems and four prime-indexed families do not settle the full A277439 conjecture.",
        "maximal_support_and_unit_leading_coefficients":endpoint_checks,
        "outer_shell_sign_checks":shell_checks,
        "guaranteed_second_offset_checks":second_checks,
        "x_basis_and_inverse_binomial_checks":x_checks,
        "tail_counterexample":{"a":8,"threshold":2,"signed_tail":tail_counterexample},
        "parity_counterexample":{"a":6,"positive_odd_offsets":parity_counterexample},
        "small_family_exception_count":len(family_checks),
        "small_family_certificates":family_checks,
        "failures":[],
    }
    Path(__file__).with_name("coefficient_bridge_checks.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="small_family_certificates"},indent=2))


if __name__ == "__main__":
    main()
