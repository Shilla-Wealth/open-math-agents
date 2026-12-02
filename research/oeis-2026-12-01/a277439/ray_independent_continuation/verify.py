#!/usr/bin/env python3
"""Independent exact audits of the ray review and companion-prime boundary.

No original ray evaluator or numerical primality oracle is imported.
The enormous H2 example uses a short exact global-kernel certificate,
not a full denominator expansion or an interval scan.
"""
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
cert_data = json.loads((HERE/'lucas_certificates.json').read_text())


@cache
def prime(n):
    assert type(n) is int and n >= 2
    if n <= cert_data['trial_division_leaf_bound']:
        assert all(n % q for q in range(2, isqrt(n)+1))
    else:
        row = cert_data['certificates'][str(n)]
        f = row['factors_n_minus_one']
        assert len({q for q, _ in f}) == len(f)
        assert all(type(q) is int and type(e) is int and e > 0 for q, e in f)
        assert prod(q**e for q, e in f) == n-1
        for q, _ in f:
            prime(q)
        a = row['base']
        assert 1 < a < n and pow(a, n-1, n) == 1
        assert all(gcd(pow(a, (n-1)//q, n)-1, n) == 1 for q, _ in f)
    return True


@cache
def divisors(n):
    assert n >= 1
    ds = []
    for k in range(1, isqrt(n)+1):
        if n % k == 0:
            ds.append(k)
            if k*k != n:
                ds.append(n//k)
    return tuple(sorted(ds))


@cache
def C(a, b):
    assert a >= 1
    if abs(b) >= a:
        return 0
    return int(b == 0)-sum(
        C(a//q, (b+sign)//q)
        for sign in (-1, 1)
        for q in divisors(gcd(a, b+sign)) if q > 1
    )


def source(n, Q):
    lo, hi = n//(Q+1)+1, (n-1)//(Q-1)
    rows = [(a, n-a*Q, C(a, n-a*Q)) for a in range(lo, hi+1)]
    return sum(value for _, _, value in rows), rows


@cache
def literal(n):
    if n <= 1:
        return Fraction(1)
    value = Fraction(n)
    for m in (n-1, n+1):
        for d in divisors(m):
            if 1 < d < m:
                value /= literal(d)
    return value


def vp_int(n, p):
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p; e += 1
    return e


def vp(value, p):
    return vp_int(value.numerator, p)-vp_int(value.denominator, p)


def odd_half_slope(L):
    assert L > 1 and L % 2
    u, e = L, 0
    while u % 3 == 0:
        u //= 3; e += 1
    return -1 if (e % 2 == 1 if u == 1 else e % 2 == 0) else 0


def main():
    for target in cert_data['targets']:
        prime(target)

    # Fixed central-boundary checks: values are independently evaluated
    # by the kernel recurrence, not imported from the original formula.
    cases = [(1,1,1,-1,-1), (1,1,1,1,0),
             (1,2,1,-1,1), (1,2,1,1,-1),
             (1,4,1,-1,-2), (1,4,1,1,0),
             (2,2,1,-1,0), (2,2,1,1,1),
             (2,4,1,-1,1), (2,4,1,1,0),
             (1,9,1,1,0), (1,15,1,-1,0),
             (1,27,-1,1,-1), (3,30,1,-1,0)]
    boundary_rows = []
    for s,L,sigma,epsilon,expected in cases:
        a = 2**s; A = L*a; B = L*sigma*(a-1)+epsilon
        value = -C(A,B)
        assert value == expected
        boundary_rows.append({'s':s,'L':L,'sigma':sigma,'epsilon':epsilon,
                              'F':value})
    eligible_zero = source(23,5)
    assert eligible_zero == (1, [(4,3,1),(5,-2,0)])

    # Literal rational audit of three prescribed repair configurations.
    repair_rows = []
    for p,L,sigma,j in ((19,9,1,1),(53,15,-1,1),(191,81,1,3)):
        prime(p)
        d = 2*p+sigma
        sigma_j = (-1)**j*sigma
        companion = (3**j*d-sigma_j)//2
        prime(companion)
        assert j % 2 and L % (3**j) == 0 and L//(3**j) > 1
        assert p > 2*L and companion > 2*(L//(3**j))
        assert odd_half_slope(L) == 0 and odd_half_slope(L//(3**j)) == -1
        for epsilon in (-1,1):
            n = L*d+epsilon
            S = Fraction(n)/literal(n)
            assert vp(S,p) == 0 and vp(S,companion) == -1
            assert n % p and n % companion and S != 1
            repair_rows.append({'n':n,'p':p,'L':L,'sigma':sigma,
                                'epsilon':epsilon,'step':j,
                                'companion_prime':companion,
                                'S_p':0,'S_companion':-1})

    # The four congruence classes cover every integer k; periodicity
    # modulo each fixed prime proves the infinite claim.
    covering = [(5,2,0),(13,3,1),(7,3,2),(73,6,3)]
    residue_p = 22216
    for r,period,residue in covering:
        prime(r)
        assert pow(9,period,r) == 1
        assert (3*(2*residue_p+1)*pow(9,residue,r)+1) % r == 0
    assert all(any(k % period == residue for _,period,residue in covering)
               for k in range(6))

    p,L = 9845446441,59049
    d = 2*p+1; m = L*d; n = m+1; opposite = n+1
    ell = 2981352650893
    assert p % 33215 == residue_p and p > 2*L
    assert L == 3**10 and d == 3**10*31**2*347
    assert m == 3**20*31**2*347
    prime(3); prime(31); prime(347); prime(opposite); prime(ell)
    assert all(r*r < n+1 for r in (3,31,347))
    assert opposite == 1162727533848269
    assert n == 1162727533848268
    assert n < p*p and n < ell*ell and n % p and n % ell
    p_value,p_rows = source(n,p)
    ell_value,ell_rows = source(n,ell)
    assert p_rows == [(2*L,L+1,0)] and p_value == 0
    assert ell_rows == [(390,-2,4)] and ell_value == 4
    assert C(390,-2) == -C(130,-1) == 4
    assert m//3 == 130*ell-1
    actual_chain = []
    for j in (1,3,5,7,9):
        k = (j-1)//2
        q = (3**j*d+1)//2
        divisor = next(r for r,period,residue in covering if k % period == residue)
        assert q > divisor and q % divisor == 0
        assert m % (3**j*d) == 0 and 1 < 3**j*d < m
        actual_chain.append({'step':j,'half_index':q,'proper_factor':divisor})

    out = {'status':'Independent ray boundary checks and companion-prime theorem audits pass.',
           'unrestricted_conjecture':'open',
           'scope':'Declared boundary cases, six literal root checks, a fixed covering-system proof, and one short exact H2 certificate. No interval scan.',
           'boundary_cases':boundary_rows,
           'eligible_but_zero_adjacent_alias':{'n':23,'p':5,'rows':eligible_zero[1]},
           'companion_repairs':repair_rows,
           'covering_system':covering,'p_residue':residue_p,'p_modulus':33215,
           'h2_all_companions_composite':{'n':n,'p':p,'L':L,'d':d,
             'composite_neighbor_factors':[[3,20],[31,2],[347,1]],
             'prime_opposite':opposite,'complete_p_aliases':p_rows,
             'witness_prime':ell,'complete_witness_aliases':ell_rows,
             'S_witness_valuation':-4,'actual_odd_chain':actual_chain},
           'lucas_targets_verified':cert_data['targets'],
           'all_assertions_passed':True}
    (HERE/'checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'all_assertions_passed':True,'literal_root_checks':len(repair_rows),
                      'h2_counterexample_to_prime_availability':n,
                      'nonunit_witness_prime':ell,'S_witness_valuation':-4},indent=2))


if __name__ == '__main__':
    main()
