#!/usr/bin/env python3
"""Two exact algorithms for own prime-c-basis coordinates at two saved inputs.

The coordinate recursion and descending composite rewriting share only
elementary, completely factored divisor lists.  No interval or parameter
search is performed, and no giant literal rational product is constructed.
"""

from collections import defaultdict
from functools import cache
from heapq import heappop, heappush
from math import isqrt, prod
from pathlib import Path
import json


CASES = (
    {
        "name": "saved repeated-prime H2 example",
        "m": 78986608690393,
        "factors": ((6977, 2), (1622617, 1)),
        "coordinates": (1622617, 6977),
        "children": (6977, 1622617, 48678529, 11320998809),
        "expected_rows": ((0, 1), (1, 0), (-2, 2), (1, 1)),
        "expected_total": (0, 4),
        "existing_root_certificate": "../principal_gap_review/LARGE_COUPLING_REVIEW.md",
    },
    {
        "name": "reported squarefree H2 example",
        "m": 420039751,
        "factors": ((191, 1), (607, 1), (3623, 1)),
        "coordinates": (191, 607, 3623),
        "children": (191, 607, 3623, 115937, 691993, 2199161),
        "expected_rows": ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, -2), (-2, -1, 1), (13, 3, 1)),
        "expected_total": (13, 4, 1),
        "existing_root_certificate": "../exceptional_square_continuation/EXTERNAL_EXAMPLES_REVIEW.md",
    },
)

MAX_CHILD = max(d for case in CASES for d in case["children"])
FACTOR_BOUND = MAX_CHILD + 1
TRIAL_BOUND = isqrt(FACTOR_BOUND)


def sieve(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((limit - p * p) // p + 1)
    return tuple(n for n in range(2, limit + 1) if flags[n])


TRIAL_PRIMES = sieve(TRIAL_BOUND)


@cache
def factors(n):
    assert 1 <= n <= FACTOR_BOUND
    original = n
    out = []
    for p in TRIAL_PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            out.append((p, exponent))
    if n > 1:
        out.append((n, 1))
    assert prod(p**e for p, e in out) == original
    return tuple(out)


def divisor_list(factorization):
    out = [1]
    for p, exponent in factorization:
        old = tuple(out)
        for e in range(1, exponent + 1):
            out.extend(d * p**e for d in old)
    return tuple(sorted(out))


@cache
def children(k):
    assert k >= 2
    result = tuple(
        d
        for m in (k - 1, k + 1)
        for d in divisor_list(factors(m))
        if 1 < d < m
    )
    assert all(1 < d < k for d in result)
    return result


def is_prime(k):
    return k >= 2 and factors(k) == ((k, 1),)


def make_recursive_evaluator(coordinates):
    floor = min(coordinates)
    zero = (0,) * len(coordinates)

    @cache
    def ordinary_prime_weight(s):
        if s < floor:
            return zero
        assert is_prime(s) and s % 2
        out = [int(s == r) for r in coordinates]
        for d in children(s):
            if d >= floor:
                row = beta(d)
                for i, value in enumerate(row):
                    out[i] += value
        return tuple(out)

    @cache
    def beta(k):
        if k < floor:
            return zero
        if is_prime(k):
            # The odd-prime c-values themselves are basis generators.
            return tuple(int(k == r) for r in coordinates)
        out = [0] * len(coordinates)
        for s, exponent in factors(k):
            if s >= floor:
                row = ordinary_prime_weight(s)
                for i, value in enumerate(row):
                    out[i] += exponent * value
        for d in children(k):
            if d >= floor:
                row = beta(d)
                for i, value in enumerate(row):
                    out[i] -= value
        return tuple(out)

    return beta, ordinary_prime_weight


def rewrite_audit(initial_indices, coordinates):
    """Descend c-indices directly, stopping at prime basis generators.

    For composite k, rewrite
      c(k) = product_s c(s)^v_s(k)
             * product_s product_(d child of s) c(d)^v_s(k)
             / product_(d child of k) c(d).

    All rewritten indices are strictly smaller than k. No beta() or
    ordinary_prime_weight() function is called by this implementation.
    """
    floor = min(coordinates)
    weights = defaultdict(int)
    heap = []
    queued = set()
    processed = set()
    answer = [0] * len(coordinates)
    position = {r: i for i, r in enumerate(coordinates)}
    rewrite_edge_occurrences = 0
    largest_weight = 0

    def add(index, coefficient, parent=None):
        if index < floor:
            return
        if parent is not None:
            assert index < parent
        assert index not in processed
        weights[index] += coefficient
        if index not in queued:
            queued.add(index)
            heappush(heap, -index)

    for k in initial_indices:
        add(k, 1)
    while heap:
        k = -heappop(heap)
        coefficient = weights[k]
        processed.add(k)
        largest_weight = max(largest_weight, abs(coefficient))
        if not coefficient:
            continue
        if is_prime(k):
            if k in position:
                answer[position[k]] += coefficient
            continue
        for s, exponent in factors(k):
            if s < floor:
                continue
            add(s, coefficient * exponent, parent=k)
            rewrite_edge_occurrences += 1
            for d in children(s):
                if d >= floor:
                    add(d, coefficient * exponent, parent=k)
                    rewrite_edge_occurrences += 1
        for d in children(k):
            if d >= floor:
                add(d, -coefficient, parent=k)
                rewrite_edge_occurrences += 1
    return tuple(answer), {
        "processed_indices": len(processed),
        "rewrite_edge_occurrences": rewrite_edge_occurrences,
        "largest_absolute_pending_weight": largest_weight,
        "no_recursive_beta_or_source_weight_calls": True,
    }


def main():
    records = []
    for case in CASES:
        m = case["m"]
        assert prod(p**e for p, e in case["factors"]) == m
        assert all(is_prime(p) for p, _ in case["factors"])
        assert divisor_list(case["factors"])[1:-1] == case["children"]
        assert all(p * p < m for p, _ in case["factors"])
        coordinates = case["coordinates"]
        beta, weight = make_recursive_evaluator(coordinates)
        rows = tuple(beta(k) for k in case["children"])
        total = tuple(sum(row[i] for row in rows) for i in range(len(coordinates)))
        assert rows == case["expected_rows"]
        assert total == case["expected_total"]
        independent_rows = []
        row_statistics = []
        for k in case["children"]:
            row, statistics = rewrite_audit((k,), coordinates)
            independent_rows.append(row)
            row_statistics.append(statistics)
        assert tuple(independent_rows) == rows
        rewritten_total, total_statistics = rewrite_audit(case["children"], coordinates)
        assert rewritten_total == total
        # These are ordinary-prime weights h_r(s), included to distinguish
        # them from the basis coordinates beta_r(c(s))=delta_rs.
        own_source_weights = {str(s): weight(s) for s in coordinates}
        records.append(
            {
                "name": case["name"],
                "root": m - 1,
                "m": m,
                "m_factors": case["factors"],
                "opposite_neighbor": m - 2,
                "existing_root_and_opposite_primality_certificate": case["existing_root_certificate"],
                "H2_neighbor_prime_squares": {str(p): p * p for p, _ in case["factors"]},
                "coordinates": coordinates,
                "children": case["children"],
                "beta_rows_recursive": rows,
                "beta_rows_descending_rewrite": independent_rows,
                "D_beta_recursive": total,
                "D_beta_descending_rewrite": rewritten_total,
                "ordinary_prime_source_weights_at_own_primes": own_source_weights,
                "recursive_beta_states": beta.cache_info().currsize,
                "recursive_source_weight_states": weight.cache_info().currsize,
                "individual_rewrite_statistics": row_statistics,
                "combined_rewrite_statistics": total_statistics,
                "all_algorithms_agree": True,
            }
        )
    report = {
        "scope": "Exactly two previously saved actual H2 own-valuation-zero examples. No interval search or positivity theorem.",
        "basis": "2 and c(r) for odd primes r",
        "coordinate_meaning": "beta_r in the unique integral multiplicative prime-c-basis normal form",
        "factorization_method": "Complete Eratosthenes prime sieve and exhaustive trial factorization; exact product and domain guards.",
        "trial_prime_bound": TRIAL_BOUND,
        "trial_prime_count": len(TRIAL_PRIMES),
        "maximum_factor_input": FACTOR_BOUND,
        "cases": records,
        "all_assertions_passed": True,
        "original_conjecture_solved": False,
    }
    output = Path(__file__).with_name("targeted_basis_checks.json")
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"output": str(output), "cases": [{"root": r["root"], "coordinates": r["coordinates"], "D_beta": r["D_beta_recursive"], "rewrite_statistics": r["combined_rewrite_statistics"]} for r in records], "all_assertions_passed": True}, indent=2))


if __name__ == "__main__":
    main()
