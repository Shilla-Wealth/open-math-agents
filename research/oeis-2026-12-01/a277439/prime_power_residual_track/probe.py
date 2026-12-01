"""Targeted prime-power test of the odd-prime-basis residual.

The declared parameters exercise the previously saved own-prime and
large-external-prime cancellations, plus the top-power smooth-neighbor
example 47^3. This is a dependency-closure computation, not a prefix scan.
The scalar recurrence is integral throughout.
"""

from functools import cache
from pathlib import Path
from time import monotonic
import json


@cache
def factor(n):
    fs = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            fs[p] = fs.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        fs[n] = fs.get(n, 0) + 1
    return tuple(fs.items())


@cache
def proper(n):
    if n < 2:
        return ()
    ds = [1]
    for p, e in factor(n):
        ds = [d * p ** j for d in ds for j in range(e + 1)]
    return tuple(sorted(d for d in ds if 1 < d < n))


@cache
def product_residual(m):
    return sum(term_residual(d) for d in proper(m))


@cache
def prime_weight(p):
    assert factor(p) == ((p, 1),)
    return 1 if p == 2 else product_residual(p - 1) + product_residual(p + 1)


@cache
def term_residual(n):
    if n <= 1:
        return 0
    if n == 2:
        return 1
    fs = factor(n)
    if fs == ((n, 1),):
        return 0
    return (sum(e * prime_weight(p) for p, e in fs)
            - product_residual(n - 1) - product_residual(n + 1))


def main():
    parameters = ((3, 21), (5, 5), (7, 3), (17, 5), (47, 3))
    start = monotonic()
    rows = []
    for p, top in parameters:
        terms = [term_residual(p ** j) for j in range(1, top + 1)]
        prefixes = [sum(terms[:j]) for j in range(1, top + 1)]
        for j, result in enumerate(prefixes, 1):
            # Prime-power divisor identity, independently of general D evaluation.
            assert result == product_residual(p ** (j + 1))
        row = {"p": p, "exponents": list(range(1, top + 1)),
               "term_residuals": terms, "next_power_D_residuals": prefixes}
        rows.append(row)
        print(json.dumps(row), flush=True)
    assert term_residual(3 ** 9) == 10
    output = {"definition": "T(2)=1 and T(c(p))=0 at every odd prime p",
              "method": "well-founded scalar recurrence on required dependency closure",
              "declared_parameters": parameters, "cases": rows,
              "positive_term_failure": {"p": 3, "j": 9, "m": 3 ** 9, "T_c": 10},
              "memoized_term_count": term_residual.cache_info().currsize,
              "elapsed_seconds": monotonic() - start,
              "scope": "Selected prime-power families only; no original-conjecture scan and no universal sign claimed."}
    Path(__file__).with_name("probe_results.json").write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
