#!/usr/bin/env python3
"""Four predetermined tests of the odd-root residual-height candidate.

The two cubic roots are the earlier unevaluated embeddings of known bad
local terms. The power3^27 is the only H2 root among the four proposed
lifts3^9,3^18,3^27,3^36. This is not an interval scan.
"""
from array import array
from functools import cache
from math import isqrt, prod
from pathlib import Path
from time import perf_counter
import json

ROOTS = (3**9, 330*(2*330-3)**2-1,
         4340*(2*4340-3)**2-1, 3**27)
BOUND = isqrt(max(ROOTS)+1)
spf = array('I', range(BOUND+1))
for p in range(2, isqrt(BOUND)+1):
    if spf[p] == p:
        for m in range(p*p, BOUND+1, p):
            if spf[m] == m:
                spf[m] = p
primes = [p for p in range(2, BOUND+1) if spf[p] == p]


@cache
def factor(n):
    assert 1 <= n <= max(ROOTS)+1
    original = n
    out = []
    if n <= BOUND:
        while n > 1:
            p = int(spf[n]); e = 0
            while n % p == 0:
                n //= p; e += 1
            out.append((p, e))
    else:
        for p in primes:
            if p*p > n:
                break
            if n % p == 0:
                e = 0
                while n % p == 0:
                    n //= p; e += 1
                out.append((p, e))
        if n > 1:
            out.append((n, 1))
    assert prod(p**e for p,e in out) == original
    return tuple(out)


@cache
def proper(n):
    ds = [1]
    for p,e in factor(n):
        ds = [d*p**j for d in ds for j in range(e+1)]
    return tuple(sorted(d for d in ds if 1<d<n))


@cache
def U(n):
    return sum(t(d) for d in proper(n))


@cache
def H(p):
    assert factor(p) == ((p,1),)
    return 1 if p == 2 else U(p-1)+U(p+1)


@cache
def t(n):
    if n < 2:
        return 0
    fs = factor(n)
    if n != 2 and fs == ((n,1),):
        return 0
    return sum(e*H(p) for p,e in fs)-U(n-1)-U(n+1)


def main():
    rows=[]
    started=perf_counter()
    for n in ROOTS:
        fs=[factor(n-1),factor(n+1)]
        h2=all(p*p<n+1 for F in fs for p,e in F)
        pair=(U(n-1),U(n+1))
        row={'n':n,'neighbor_factors':fs,'H2':h2,
             'T_D_pair':pair,'T_S':sum(pair),
             'factor_states':factor.cache_info().currsize,
             'term_states':t.cache_info().currsize,
             'prime_weight_states':H.cache_info().currsize,
             'elapsed_seconds':perf_counter()-started}
        rows.append(row)
        print(json.dumps(row),flush=True)
        Path(__file__).with_name('height_probe_results.json').write_text(json.dumps({
            'status':'Targeted exact scalar computations; no uniform conclusion.',
            'declared_roots':ROOTS,'complete':len(rows)==len(ROOTS),
            'factorization_method':'Complete elementary prime sieve and trial factorization.',
            'prime_sieve_bound':BOUND,'cases':rows},indent=2)+'\n')
    assert rows[0]['T_S']==-1 and not rows[0]['H2']
    assert all(r['H2'] for r in rows[1:])


if __name__=='__main__':
    main()
