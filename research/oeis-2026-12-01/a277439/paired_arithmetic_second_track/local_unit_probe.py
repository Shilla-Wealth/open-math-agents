"""Exact local-unit audit at the six already saved own-coordinate zeros.

No new interval or parameter scan.  For each prime r, the recurrence keeps
both the exact integer valuation and its normalized nonzero residue mod r.
Only elementary trial factorization and modular arithmetic are used.
"""

from functools import cache
from math import isqrt, prod
from pathlib import Path
import argparse
import json


CASES = ((2657,163),(34457,587),(341141,1847),(373649,1933),
         (3847721,6203),(8691833,9323))


@cache
def factor(n):
    assert n >= 1
    rows = []
    q = 2
    while q*q <= n:
        if n % q == 0:
            a = 0
            while n % q == 0:
                n //= q
                a += 1
            rows.append((q,a))
        q = 3 if q == 2 else q+2
    if n > 1:
        rows.append((n,1))
    return tuple(rows)


@cache
def proper(n):
    ds = [1]
    for q,a in factor(n):
        ds = [d*q**e for d in ds for e in range(a+1)]
    return tuple(sorted(d for d in ds if 1 < d < n))


def evaluator(r):
    assert factor(r) == ((r,1),)

    @cache
    def c(n):
        assert n >= 1
        v, unit = 0, n
        while unit % r == 0:
            v += 1
            unit //= r
        unit %= r
        for m in (n-1,n+1):
            if m < 1:
                continue
            for d in proper(m):
                if d >= n:
                    # The n=1 boundary has no legitimate smaller child.
                    continue
                w, a = c(d)
                v -= w
                unit = unit*pow(a,-1,r) % r
        return v, unit

    return c


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cases', type=int, default=len(CASES), choices=range(1,len(CASES)+1))
    ap.add_argument('--output', type=Path, default=Path(__file__).with_name('local_unit_probe_results.json'))
    args = ap.parse_args()
    rows = []
    for p,q in CASES[:args.cases]:
        assert factor(p) == ((p,1),) and factor(q) == ((q,1),)
        assert p > q and q*q == 10*p-1
        ds = (q,p,q*q,p*q)
        rr = {'p':p,'q':q,'m':p*q*q,'proper_divisors':list(ds),'local':[]}
        for r in (p,q):
            ev = evaluator(r)
            terms = [ev(d) for d in ds]
            v = sum(t[0] for t in terms)
            u = prod(t[1] for t in terms) % r
            chi = pow(u,(r-1)//2,r)
            assert v == 0 and chi in (1,r-1)
            rr['local'].append({'prime':r,'valuation':v,'unit_residue':u,
                'quadratic_character':1 if chi == 1 else -1,
                'term_values':[[d,*z] for d,z in zip(ds,terms)],
                'recurrence_indices':ev.cache_info().currsize})
        rows.append(rr)
        print(json.dumps(rr),flush=True)
    result = {'status':'Exact local-unit computations only; A277439 remains open.',
              'scope':'Initial specified cases from the six previously saved own-coordinate zeros; no new scan.',
              'case_count':len(rows),'cases':rows,'trial_factorizations':factor.cache_info().currsize}
    args.output.write_text(json.dumps(result,indent=2)+'\n')


if __name__ == '__main__':
    main()
