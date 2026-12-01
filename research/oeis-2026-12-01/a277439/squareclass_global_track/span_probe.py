#!/usr/bin/env python3
"""Reproduce the already declared F2 tests; no range extension.

The prefix ends at 2000, within a prefix already used by other tracks.
The twelve source-square family parameters are fixed in advance. The
universal three-source-span assertion is a conjecture, not a result.
"""

from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json

from targeted_squareclasses import Evaluator


PREFIX_END = 2000
FAMILY_PARAMETERS = (5, 7, 13, 19, 31, 43, 61, 73, 103, 109, 139, 151)


def span_three(a, b, c):
    return (frozenset(), a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c)


def integer_class(evaluator, n):
    return frozenset(p for p, e in evaluator.factor(n) if e % 2)


def h2(evaluator, n):
    return all(q * q < n + 1
               for m in (n - 1, n + 1) if not evaluator.prime_exact(m)
               for q, _ in evaluator.factor(m))


@cache
def trial_proper(m):
    ds = set()
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            ds.add(d)
            ds.add(m // d)
    return tuple(sorted(ds))


@cache
def literal_c(n):
    result = Fraction(n)
    if n == 1:
        return Fraction(1)
    for m in (n - 1, n + 1):
        for d in trial_proper(m):
            assert d < n
            result /= literal_c(d)
    return result


def literal_S(n):
    return prod((literal_c(d)
                 for m in (n - 1, n + 1) for d in trial_proper(m)),
                start=Fraction(1))


def prefix_probe():
    ev = Evaluator(PREFIX_END + 1)
    columns = [frozenset() for _ in range(PREFIX_END + 1)]
    S_classes = [frozenset() for _ in range(PREFIX_END + 1)]
    for n in range(2, PREFIX_END + 1):
        S = frozenset()
        for m in (n - 1, n + 1):
            for d in ev.proper(m):
                assert d < n
                S ^= columns[d]
        S_classes[n] = S
        columns[n] = integer_class(ev, n) ^ S
    tested = []
    failures = []
    for n in range(3, PREFIX_END + 1):
        if not h2(ev, n):
            continue
        if ev.prime_exact(n - 1) and ev.prime_exact(n + 1):
            continue
        tested.append(n)
        sources = tuple(integer_class(ev, m) for m in (n - 1, n, n + 1))
        if S_classes[n] in span_three(*sources):
            failures.append(n)
    assert len(tested) == 263 and not failures
    # The H2 qualification matters: n=11 violates the assertion in H1.
    assert literal_S(11) == 120
    assert S_classes[11] == integer_class(ev, 10) ^ integer_class(ev, 12)
    assert not h2(ev, 11)
    # A character can need two prime coordinates even when span separation holds.
    sources26 = tuple(integer_class(ev, m) for m in (25, 26, 27))
    dual26 = frozenset((2, 13))
    assert S_classes[26] == frozenset((2, 3))
    assert literal_S(26) == Fraction(27, 32)
    assert all(len(dual26 & source) % 2 == 0 for source in sources26)
    assert len(dual26 & S_classes[26]) % 2 == 1
    return {"last_root": PREFIX_END, "H2_non_twin_count": len(tested),
            "tested_roots": tested, "span_membership_failures": failures,
            "scope": "Evidence on an existing prefix only; no universal claim",
            "H1_failure": {"n": 11, "S": [120, 1],
                           "class_primes": [2, 3, 5],
                           "equals_neighbor_class_sum": True},
            "two_coordinate_separator": {"n": 26, "S": [27, 32],
                                         "S_class_primes": [2, 3],
                                         "source_classes": [sorted(s) for s in sources26],
                                         "character_primes": [2, 13]}}


def source_square_family():
    roots = [L * (2 * L - 3) ** 2 - 1 for L in FAMILY_PARAMETERS]
    ev = Evaluator(max(roots) + 1)
    rows = []
    for L, n in zip(FAMILY_PARAMETERS, roots):
        assert ev.prime_exact(L) and ev.prime_exact(L - 2)
        assert n - 1 == (L - 2) * (2 * L - 1) ** 2
        assert h2(ev, n)
        children = ev.proper(n - 1) + ev.proper(n + 1)
        source_classes = []
        for m in (n - 1, n + 1):
            block_class = frozenset()
            for d in ev.proper(m):
                block_class ^= integer_class(ev, d)
            source_classes.append(block_class)
        assert source_classes == [frozenset(), frozenset()]
        evaluation = ev.squareclass(children)
        assert evaluation["status"] == "complete"
        support = frozenset(evaluation["squareclass_primes"])
        root_classes = tuple(integer_class(ev, m) for m in (n - 1, n, n + 1))
        assert support not in span_three(*root_classes)
        separating = sorted(support - frozenset().union(*root_classes))
        assert separating
        rows.append({"L": L, "n": n, "H2": True,
                     "ordinary_divisor_source_classes": [[], []],
                     "source_nodes": evaluation["processed_sources"],
                     "S_squareclass_prime_count": len(support),
                     "first_S_class_primes": sorted(support)[:12],
                     "root_integer_classes": [sorted(s) for s in root_classes],
                     "separating_prime": separating[0],
                     "outside_three_source_span": True})
    return {"declared_parameters": FAMILY_PARAMETERS,
            "scope": "Twelve fixed structured targets, not a parameter or interval search",
            "records": rows}


def odd_closed_failure():
    indices = (3, 5, 7, 15)
    assert all(set(trial_proper(m)) <= set(indices) for m in indices)
    values = [literal_c(d) for d in indices]
    result = prod(values, start=Fraction(1))
    assert result == Fraction(225, 1024) == Fraction(15, 32) ** 2
    return {"indices": indices, "closed_under_proper_divisors_above_one": True,
            "c_values": [[str(x.numerator), str(x.denominator)] for x in values],
            "product": [225, 1024], "square_root": [15, 32],
            "scope": "Refutes generic odd divisor-closed nonsquareness, not the original conjecture"}


def main():
    output = {"prefix": prefix_probe(), "source_square_family": source_square_family(),
              "generic_closed_set_failure": odd_closed_failure(),
              "universal_span_candidate": "UNPROVED",
              "original_A277439": "UNPROVED; no counterexample found"}
    target = Path(__file__).with_name("span_probe_results.json")
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"prefix_count": output["prefix"]["H2_non_twin_count"],
                      "family_count": len(output["source_square_family"]["records"]),
                      "odd_closed_product": [225, 1024],
                      "universal_candidate": "UNPROVED"}))


if __name__ == "__main__":
    main()
