#!/usr/bin/env python3
"""Independent source-expansion audit of the new actual H2 coupling case.

This does not import the locating kernel code or the author's recursive
valuation/character code.  It builds the complete dependency DAG once,
expands each c-value into ordinary integer sources in descending order,
and evaluates those signed source products.  Quadratic characters use
the Euclidean Jacobi algorithm, not Euler-power recursion.
"""

from collections import defaultdict
from functools import cache
from hashlib import sha256
from math import isqrt
from pathlib import Path
from time import perf_counter
import json


P, Q, R = 1622617, 6977, 13751
M = P * Q * Q
N = M - 1
OPPOSITE = M - 2
CHILDREN = (Q, P, Q * Q, P * Q)
HERE = Path(__file__).resolve().parent


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for divisor in range(2, isqrt(limit) + 1):
        if flags[divisor]:
            start = divisor * divisor
            flags[start::divisor] = bytes((limit - start) // divisor + 1)
    return flags, [n for n in range(2, limit + 1) if flags[n]]


def ordinary_valuation(n, p):
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def jacobi(a, n):
    assert n > 0 and n % 2
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


def normalized_source_character(n, p):
    while n % p == 0:
        n //= p
    answer = jacobi(n, p)
    assert answer in (-1, 1)
    return answer


def build_graph(trial_primes):
    @cache
    def factors(n):
        rest = n
        out = []
        for p in trial_primes:
            if p * p > rest:
                break
            if rest % p == 0:
                exponent = 0
                while rest % p == 0:
                    exponent += 1
                    rest //= p
                out.append((p, exponent))
        if rest > 1:
            out.append((rest, 1))
        assert n == product(p ** e for p, e in out)
        return tuple(out)

    def divisors(n):
        out = [1]
        for p, exponent in factors(n):
            powers = [p ** e for e in range(exponent + 1)]
            out = [d * power for d in out for power in powers]
        return sorted(d for d in out if 1 < d < n)

    graph = {}
    pending = set(CHILDREN)
    while pending:
        n = pending.pop()
        if n in graph:
            continue
        # Concatenation retains children shared by the two neighbors.
        children = divisors(n - 1) + divisors(n + 1)
        assert all(1 < d < n for d in children)
        graph[n] = children
        pending.update(d for d in children if d not in graph)
    return graph, factors


def product(values):
    answer = 1
    for value in values:
        answer *= value
    return answer


def expand_sources(root, graph, descending):
    coefficients = defaultdict(int, {root: 1})
    for n in descending:
        coefficient = coefficients[n]
        if coefficient:
            for d in graph[n]:
                coefficients[d] -= coefficient
    return {n: a for n, a in coefficients.items() if a}


def evaluate_sources(coefficients):
    valuations = [sum(a * ordinary_valuation(n, p) for n, a in coefficients.items())
                  for p in (P, Q, R)]
    # In {+1,-1}, both inversion and odd powers preserve the value.
    characters = [product(normalized_source_character(n, p)
                          for n, a in coefficients.items() if a % 2)
                  for p in (P, Q, OPPOSITE)]
    payload = ";".join(f"{n}:{a}" for n, a in sorted(coefficients.items()))
    return {"valuations": valuations, "characters": characters,
            "nonzero_source_count": len(coefficients),
            "odd_source_count": sum(a % 2 for a in coefficients.values()),
            "maximum_coefficient_bits": max(abs(a).bit_length() for a in coefficients.values()),
            "source_expansion_sha256": sha256(payload.encode()).hexdigest()}


def main():
    started = perf_counter()
    primality_limit = isqrt(OPPOSITE)
    flags, primes = sieve(primality_limit)
    assert all(flags[p] for p in (P, Q, R))
    # This is exhaustive division by every prime at most sqrt(OPPOSITE),
    # not a probable-prime test.
    prime_opposite = all(OPPOSITE % p for p in primes)
    assert prime_opposite
    trial_limit = isqrt(max(CHILDREN) + 1)
    trial_primes = [p for p in primes if p <= trial_limit]
    graph, factors = build_graph(trial_primes)
    descending = sorted(graph, reverse=True)
    records = []
    combined = defaultdict(int)
    for root in CHILDREN:
        coefficients = expand_sources(root, graph, descending)
        for n, a in coefficients.items():
            combined[n] += a
        records.append({"index": root, **evaluate_sources(coefficients)})
    combined = {n: a for n, a in combined.items() if a}
    total = evaluate_sources(combined)
    expected_coordinates = [[0, 1, 0], [1, 0, -2], [-2, 2, -3], [1, -3, -44]]
    expected_characters = [[1, 1, -1], [-1, 1, 1], [-1, -1, 1], [-1, -1, 1]]
    assert [record["valuations"] for record in records] == expected_coordinates
    assert [record["characters"] for record in records] == expected_characters
    assert total["valuations"] == [0, 0, -49]
    assert total["characters"] == [-1, 1, -1]
    assert product(total["characters"]) == 1
    assert M == 78986608690393 and N == 78986608690392
    assert OPPOSITE == 78986608690391
    assert P * P < M and Q < P and N % R == 10
    assert Q * Q == 30 * P + 19
    # Q_OPPOSITE exceeds every source, so its total valuation is zero.
    assert max(combined) < OPPOSITE
    output = {
        "p": P, "q": Q, "external_prime": R, "m": M, "n": N,
        "opposite_prime": OPPOSITE,
        "primality": {"method": "Eratosthenes sieve plus exhaustive prime division",
                      "sieve_and_trial_bound": primality_limit,
                      "opposite_prime_divisors_tested": len(primes),
                      "p_q_r_sieve_verified": True, "opposite_verified": prime_opposite},
        "dependency_nodes": len(graph), "dependency_edges_with_multiplicity": sum(map(len, graph.values())),
        "no_support_pruning": True, "coordinate_order": [P, Q, R],
        "character_prime_order": [P, Q, OPPOSITE], "child_records": records,
        "D_source_evaluation": total, "D_character_product": product(total["characters"]),
        "opposite_prime_valuation_zero_by_source_bound": True,
        "root_residue_mod_external": N % R, "c_root_external_valuation": 49,
        "H2": True, "p_squared": P * P, "q_squared": Q * Q,
        "child_neighbor_factorizations": {str(d): {str(sign): factors(d + sign) for sign in (-1, 1)} for d in CHILDREN},
        "seconds": perf_counter() - started,
        "all_claimed_coordinates_and_characters_verified": True,
        "original_conjecture_solved": False,
        "scope": "Exact failure of own-prime survival and of the product-character bridge at an actual H2 root. The external prime excludes this root; no full large Fraction is constructed.",
    }
    (HERE / "large_coupling_audit.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
