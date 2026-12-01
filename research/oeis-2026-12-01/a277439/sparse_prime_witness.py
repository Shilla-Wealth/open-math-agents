"""Exact single-prime obstruction search with proved support pruning.

This is a finite evaluator, not a proof of the universal conjecture. A zero
at a chosen prime does not establish equality. All input arithmetic is exact.
The pruning is the support lemma proved in LargePrime.lean.
"""
from functools import lru_cache
from math import prod
from pathlib import Path
import json, sys, time
from sympy import factorint, isprime


@lru_cache(None)
def factors(n):
    fs = tuple((int(p), int(e)) for p, e in factorint(n).items())
    assert n > 0 and prod(p**e for p, e in fs) == n
    assert all(isprime(p) and e > 0 for p, e in fs)
    return fs


@lru_cache(None)
def proper_divisors(n):
    ds = [1]
    for p, e in factors(n):
        old = ds[:]
        power = 1
        for _ in range(e):
            power *= p
            ds.extend(d * power for d in old)
    return tuple(sorted(d for d in ds if 1 < d < n))


def vp(n, p):
    ans = 0
    while n and n % p == 0:
        ans += 1
        n //= p
    return ans


def candidates(n, depth=2, breadth=4):
    """Collect primes at actual denominator dependency sources.

    Candidate generation is deliberately incomplete; failure to find a
    witness is never reported as a counterexample.
    """
    ps = set()
    frontier = {n}
    for _ in range(depth):
        next_frontier = set()
        for x in sorted(frontier):
            for m in (x - 1, x + 1):
                if m < 4:
                    continue
                fs = factors(m)
                if len(fs) == 1 and fs[0][1] == 1:
                    continue  # D(prime)=1: no dependency source here.
                ps.update(p for p, _ in fs)
                next_frontier.update(proper_divisors(m)[-breadth:])
        frontier = next_frontier
    return sorted(ps, reverse=True)


def evaluate(n, p):
    assert n >= 3 and isprime(p)
    expanded = {}
    pruned = 0

    @lru_cache(None)
    def value(x):
        nonlocal pruned
        if x < p:
            pruned += 1
            return 0
        # Existence of a positive a with a(p-1)<x<a(p+1).
        lo = x // (p + 1) + 1
        hi = (x - 1) // (p - 1)
        if lo > hi:
            pruned += 1
            return 0
        if x + 1 < 2 * p:
            return vp(x, p)
        left = tuple(d for d in proper_divisors(x - 1) if d >= p)
        right = tuple(d for d in proper_divisors(x + 1) if d >= p)
        ls = sum(value(d) for d in left)
        rs = sum(value(d) for d in right)
        ans = vp(x, p) - ls - rs
        expanded[x] = dict(value=ans, numerator=vp(x, p), left=ls, right=rs,
                           left_factorization=factors(x-1),
                           right_factorization=factors(x+1),
                           left_children=[[d,value(d)] for d in left],
                           right_children=[[d,value(d)] for d in right])
        return ans

    e = value(n)
    s = vp(n, p) - e
    return dict(n=n, p=p, e=e, denominator_valuation=s,
                nonzero_witness=bool(s), expanded_nodes=len(expanded),
                support_pruned_nodes=pruned, cached_values=value.cache_info().currsize,
                expanded_values=expanded)


def main():
    for arg in sys.argv[1:]:
        n = int(arg)
        assert 3 <= n < 2**64
        start = time.monotonic()
        ps = candidates(n)
        trials = []
        result = None
        for p in ps:
            result = evaluate(n, p)
            trials.append([p, result['denominator_valuation']])
            if result['nonzero_witness']:
                break
        if result is None:
            result = dict(n=n, nonzero_witness=False)
        result.update(candidate_primes=ps, trials=trials,
                      status='excluded' if result['nonzero_witness'] else 'no-witness-found',
                      seconds=time.monotonic()-start)
        print(json.dumps(result), flush=True)


if __name__ == '__main__':
    main()
