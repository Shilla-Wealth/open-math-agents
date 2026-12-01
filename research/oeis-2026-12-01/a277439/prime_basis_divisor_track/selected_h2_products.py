"""Exact residuals at six already saved H2 roots; no prefix extension.

Compute canonical valuations by memoized divisor recursion. Construct the
odd-prime-basis homomorphism by descending prime weights, using only the
weights actually needed. The independent Fraction audit of the two decisive
roots is in ../six_step_track/review_prime_basis.py.
"""

from collections import defaultdict
from functools import cache
from pathlib import Path
import json


@cache
def factor(n):
    factors = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


@cache
def proper(n):
    if n < 2:
        return ()
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return tuple(sorted(d for d in ds if 1 < d < n))


@cache
def e(n):
    if n < 2:
        return {}
    result = defaultdict(int, factor(n))
    for m in (n - 1, n + 1):
        for p, v in product_vector(m).items():
            result[p] -= v
    return {p: v for p, v in result.items() if v}


@cache
def product_vector(n):
    result = defaultdict(int)
    for d in proper(n):
        for p, v in e(d).items():
            result[p] += v
    return {p: v for p, v in result.items() if v}


@cache
def weight(p):
    assert factor(p) == {p: 1}
    if p == 2:
        return 1
    cp = e(p)
    assert cp[p] == 1 and all(q <= p for q in cp)
    return -sum(v * weight(q) for q, v in cp.items() if q != p)


def residual(v):
    return sum(a * weight(p) for p, a in v.items())


def main():
    roots = (26, 594, 18230, 24678, 58906, 59562)
    expected = (-2, -43, 8, -201, -2901, -468)
    rows = []
    for n, wanted in zip(roots, expected):
        fs = [factor(n - 1), factor(n + 1)]
        h2 = all(factor(m) == {m: 1} or max(factor(m)) ** 2 < n + 1
                 for m in (n - 1, n + 1))
        assert h2 and any(factor(m) != {m: 1} for m in (n - 1, n + 1))
        lo, hi = product_vector(n - 1), product_vector(n + 1)
        result = residual(lo) + residual(hi)
        assert result == wanted
        rows.append({"n": n, "factors": fs, "H2": h2,
                     "T_D_lower": residual(lo), "T_D_upper": residual(hi),
                     "T_S": result,
                     "D_lower_prime_exponents": dict(sorted(lo.items())),
                     "D_upper_prime_exponents": dict(sorted(hi.items()))})
    output = {"scope": "Exactly six previously saved H2 roots; no expanded prefix test.",
              "definition": "T(2)=1, T(c(p))=0 for odd primes p",
              "cases": rows,
              "status": "Opposite signs at 26 and 18230 refute the fixed-sign lemma, not A277439."}
    path = Path(__file__).with_name("six_selected_h2_products.json")
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({row["n"]: row["T_S"] for row in rows}, indent=2))


if __name__ == "__main__":
    main()
