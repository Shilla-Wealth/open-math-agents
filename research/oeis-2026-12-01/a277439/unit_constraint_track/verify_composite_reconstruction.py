#!/usr/bin/env python3
"""Fixed-case audit of the composite-support reconstruction reduction.

Uses only the standard library and the original proper-divisor recurrence.
This is neither an original-conjecture scan nor a counterexample search.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import gcd, lcm
from pathlib import Path
import json


@cache
def factors(n):
    assert n >= 1
    ans = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            e = 0
            while n % q == 0:
                n //= q
                e += 1
            ans.append((q, e))
        q = 3 if q == 2 else q + 2
    if n > 1:
        ans.append((n, 1))
    return tuple(ans)


def prime(n):
    return n >= 2 and factors(n) == ((n, 1),)


@cache
def proper(n):
    ds = [1]
    for p, e in factors(n):
        old = ds[:]
        for j in range(1, e + 1):
            ds.extend(d * p ** j for d in old)
    return tuple(sorted(d for d in ds if 1 < d < n))


def add(v, w, sign=1):
    for p, e in w.items():
        v[p] = v.get(p, 0) + sign * e
        if v[p] == 0:
            del v[p]


@cache
def c_vector(n):
    if n <= 1:
        return {}
    ans = dict(factors(n))
    for m in (n - 1, n + 1):
        for d in proper(m):
            assert d < n
            add(ans, c_vector(d), -1)
    return ans


@cache
def c_fraction(n):
    if n <= 1:
        return Fraction(1)
    ans = Fraction(n)
    for m in (n - 1, n + 1):
        for d in proper(m):
            ans /= c_fraction(d)
    return ans


def fraction_vector(v):
    ans = Fraction(1)
    for p, e in v.items():
        ans *= Fraction(p) ** e
    return ans


def normal_form(v):
    """Coordinates in the integral basis 2, c(p) for odd primes p."""
    remainder = v.copy()
    beta = {}
    while any(p > 2 for p in remainder):
        p = max(p for p in remainder if p > 2)
        e = remainder[p]
        col = c_vector(p)
        assert prime(p) and col[p] == 1
        assert all(q <= p for q in col)
        beta[p] = e
        add(remainder, col, -e)
    return remainder.get(2, 0), beta


def components(vertices):
    left = set(vertices)
    ans = []
    while left:
        part = {min(left)}
        left.difference_update(part)
        while True:
            new = {d for d in left if any(gcd(d, e) > 1 for e in part)}
            if not new:
                break
            part.update(new)
            left.difference_update(new)
        ans.append(sorted(part))
    return ans


def reconstruct(part):
    L = lcm(*part)
    ps = [p for p, _ in factors(L)]
    m = ps[0] * L if len(ps) == 1 else L
    expected = [d for d in proper(m) if not prime(d)]
    return {"composites": part, "lcm": L, "root": m,
            "complete": expected == part, "primes": ps}


def row(n):
    branches = (n - 1, n + 1)
    support = sorted(set(proper(branches[0])) | set(proper(branches[1])))
    assert set(proper(branches[0])).isdisjoint(proper(branches[1]))
    comps = [d for d in support if not prime(d)]
    selected_primes = [d for d in support if prime(d)]
    reconstructed = [reconstruct(part) for part in components(comps)]
    assert all(part["complete"] for part in reconstructed)
    bearing = sorted(m for m in branches if any(not prime(d) for d in proper(m)))
    assert sorted(part["root"] for part in reconstructed) == bearing
    own = sorted({p for part in reconstructed for p in part["primes"]})
    free = sorted(set(selected_primes) - set(own))
    assert len(reconstructed) <= 2
    assert (len(reconstructed) < 2 or not free)
    assert len(reconstructed) != 1 or len(free) <= 2
    result = {"n": n, "neighbors": {str(m): list(factors(m)) for m in branches},
              "support": support, "composite_components": reconstructed,
              "selected_primes": selected_primes,
              "forced_by_divisibility": own, "free_branch_primes": free}
    return result


def numerical_row(m):
    comps = [d for d in proper(m) if not prime(d)]
    v = {}
    F = Fraction(1)
    for d in comps:
        add(v, c_vector(d))
        F *= c_fraction(d)
    assert fraction_vector(v) == F
    t, beta = normal_form(v)
    normalized = Fraction(2) ** t
    for p, e in beta.items():
        normalized *= c_fraction(p) ** e
    assert normalized == F
    forced = {p: -e for p, e in beta.items()}
    required = [p for p, _ in factors(m)]
    closure_mismatches = {p: forced.get(p, 0) for p in required
                          if forced.get(p, 0) != 1}
    nonbinary = {p: e for p, e in forced.items() if e not in (0, 1)}
    D = F
    for p in required:
        D *= c_fraction(p)
    assert D == fraction_vector({p: e for p, e in sum_vectors(proper(m)).items()})
    return {"m": m, "factorization": list(factors(m)), "composites": comps,
            "height": t, "beta": dict(sorted(beta.items())),
            "forced_prime_coefficients": dict(sorted(forced.items())),
            "required_prime_coefficients": {p: 1 for p in required},
            "closure_mismatches": closure_mismatches, "nonbinary": nonbinary,
            "D_fraction": [str(D.numerator), str(D.denominator)]}


def sum_vectors(indices):
    ans = {}
    for d in indices:
        add(ans, c_vector(d))
    return ans


def main():
    # Deliberately fixed structural cases: empty, prime-power, non-power,
    # one/two semiprime repairs, and two genuine composite-bearing branches.
    rows = [row(n) for n in (10, 26, 98, 296, 298, 1454, 1456, 311468)]
    # The two large own-prime cancellations are factorization-only here.
    large_m = 1622617 * 6977 ** 2
    pair = [6977 ** 2, 1622617 * 6977]
    rec = reconstruct(pair)
    assert rec["root"] == large_m and rec["complete"]
    large = {"m": large_m, "reconstruction": rec,
             "canonical_values_computed": False}
    numerical = [numerical_row(m) for m in (27, 99, 297, 711, 1455, 2401)]
    assert next(r for r in numerical if r["m"] == 711)["height"] == 5
    assert next(r for r in numerical if r["m"] == 1455)["height"] == 0
    result = {"scope": "Eight fixed actual supports, one factorization-only large branch, six exact normal forms; no interval or pool expanded.",
              "structural_cases": rows, "large_branch": large,
              "normal_forms": numerical,
              "canonical_vector_states": c_vector.cache_info().currsize,
              "literal_fraction_states": c_fraction.cache_info().currsize}
    path = Path(__file__).with_name("composite_reconstruction_checks.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"saved": str(path), "structural_cases": len(rows),
                      "normal_forms": [{"m": r["m"], "height": r["height"],
                                       "closure_mismatches": r["closure_mismatches"]}
                                      for r in numerical]}, indent=2))


if __name__ == "__main__":
    main()
