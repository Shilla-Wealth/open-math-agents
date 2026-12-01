"""Exact falsification probe for the triple-Hilbert obstruction, not a proof.

The tested candidate says that, for every non-twin index n, at least one of
(S(n),n-1), (S(n),n), (S(n),n+1) is nonsplit at a finite place.  S is the
canonical denominator product.  A finite-local sieve only filters candidates;
each survivor is checked using its entire exact rational squareclass.
"""
from array import array
from functools import lru_cache
import argparse
import json
from pathlib import Path
from time import perf_counter


def probe(limit):
    started = perf_counter()
    places = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    spf = array("I", range(limit + 2))
    for p in range(2, limit + 2):
        if spf[p] == p:
            for k in range(p * p, limit + 2, p):
                if spf[k] == k:
                    spf[k] = p

    @lru_cache(None)
    def prime_mask(p):
        if p == 2:
            result = 1
        else:
            result = (((p - 1) // 2 % 2) << 1) | (((p * p - 1) // 8 % 2) << 2)
        for i, q in enumerate(places[1:]):
            coordinate = 1 if p == q else 2 * (pow(p % q, (q - 1) // 2, q) == q - 1)
            result |= coordinate << (3 + 2 * i)
        return result

    source = array("Q", [0]) * (limit + 2)
    for n in range(2, limit + 2):
        source[n] = source[n // spf[n]] ^ prime_mask(spf[n])

    def local_hilbert_mask(a, b):
        result = (
            ((a >> 1) & 1) * ((b >> 1) & 1)
            + (a & 1) * ((b >> 2) & 1)
            + (b & 1) * ((a >> 2) & 1)
        ) % 2
        for i, p in enumerate(places[1:]):
            x, y = (a >> (3 + 2 * i)) & 3, (b >> (3 + 2 * i)) & 3
            bit = (
                (x & 1) * (y & 1) * ((p - 1) // 2)
                + (x & 1) * ((y >> 1) & 1)
                + (y & 1) * ((x >> 1) & 1)
            ) % 2
            result |= bit << (i + 1)
        return result

    denominator = array("Q", [0]) * (limit + 2)
    candidates = []
    for n in range(2, limit + 1):
        s = denominator[n - 1] ^ denominator[n + 1]
        twin = n > 2 and spf[n - 1] == n - 1 and spf[n + 1] == n + 1
        if n > 2 and not twin and not any(
            local_hilbert_mask(s, source[b]) for b in (n - 1, n, n + 1)
        ):
            candidates.append(n)
        c = source[n] ^ s
        for m in range(2 * n, limit + 2, n):
            denominator[m] ^= c

    @lru_cache(None)
    def factor(n):
        result = []
        while n > 1:
            p, v = spf[n], 0
            while n % p == 0:
                n //= p
                v += 1
            result.append((p, v))
        return tuple(result)

    @lru_cache(None)
    def squareclass(n):
        return frozenset(p for p, v in factor(n) if v % 2)

    @lru_cache(None)
    def proper_divisors(n):
        result = [1]
        for p, v in factor(n):
            old = result[:]
            for j in range(1, v + 1):
                result.extend(d * p**j for d in old)
        return tuple(d for d in result if 1 < d < n)

    @lru_cache(None)
    def c_squareclass(n):
        result = set(squareclass(n))
        for m in (n - 1, n + 1):
            for d in proper_divisors(m):
                result.symmetric_difference_update(c_squareclass(d))
        return frozenset(result)

    def nonsplit_places(a, b):
        result = []
        for p in a | b | {2}:
            alpha, beta = int(p in a), int(p in b)
            u = v = 1
            modulus = 8 if p == 2 else p
            for q in a:
                if q != p:
                    u = u * q % modulus
            for q in b:
                if q != p:
                    v = v * q % modulus
            if p == 2:
                bit = (
                    ((u - 1) // 2) * ((v - 1) // 2)
                    + alpha * ((v * v - 1) // 8)
                    + beta * ((u * u - 1) // 8)
                ) % 2
            else:
                bit = (
                    alpha * beta * ((p - 1) // 2)
                    + beta * (pow(u, (p - 1) // 2, p) == p - 1)
                    + alpha * (pow(v, (p - 1) // 2, p) == p - 1)
                ) % 2
            if bit:
                result.append(p)
        # Both arguments are positive, so the real place splits.
        assert len(result) % 2 == 0, (a, b, result)
        return sorted(result)

    full_checks = []
    for n in candidates:
        s = c_squareclass(n) ^ squareclass(n)
        symbols = {str(b): nonsplit_places(s, squareclass(b)) for b in (n - 1, n, n + 1)}
        # Independently reconstruct the sieve's local representation.
        reconstructed = 0
        for p in s:
            reconstructed ^= prime_mask(p)
        assert reconstructed == denominator[n - 1] ^ denominator[n + 1]
        full_checks.append({"n": n, "S_squareclass_primes": sorted(s), "nonsplit_places": symbols})
    return {
        "limit": limit,
        "filter_places": places,
        "local_candidate_count": len(candidates),
        "local_candidates": candidates,
        "triple_split_counterexamples": [x for x in full_checks if not any(x["nonsplit_places"].values())],
        "full_checks": full_checks,
        "seconds": perf_counter() - started,
        "warning": "Finite falsification attempt only; no proof of a universal Hilbert obstruction or A277439.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=1_000_000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = probe(args.limit)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("local_candidates", "full_checks")}))
