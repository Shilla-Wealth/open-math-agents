"""Exact audits of isolated/compatible kernel families, not an interval scan.

The canonical scalar recursion enumerates literal proper divisors. A separate
whole-Laurent-polynomial construction supplies kernel coefficients. No earlier
probe or evaluator is imported.
"""

from functools import cache
from math import gcd, isqrt
from pathlib import Path
import json


@cache
def divisors(n):
    out = []
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            out.append(d)
            if d*d != n:
                out.append(n//d)
    return tuple(sorted(out))


def prime(n):
    return n >= 2 and divisors(n) == (1,n)


def factor_list(n):
    out = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def vp(n,p):
    out = 0
    while n and n % p == 0:
        out += 1
        n //= p
    return out


@cache
def canonical(n,p):
    if n < 2:
        return 0
    result = vp(n,p)
    for neighbor in (n-1,n+1):
        for d in divisors(neighbor):
            if 1 < d < neighbor:
                result -= canonical(d,p)
    return result


@cache
def polynomial(a):
    out = {0:1}
    for q in divisors(a):
        if q <= 1:
            continue
        for b, value in polynomial(a//q).items():
            for epsilon in (-1,1):
                offset = q*b+epsilon
                out[offset] = out.get(offset,0)-value
    return {b:v for b,v in out.items() if v}


def C(a,b):
    return polynomial(a).get(b,0)


def support_endpoint(a):
    factors = sorted(factor_list(a), reverse=True)
    if not factors:
        return 0
    out, prefix = 1,1
    for p in factors[:-1]:
        prefix *= p
        out += prefix
    return out


def family_row(a,q,b,epsilon,p,label):
    assert a % 2 == 0 and b % 2 and abs(b) < a
    assert prime(q) and prime(p)
    A,B = q*a,q*b+epsilon
    n = A*p+B
    value = canonical(n,p)
    three = [C(A-1,B+p),C(A,B),C(A+1,B-p)]
    if p > A:
        assert n < p*p and n % p
        assert value == sum(three)
    core = p >= A+abs(B+1)
    support = p > A and p >= A//2+max(-B,B+1)
    if core or support:
        assert value == C(A,B)
    if C(A,B) == -C(a,b) and C(a,b) > 0 and p>A:
        assert value <= -C(a,b)
    return dict(label=label,a=a,q=q,b=b,epsilon=epsilon,p=p,A=A,B=B,n=n,
                central_child_coefficient=C(a,b),root_coefficients=three,
                canonical_valuation=value,strict_band_threshold=A+abs(B+1),
                strict_bound_holds=core,support_bound_holds=support)


def main():
    dyadic_count = 0
    for s in range(1,6):
        a = 2**s
        for q in (3,5,7,11):
            for b in range(-a+1,a,2):
                for epsilon in (-1,1):
                    assert C(q*a,q*b+epsilon) == -C(a,b)
                    dyadic_count += 1
    extension_count = 0
    for q,a in ((3,6),(3,12),(3,18),(3,36),(3,54),(3,108),
                (5,10),(5,20),(5,50),(5,100)):
        for b in range(-a+1,a,2):
            if gcd(a,b) != 1:
                continue
            for epsilon in (-1,1):
                assert C(q*a,q*b+epsilon) == -C(a,b)
                extension_count += 1
    general_identity_count = 0
    for a in range(2,25,2):
        for q in (3,5,7):
            for b in range(-a+1,a,2):
                if gcd(a,b) != 1:
                    continue
                for epsilon in (-1,1):
                    residual = sum(C(q*a//h,(q*b+2*epsilon)//h)
                                   for h in divisors(gcd(a,q*b+2*epsilon)) if h>1)
                    assert C(q*a,q*b+epsilon) == -C(a,b)-residual
                    general_identity_count += 1
    cases = [
        (2,3,1,1,11,'positive-offset strict threshold equality'),
        (2,3,-1,1,7,'negative-offset strict threshold equality'),
        (4,3,3,1,23,'positive endpoint at strict threshold'),
        (4,3,-3,1,19,'negative endpoint at strict threshold'),
        (8,3,7,1,37,'weaker support bound; strict uniqueness fails'),
        (8,3,-7,1,37,'negative weaker support bound'),
        (4,7,-3,-1,29,'positive child coefficient with reinforcing alias'),
        (8,3,7,-1,61,'actual H2 root 1484'),
        (8,3,7,1,61,'actual H2 root 1486'),
        (4,3,3,1,29,'actual H2 nonintegral root 358'),
        (6,3,1,1,23,'coprime prime-power extension'),
        (6,3,5,1,37,'extension does not inherit dyadic endpoint'),
        (12,5,1,1,67,'actual maximum with general smooth coefficient'),
        (32,7,25,-1,227,'nonzero child coefficient can cancel below isolation'),
    ]
    case_rows = [family_row(*args) for args in cases]
    assert [r['canonical_valuation'] for r in case_rows] == [
        1,1,-1,-1,1,1,-2,1,1,-1,2,0,3,0]
    endpoint_rows = []
    for A in (4,12,16,20,28,36,44,48,52,60,64,68,80,84,100,112,144,180,196):
        s,u = vp(A,2),A//(2**vp(A,2))
        assert s>0 and s%2==0
        H = support_endpoint(A)
        lam = (-1)**len(factor_list(A))
        p = A+1
        while not prime(p):
            p += 1
        offsets = {H,-H}
        if u>1:
            offsets.update((H-2,-H+2))
        for B in sorted(offsets):
            n = A*p+B
            value = canonical(n,p)
            three = [C(A-1,B+p),C(A,B),C(A+1,B-p)]
            assert n<p*p and n%p and value==sum(three)
            assert lam*C(A,B)>=1 and lam*value>=1
            endpoint_rows.append(dict(A=A,s=s,u=u,H=H,p=p,B=B,n=n,
                                      liouville=lam,kernel_terms=three,valuation=value))
    assert canonical(95,11)==0 and C(8,7)==-1 and C(9,-4)==1
    h2_rows = []
    for n,maximum in ((1484,495),(1486,495),(358,119),(4026,805)):
        children = [d for m in (n-1,n+1) for d in divisors(m) if 1<d<m]
        assert max(children)==maximum
        factors = {str(m):factor_list(m) for m in (n-1,n+1)}
        assert all(p*p<n+1 for m in (n-1,n+1) if not prime(m) for p in factor_list(m))
        h2_rows.append(dict(n=n,maximum_child=maximum,neighbor_factors=factors))
    result = dict(
        status='All exact checks passed; written infinite deductions, no new Lean theorem or interval scan.',
        dyadic_kernel_comparisons=dyadic_count,
        prime_power_extension_comparisons=extension_count,
        general_primitive_identity_comparisons=general_identity_count,
        scalar_boundary_cases=case_rows,endpoint_cases=endpoint_rows,
        endpoint_scalar_comparisons=len(endpoint_rows),actual_H2_cases=h2_rows,
        odd_two_adic_exponent_failure=dict(A=8,H=7,p=11,n=95,kernel_terms=[-1,1],valuation=0),
        scalar_recursion_states=canonical.cache_info().currsize,
        reproduction='python research/oeis-2026-12-01/a277439/max_band_rigidity_track/verify_max_band.py',
    )
    Path(__file__).with_name('max_band_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('scalar_boundary_cases','endpoint_cases')},indent=2))


if __name__ == '__main__':
    main()
