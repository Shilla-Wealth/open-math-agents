#!/usr/bin/env python3
"""Independent exact scalar audit of two already saved mixed-prime cases.

No parameter search. Uses an independently written source-weight function
and the literal additive canonical recurrence for the integral basis.
Factorizations are proposed by sympy and proved by trial division through
an Eratosthenes table, as in this track's evaluator. No code from the
reviewed unit_constraint_track implementation is imported.
"""

from functools import cache
from pathlib import Path
import json

from targeted_squareclasses import Evaluator


CASES = ((373649, 1933), (1622617, 6977))
MAX_ARGUMENT = max(max(p * q, q * q) for p, q in CASES) + 1


def coordinate(ev, target):
    @cache
    def prime_weight(q):
        if q < target:
            return 0
        assert ev.prime_exact(q)
        if q == target:
            return 1
        # This is B_target(q), using q=c(q)D(q-1)D(q+1).
        return sum(c_weight(d) for m in (q - 1, q + 1)
                   for d in ev.proper(m))

    @cache
    def c_weight(n):
        if n < target:
            return 0
        fs = ev.factor(n)
        if fs == ((n, 1),):
            return int(n == target)
        source = sum(e * prime_weight(q) for q, e in fs)
        return source - sum(c_weight(d) for m in (n - 1, n + 1)
                            for d in ev.proper(m))

    return c_weight


def main():
    ev = Evaluator(MAX_ARGUMENT)
    rows = []
    for p, q in CASES:
        assert p > q and ev.prime_exact(p) and ev.prime_exact(q)
        children = (q, p, q * q, p * q)
        coords = []
        for target in (p, q):
            b = coordinate(ev, target)
            terms = [b(d) for d in children]
            coords.append({"target": target, "terms": terms, "sum": sum(terms)})
        rows.append({"p": p, "q": q, "m": p * q * q,
                     "child_order": list(children), "coordinates": coords})
    reference = json.loads((Path(__file__).parents[1] / "unit_constraint_track" /
                            "saved_two_prime_basis_checks.json").read_text())
    for got, expected in zip(rows, reference["rows"]):
        assert (got["p"], got["q"], got["m"]) == (expected["p"], expected["q"], expected["m"])
        for a, b in zip(got["coordinates"], expected["coordinates"]):
            assert a["target"] == b["target"] and a["terms"] == b["terms"]
            assert a["sum"] == b["sum"]
    output = {"scope": "Independent audit of two declared saved cases only",
              "all_match_reviewed_certificate": True,
              "factorization_count": len(ev.factors),
              "primality_certification": "Complete trial division through an Eratosthenes sieve",
              "trial_bound": ev.trial_bound,
              "rows": rows}
    target = Path(__file__).with_name("saved_two_prime_basis_independent_checks.json")
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
