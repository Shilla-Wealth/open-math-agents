#!/usr/bin/env python3
"""Three-source squareclass witnesses at four fixed, previously saved roots.

Nonsquareness of these four products was already proved by Legendre
characters in paired_arithmetic_second_track/README.md section 3. Here
the full vector also tests the three-source-span candidate. Sympy proposes
factorizations; every factor is certified by elementary trial division
against a complete Eratosthenes prime sieve. Output retains concise
certificates, not the much larger intermediate factorization cache.
"""

from __future__ import annotations

from functools import cache
from heapq import heappop, heappush
from math import isqrt, prod
from pathlib import Path
from time import monotonic
import json

from sympy import factorint


CASES = ((7, 4, 2400), (17, 6, 24137568),
         (953, 4, 824843587680), (4327, 4, 350548070339040))
WITNESSES = (17, 19, 13, 17)
NODE_CAP = 100000
SECONDS_PER_CASE = 120
MAX_INTEGER = max(n + 1 for _, _, n in CASES)
TRIAL_BOUND = isqrt(MAX_INTEGER)


def prime_table(bound: int):
    table = bytearray(b"\x01") * (bound + 1)
    table[0:2] = b"\x00\x00"
    for p in range(2, isqrt(bound) + 1):
        if table[p]:
            table[p*p:bound+1:p] = b"\x00" * (((bound-p*p)//p)+1)
    primes = [i for i in range(2, bound + 1) if table[i]]
    return table, primes


class Evaluator:
    def __init__(self, max_integer=MAX_INTEGER):
        self.max_integer = max_integer
        self.trial_bound = isqrt(max_integer)
        self.table, self.primes = prime_table(self.trial_bound)
        self.factors = {}
        self.labels = {}
        self.nodes = {}

    @cache
    def prime_exact(self, n: int) -> bool:
        if n < 2:
            return False
        if n <= self.trial_bound:
            return bool(self.table[n])
        assert n <= self.max_integer
        for p in self.primes:
            if p * p > n:
                return True
            if n % p == 0:
                return False
        return True

    def factor(self, n: int):
        assert 1 <= n <= self.max_integer
        if n not in self.factors:
            proposed = tuple(sorted((int(p), int(e)) for p, e in factorint(n).items()))
            assert prod(p ** e for p, e in proposed) == n
            assert all(e >= 1 and self.prime_exact(p) for p, e in proposed)
            self.factors[n] = proposed
        return self.factors[n]

    def proper(self, n: int):
        ds = [1]
        for p, e in self.factor(n):
            ds = [d * p ** j for d in ds for j in range(e + 1)]
        return [d for d in ds if 1 < d < n]

    def source_class(self, n: int) -> int:
        result = 0
        for p, e in self.factor(n):
            if e % 2:
                if p not in self.labels:
                    self.labels[p] = len(self.labels)
                result ^= 1 << self.labels[p]
        return result

    def squareclass(self, children):
        active = set()
        heap = []
        def toggle(d):
            if d in active:
                active.remove(d)
            else:
                active.add(d)
                heappush(heap, -d)
        for d in children:
            toggle(d)
        processed_sources = 0
        result = 0
        started = monotonic()
        while heap:
            if processed_sources >= NODE_CAP or monotonic() - started > SECONDS_PER_CASE:
                return {"status": "budget_limited", "processed_sources": processed_sources,
                        "active_nodes": len(active), "seconds": monotonic() - started}
            n = -heappop(heap)
            if n not in active:
                continue
            active.remove(n)
            processed_sources += 1
            result ^= self.source_class(n)
            for neighbor in (n - 1, n + 1):
                for d in self.proper(neighbor):
                    assert d < n
                    toggle(d)
        odd_primes = sorted(p for p, i in self.labels.items() if result >> i & 1)
        return {"status": "complete", "squareclass_primes": odd_primes,
                "processed_sources": processed_sources,
                "is_rational_square": not odd_primes,
                "seconds": monotonic() - started}


def main():
    ev = Evaluator()
    records = []
    for (p, k, n), witness in zip(CASES, WITNESSES):
        assert p ** k == n + 1 and ev.prime_exact(p) and ev.prime_exact(n - 1)
        children = [p ** j for j in range(1, k)]
        record = {"n": n, "neighbor_power": {"p": p, "k": k},
                  "prime_other_neighbor": n - 1, "children": children}
        evaluation = ev.squareclass(children)
        assert evaluation["status"] == "complete"
        odd_primes = evaluation.pop("squareclass_primes")
        assert witness in odd_primes and ev.prime_exact(witness)
        assert all(m % witness for m in (n - 1, n, n + 1))
        record.update(evaluation)
        record.update({"squareclass_prime_count": len(odd_primes),
                       "first_squareclass_primes": odd_primes[:15],
                       "separating_prime": witness,
                       "S_witness_parity": 1,
                       "three_source_parities": [0, 0, 0],
                       "outside_three_source_span": True})
        records.append(record)
        print(json.dumps(record), flush=True)
    result = {"declared_cases": CASES, "node_cap_per_case": NODE_CAP,
              "seconds_cap_per_case": SECONDS_PER_CASE,
              "method": "complete characteristic-two downward canonical source expansion",
              "primality_method": "complete trial division using a certified Eratosthenes sieve",
              "trial_sieve_bound": TRIAL_BOUND,
              "scope": "four fixed earlier targets; their nonsquareness was already known; new check is exclusion from the three-source span",
              "records": records,
              "certified_factorization_count": len(ev.factors)}
    path = Path(__file__).with_name("targeted_squareclasses.json")
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"output": str(path), "factorization_count": len(ev.factors)}), flush=True)


if __name__ == "__main__":
    main()
