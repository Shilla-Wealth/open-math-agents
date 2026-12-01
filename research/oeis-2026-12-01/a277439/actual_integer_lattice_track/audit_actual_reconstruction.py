#!/usr/bin/env python3
"""Exact selected checks of the actual-support reconstruction and normal form.

Standard library only. The c-vectors are independently propagated by the
literal canonical recurrence on a dependency DAG, without importing the
LP discovery module or the integer-relation implementation.
"""

from collections import defaultdict
from functools import cache
from fractions import Fraction
from itertools import combinations
from math import isqrt, lcm
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent


@cache
def factor(n):
    assert n >= 1
    out, remainder = {}, n
    p = 2
    while p * p <= remainder:
        while remainder % p == 0:
            out[p] = out.get(p, 0) + 1
            remainder //= p
        p = 3 if p == 2 else p + 2
    if remainder > 1:
        out[remainder] = out.get(remainder, 0) + 1
    return out


def prime(n):
    return n > 1 and factor(n) == {n: 1}


@cache
def divisors(n):
    out = [1]
    for p, exponent in factor(n).items():
        old = out[:]
        for j in range(1, exponent + 1):
            out.extend(d * p ** j for d in old)
    return tuple(sorted(d for d in out if 1 < d < n))


def composite_children(m):
    return {d for d in divisors(m) if not prime(d)}


def actual_children(n):
    assert n > 2 and n % 2 == 0
    lower, upper = set(divisors(n - 1)), set(divisors(n + 1))
    assert not lower & upper
    return lower | upper


def h2(n):
    return n > 2 and n % 2 == 0 and all(
        p * p < n + 1
        for m in (n - 1, n + 1) if not prime(m)
        for p in factor(m)
    )


def reconstruct(composites):
    """Return every H2 root compatible with a specified nonempty C."""
    composites = set(composites)
    assert composites and all(m >= 9 and m % 2 and not prime(m) for m in composites)
    vertices = set().union(*(set(factor(m)) for m in composites))
    adjacency = {p: set() for p in vertices}
    for m in composites:
        for p, q in combinations(factor(m), 2):
            adjacency[p].add(q)
            adjacency[q].add(p)
    unseen, components = set(vertices), []
    while unseen:
        pending, component = [min(unseen)], set()
        while pending:
            p = pending.pop()
            if p in component:
                continue
            component.add(p)
            pending.extend(adjacency[p] - component)
        unseen -= component
        components.append(component)
    if len(components) > 2:
        return []
    neighbors = []
    for component in components:
        if any(adjacency[p] != component - {p} for p in component):
            return []
        local = {d for d in composites if set(factor(d)) <= component}
        if len(component) == 1:
            p = next(iter(component))
            m = p * max(local)
        else:
            m = lcm(*local)
        if composite_children(m) != local:
            return []
        neighbors.append(m)
    if len(neighbors) == 2:
        lo, hi = sorted(neighbors)
        candidates = [lo + 1] if hi - lo == 2 else []
    else:
        m = neighbors[0]
        candidates = []
        if prime(m + 2):
            candidates.append(m + 1)
        s = isqrt(m - 2)
        if prime(m - 2) or (s * s == m - 2 and prime(s)):
            candidates.append(m - 1)
    return sorted(n for n in candidates if h2(n)
                  and {d for d in actual_children(n) if not prime(d)} == composites)


@cache
def column(n):
    result = defaultdict(int, factor(n))
    for m in (n - 1, n + 1):
        for d in divisors(m):
            for p, exponent in column(d).items():
                result[p] -= exponent
    return {p: exponent for p, exponent in result.items() if exponent}


def normal_form(vector):
    remaining = defaultdict(int, vector)
    beta = {}
    while any(p > 2 and exponent for p, exponent in remaining.items()):
        p = max(p for p, exponent in remaining.items() if p > 2 and exponent)
        exponent = remaining[p]
        beta[p] = exponent
        assert column(p)[p] == 1
        for q, value in column(p).items():
            remaining[q] -= exponent * value
    return remaining.get(2, 0), beta


def product_vector(indices):
    out = defaultdict(int)
    for d in indices:
        for p, exponent in column(d).items():
            out[p] += exponent
    return {p: exponent for p, exponent in out.items() if exponent}


@cache
def literal_c(n):
    out = Fraction(n)
    for m in (n - 1, n + 1):
        for d in divisors(m):
            out /= literal_c(d)
    return out


def literal_product(indices):
    out = Fraction(1)
    for d in indices:
        out *= literal_c(d)
    return out


def normal_form_fraction(scalar, beta):
    out = Fraction(2) ** scalar
    for p, exponent in beta.items():
        out *= literal_c(p) ** exponent
    return out


def main():
    cases = []
    for n in (26, 28, 104, 106, 148, 18230, 25440, 24678, 298350, 311468):
        assert h2(n)
        selected = actual_children(n)
        composites = {d for d in selected if not prime(d)}
        roots = reconstruct(composites)
        assert n in roots and len(roots) <= 2
        own = set().union(*(set(factor(d)) for d in composites))
        isolated = {d for d in selected if prime(d)} - own
        assert len(isolated) <= 1
        if isolated:
            p = next(iter(isolated))
            assert n - 1 == p * p
        cases.append({"root": n, "neighbors": [n - 1, n + 1],
                      "composite_children": sorted(composites),
                      "reconstructed_roots": roots, "isolated_primes": sorted(isolated)})
    assert reconstruct({9}) == [26, 28]
    assert reconstruct({15, 21, 35}) == [104, 106]
    rejected = [{15, 35}, {27}, {9, 25}, {9, 15, 45}]
    for proposal in rejected:
        assert reconstruct(proposal) == []

    matching = []
    for n in (26, 28, 148, 18230, 25440, 24678, 298350):
        selected = actual_children(n)
        composites = {d for d in selected if not prime(d)}
        selected_primes = selected - composites
        scalar, beta = normal_form(product_vector(selected))
        composite_scalar, gamma = normal_form(product_vector(composites))
        assert scalar == composite_scalar
        for p in set(beta) | set(gamma) | selected_primes:
            assert beta.get(p, 0) == gamma.get(p, 0) + int(p in selected_primes)
        matching.append({"root": n, "T": scalar,
                         "own_beta": {p: beta.get(p, 0) for p in sorted(selected_primes)},
                         "sum_beta": sum(beta.values()),
                         "nonzero_beta_count": sum(e != 0 for e in beta.values())})

    scalar, beta = normal_form(product_vector(divisors(1455)))
    assert scalar == 0 and sum(beta.values()) == -13
    assert beta[min(beta)] == -3 and min(beta) == 3
    uniform_weight_counterexample = {
        "neighbor": 1455, "proper_divisors": list(divisors(1455)),
        "T": scalar, "sum_beta": sum(beta.values()), "beta": dict(sorted(beta.items())),
        "claim": "No separator with one common positive weight on every c(p), regardless of its weight on 2."}

    # Two direct proposed global signs fail on small prescribed inputs.
    source_scalar, source_beta = normal_form({17: 1})
    assert (source_scalar, source_beta) == (7, {17: 1, 5: -1, 3: 3})
    assert normal_form_fraction(source_scalar, source_beta) == 17
    own_positive_counterexamples = []
    for n, m, expected in ((2400, 2401, {7: -2}),
                           (4720, 4719, {3: -14, 11: -11, 13: -12})):
        assert h2(n) and prime(2 * n - m)
        scalar, beta = normal_form(product_vector(divisors(m)))
        own = {p: beta.get(p, 0) for p in factor(m)}
        assert own == expected
        fraction = literal_product(divisors(m))
        assert normal_form_fraction(scalar, beta) == fraction
        own_positive_counterexamples.append({
            "root": n, "composite_neighbor": m, "prime_opposite": 2 * n - m,
            "neighbor_factorization": factor(m), "children": list(divisors(m)),
            "T": scalar, "beta": dict(sorted(beta.items())), "own_beta": own,
            "literal_numerator": fraction.numerator, "literal_denominator": fraction.denominator,
            "fraction_normal_form_verified": True})
    assert [normal_form(column(d))[1].get(7, 0) for d in (7, 49, 343)] == [1, 2, -5]

    # Final parent-requested question in the unchanged existing cutoff.
    # This is an observation, not a proof of universal own-beta survival.
    cached_beta = {}
    zero_own, composite_count = [], 0
    for m in range(9, 5002, 2):
        if prime(m):
            continue
        beta_sum = defaultdict(int)
        for d in divisors(m):
            if d not in cached_beta:
                cached_beta[d] = normal_form(column(d))[1]
            for p, exponent in cached_beta[d].items():
                beta_sum[p] += exponent
        composite_count += 1
        if all(beta_sum[p] == 0 for p in factor(m)):
            zero_own.append(m)
    assert composite_count == 1832 and zero_own == []

    certificate = json.loads((HERE / "monotone_dual_certificate.json").read_text())
    prime_weights = {int(p): w for p, w in certificate["prime_weights"].items()}
    anchor_value = sum(prime_weights.get(p, 0) * e
                       for p, e in product_vector(divisors(18231)).items())
    assert anchor_value == -131607
    out = {"scope": "Prescribed exact checks; completeness is proved in README.md, not inferred from sampling.",
           "reconstruction_cases": cases,
           "rejected_composite_sets": [sorted(x) for x in rejected],
           "lattice_matching_cases": matching,
           "uniform_weight_counterexample": uniform_weight_counterexample,
           "source_prime_positivity_counterexample": {
               "source_prime": 17, "T": source_scalar, "beta": source_beta,
               "fraction_normal_form_verified": True},
           "own_beta_positivity_counterexamples": own_positive_counterexamples,
           "fixed_table_own_beta_zero_question": {
               "maximum_neighbor": 5001, "odd_composites_checked": composite_count,
               "all_own_beta_zero_examples": zero_own,
               "warning": "Finite observation only; the nonvanishing statement remains unproved."},
           "fixed_dual_extension_failure": {
               "actual_H2_root": 18230, "composite_neighbor": 18231,
               "indices": list(divisors(18231)), "weighted_value": anchor_value,
               "claim": "The saved prime weights, extended by zero, do not separate the infinite monotone cone."},
           "canonical_column_count": column.cache_info().currsize,
           "all_checks_passed": True}
    (HERE / "actual_reconstruction_checks.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"reconstruction_cases": len(cases), "rejected_composite_sets": len(rejected),
                      "lattice_matching_cases": len(matching),
                      "canonical_column_count": column.cache_info().currsize,
                      "all_checks_passed": True}, indent=2))


if __name__ == "__main__":
    main()
