"""Eight declared structured-prime tests of B_p(D(p**4)) != 0.

Six target primes have 2/3-smooth p-1, and127 has dyadic p+1. The extra
predeclared1093 was initially misclassified: its p-1 also has7 and13.
The set is fixed before evaluation and is not extended adaptively.
No original inputs are scanned.
"""

from functools import cache
from pathlib import Path
import json


PARAMETERS = (73, 127, 163, 257, 433, 487, 1093, 1459)


@cache
def factor(n):
    result = []
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent:
            result.append((p, exponent))
        p = 3 if p == 2 else p + 2
    if n > 1:
        result.append((n, 1))
    return tuple(result)


@cache
def proper(n):
    ds = [1]
    for p, exponent in factor(n):
        previous = ds[:]
        power = 1
        for _ in range(exponent):
            power *= p
            ds.extend(d * power for d in previous)
    return tuple(sorted(d for d in ds if 1 < d < n))


def coordinate(target):
    @cache
    def source(p):
        if p == target:
            return 1
        if p < 2 * target - 1:
            return 0
        assert factor(p) == ((p, 1),)
        return sum(value(d) for m in (p - 1, p + 1) for d in proper(m))

    @cache
    def value(n):
        if n == target:
            return 1
        if n < 2 * target - 1:
            return 0
        fs = factor(n)
        if fs == ((n, 1),):
            return 0  # Contracted odd-prime column, not an ordinary valuation.
        return (sum(e * source(p) for p, e in fs)
                - sum(value(d) for m in (n - 1, n + 1) for d in proper(m)))

    return value, source


def main():
    rows = []
    for p in PARAMETERS:
        assert factor(p) == ((p, 1),), p
        b, source = coordinate(p)
        terms = [b(p ** j) for j in range(1, 4)]
        sides = []
        for sign in (-1, 1):
            m = p ** 3 + sign
            nonzero = {d: b(d) for d in proper(m) if b(d)}
            sides.append({"sign": sign, "m": m,
                          "factorization": factor(m),
                          "nonzero_direct_children": nonzero,
                          "coordinate": sum(nonzero.values())})
        assert terms[2] == 3 - sum(side["coordinate"] for side in sides)
        assert terms[1] in (1, 2)
        row = {"p": p, "p_minus_one_factorization": factor(p - 1),
               "terms": terms, "D_fourth_coordinate": sum(terms),
               "cubic_neighbor_products": sides,
               "value_dependency_states": b.cache_info().currsize,
               "source_prime_states": source.cache_info().currsize}
        rows.append(row)
        print(json.dumps({k: row[k] for k in
                          ("p", "terms", "D_fourth_coordinate", "value_dependency_states")}),
              flush=True)
    result = {
        "definition": "B_p(2)=0, B_p(c(q))=1 if the odd prime q=p and0 otherwise",
        "declared_parameters": PARAMETERS,
        "reason": "Six fixed 2/3-smooth p-1 cases, the next Mersenne case127 with dyadic p+1, and one extra predeclared parameter1093. The original grouping of1093 with the smooth p-1 cases was incorrect;1092=2^2*3*7*13.",
        "cases": rows,
        "zeros": [row["p"] for row in rows if row["D_fourth_coordinate"] == 0],
        "scope": "Scalar-lemma tests on the declared eight primes only; a zero is not an original counterexample.",
    }
    Path(__file__).with_name("targeted_probe_results.json").write_text(
        json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
