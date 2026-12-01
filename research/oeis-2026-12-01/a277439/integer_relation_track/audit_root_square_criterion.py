"""Two fixed root-threshold checks and one factorization-only limitation.

Positive checks: (n,ell)=(18230,1013),(934,31). The larger index 311468
is used only to certify the absence of a witness satisfying the new
criterion. Its canonical c-value and denominator product are not computed.
No scan, optimizer, saved evaluator or saved valuation data is used.
"""

from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


@cache
def proper(m):
    divisors = set()
    for k in range(2, isqrt(m) + 1):
        if m % k == 0:
            divisors.update((k, m // k))
    return tuple(sorted(divisors))


def prime(p):
    return p >= 2 and not any(p % k == 0 for k in range(2, isqrt(p) + 1))


def factors(m):
    result = {}
    p = 2
    while p * p <= m:
        while m % p == 0:
            result[p] = result.get(p, 0) + 1
            m //= p
        p += 1
    if m > 1:
        result[m] = 1
    return result


@cache
def c(n):
    if n < 2:
        return Fraction(1)
    value = Fraction(n)
    for m in (n - 1, n + 1):
        for d in proper(m):
            value /= c(d)
    return value


@cache
def closure(n):
    result = {n}
    for m in (n - 1, n + 1):
        for d in proper(m):
            result.update(closure(d))
    return frozenset(result)


def vp(x, p):
    numerator, denominator = x.numerator, x.denominator
    result = 0
    while numerator % p == 0:
        numerator //= p
        result += 1
    while denominator % p == 0:
        denominator //= p
        result -= 1
    return result


def check(n, ell, expected):
    assert n > 2 and n % 2 == 0 and prime(ell) and ell * ell >= n + 1
    left, right = proper(n - 1), proper(n + 1)
    assert set(left).isdisjoint(right)
    children = sorted(left + right)
    maximum = max(children)
    branch = n - 1 if (n - 1) % maximum == 0 else n + 1
    other = 2 * n - branch
    q = branch // maximum
    s = 1 if (maximum - 1) % ell == 0 else -1
    assert (maximum - s) % ell == 0
    epsilon = (other - branch) // 2
    assert epsilon in (-1, 1) and q + 2 < ell and n + 1 < ell * ell
    assert prime(q) and q == min(factors(branch))
    assert all(other // d >= q + 2 for d in proper(other))
    assert all(m % ell for m in (n - 1, n, n + 1))
    survivors = [maximum]
    if epsilon == s and other % (q + 2) == 0:
        survivors.append(other // (q + 2))
    records = []
    for d in children:
        exponent = vp(c(d), ell)
        multiple_sources = sorted(t for t in closure(d) if t % ell == 0)
        if d in survivors:
            assert exponent < 0
        else:
            assert exponent == 0 and multiple_sources == []
        records.append({"child": d, "valuation": exponent,
                        "closure_size": len(closure(d)),
                        "ell_divisible_sources": multiple_sources})
    denominator = prod((c(d) for d in children), start=Fraction(1))
    assert denominator * c(n) == n
    assert vp(denominator, ell) == expected < 0
    assert expected == sum(vp(c(d), ell) for d in survivors)
    assert vp(c(n), ell) == -expected
    h2 = all(prime(m) or all(p * p < n + 1 for p in factors(m))
             for m in (n - 1, n + 1))
    return {
        "n": n, "ell": ell, "H2": h2, "maximum": maximum,
        "selected_branch": branch, "other_branch": other,
        "q": q, "s": s, "epsilon": epsilon,
        "contributing_children": survivors, "child_audits": records,
        "valuation_S": expected, "valuation_c": -expected,
        "S_n": [str(denominator.numerator), str(denominator.denominator)],
        "c_n": [str(c(n).numerator), str(c(n).denominator)],
    }


def limitation():
    n, maximum = 311468, 47 ** 3
    factorizations = {
        n - 1: {13: 2, 19: 1, 97: 1},
        n + 1: {3: 1, 47: 3},
        maximum - 1: {2: 1, 23: 1, 37: 1, 61: 1},
        maximum + 1: {2: 4, 3: 2, 7: 1, 103: 1},
    }
    for value, factorization in factorizations.items():
        assert all(prime(p) for p in factorization)
        assert prod(p ** a for p, a in factorization.items()) == value
    assert maximum == 103823 and n + 1 == 3 * maximum
    assert (n - 1) // 13 == 23959 < maximum
    assert all(p * p < n + 1 for m in (n - 1, n + 1) for p in factorizations[m])
    candidates = sorted(set(factorizations[maximum - 1]) | set(factorizations[maximum + 1]))
    assert max(candidates) == 103 and all(p * p < n + 1 for p in candidates)
    return {
        "n": n, "maximum": maximum, "H2": True,
        "factorizations": factorizations,
        "largest_prime_at_maximum_neighbors": 103,
        "largest_available_prime_square": 10609,
        "root_square_threshold": n + 1,
        "no_prime_at_M_neighbors_meets_threshold": True,
        "canonical_value_and_full_denominator_not_evaluated": True,
    }


def main():
    checks = [check(18230, 1013, -2), check(934, 31, -4)]
    assert checks[0]["H2"] and not checks[1]["H2"]
    assert checks[0]["contributing_children"] == [6077]
    assert checks[1]["contributing_children"] == [311, 187]
    failed_availability = limitation()
    result = {
        "status": "The two prescribed general-criterion checks and the exact H2 availability limitation passed; A277439 remains open.",
        "specified_positive_checks": checks,
        "factorization_only_H2_limitation": failed_availability,
        "scope": "Two literal canonical evaluations and one factorization-only limitation; no scan.",
    }
    Path(__file__).with_name("root_square_criterion_audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "positive_checks": [{key: row[key] for key in
                             ("n", "ell", "H2", "maximum", "contributing_children", "valuation_S")}
                            for row in checks],
        "factorization_only_limitation": failed_availability,
    }, indent=2))


if __name__ == "__main__":
    main()
