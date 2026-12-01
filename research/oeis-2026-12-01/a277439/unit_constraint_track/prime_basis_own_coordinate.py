#!/usr/bin/env python3
"""Five saved power cases, in the integral prime basis.

Contract prime-index columns to their defining basis vectors. No global
prefix, original-conjecture interval, or pool of repair blocks is scanned.
"""

from functools import cache
from pathlib import Path
import json

from verify_composite_reconstruction import factors, proper, c_vector, normal_form


def coordinate(target):
    @cache
    def source(q):
        assert factors(q) == ((q, 1),)
        if q == target:
            return 1
        if q < 2 * target - 1:
            return 0
        return int(q == target) + sum(value(d) for m in (q - 1, q + 1)
                                      for d in proper(m))

    @cache
    def value(n):
        if n == target:
            return 1
        if n < 2 * target - 1:
            return 0
        fs = factors(n)
        if fs == ((n, 1),):
            return int(n == target)
        return (sum(e * source(q) for q, e in fs)
                - sum(value(d) for m in (n - 1, n + 1) for d in proper(m)))

    return value, source


def main():
    crosschecks = []
    for p, n in [(3, 9), (5, 25), (7, 49), (7, 343), (17, 289), (17, 4913)]:
        value, source = coordinate(p)
        got = value(n)
        want = normal_form(c_vector(n))[1].get(p, 0)
        assert got == want
        crosschecks.append({"p": p, "n": n, "coefficient": got})
    rows = []
    for p, k in [(7, 4), (17, 6), (3, 9), (953, 4), (4327, 4)]:
        value, source = coordinate(p)
        terms = [value(p ** j) for j in range(1, k)]
        rows.append({"p": p, "k": k, "m": p ** k,
                     "saved_case_kind": ("separate saved power family; ordinary own coordinate 119"
                                         if (p, k) == (3, 9) else
                                         "prior independently verified ordinary own-prime cancellation"),
                     "terms": terms, "sum": sum(terms),
                     "composite_or_prime_value_states": value.cache_info().currsize,
                     "source_prime_states": source.cache_info().currsize})
    # This diagnostic was run before the coordinating instruction to retain
    # only saved cancellations. Its finite inconclusive outcome is retained;
    # the range is fixed and will not be enlarged.
    diagnostic = []
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
              53, 59, 61, 67, 71):
        value, source = coordinate(p)
        terms = [value(p ** j) for j in range(1, 4)]
        diagnostic.append({"p": p, "terms": terms, "sum": sum(terms)})
    assert sum(c_vector(3 ** j).get(3, 0) for j in range(1, 9)) == 119
    result = {"scope": "Four pre-existing own-prime-cancellation branches plus the separate saved 3^9 family (ordinary own coordinate 119), six fixed small algorithm comparisons, and the frozen inconclusive 19-prime diagnostic through 71; no general survival claim.",
              "crosschecks": crosschecks, "power_cases": rows,
              "frozen_fourth_power_diagnostic": diagnostic}
    path = Path(__file__).with_name("prime_basis_own_coordinate_checks.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
