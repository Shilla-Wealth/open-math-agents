#!/usr/bin/env python3
"""Exact fixed audits for a fourth-power basis cancellation and prime cuts.

The two basis algorithms are recursive source substitution and descending
composite rewriting. They share only elementary factor/divisor data.
No original-conjecture interval is scanned.
"""
from collections import defaultdict
from functools import cache
from heapq import heappop, heappush
from math import isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
P = 269
MAX_FACTOR_INPUT = P**4+2
BOUND = isqrt(MAX_FACTOR_INPUT)
sieve = bytearray(b'\x01') * (BOUND+1)
sieve[:2] = b'\x00\x00'
for d in range(2, isqrt(BOUND)+1):
    if sieve[d]:
        sieve[d*d:BOUND+1:d] = b'\x00' * ((BOUND-d*d)//d+1)
primes = tuple(d for d in range(2, BOUND+1) if sieve[d])


@cache
def factor(n):
    assert 1 <= n <= MAX_FACTOR_INPUT
    initial = n
    out = []
    for p in primes:
        if p*p > n:
            break
        exponent = 0
        while n % p == 0:
            n //= p; exponent += 1
        if exponent:
            out.append((p, exponent))
    if n > 1:
        out.append((n, 1))
    assert prod(p**e for p, e in out) == initial
    return tuple(out)


def prime(n):
    return n > 1 and factor(n) == ((n, 1),)


@cache
def proper(n):
    ds = [1]
    for p, exponent in factor(n):
        ds = [d*p**j for d in ds for j in range(exponent+1)]
    return tuple(sorted(d for d in ds if 1 < d < n))


@cache
def children(n):
    return proper(n-1)+proper(n+1) if n >= 2 else ()


def coordinate(target):
    @cache
    def source(q):
        if q == 2 or q < target:
            return 0
        assert prime(q)
        return int(q == target) + sum(value(d) for d in children(q))

    @cache
    def value(n):
        if n < target:
            return 0
        fs = factor(n)
        if fs == ((n, 1),):
            return int(n == target)
        return sum(e*source(q) for q, e in fs) - sum(value(d) for d in children(n))
    return value, source


def descending_basis(indices):
    """Full basis coefficients without calling coordinate/source/value.

    An odd prime-index c(q) is a terminal generator. A composite source
    prime q is replaced by c(q) and all children of q. Every rewrite
    index is smaller, so the maximum heap implements exact elimination.
    """
    weights = defaultdict(int)
    heap = []
    scheduled = set()
    terminal = defaultdict(int)
    expanded = 0
    edges = 0

    def add(n, weight):
        if n < 2 or not weight:
            return
        weights[n] += weight
        if n not in scheduled:
            heappush(heap, -n); scheduled.add(n)

    for n in indices:
        add(n, 1)
    while heap:
        n = -heappop(heap)
        weight = weights[n]
        if not weight:
            continue
        fs = factor(n)
        if fs == ((n, 1),):
            terminal[n] += weight
            continue
        expanded += 1
        for q, exponent in fs:
            assert q < n
            add(q, weight*exponent)
            for d in children(q):
                assert d < n
                add(d, weight*exponent); edges += 1
        for d in children(n):
            assert d < n
            add(d, -weight); edges += 1
    return dict(sorted((p, e) for p, e in terminal.items() if e)), expanded, edges


def ordinary_coordinate(target):
    @cache
    def value(n):
        if n < target:
            return 0
        return dict(factor(n)).get(target, 0)-sum(value(d) for d in children(n))
    return value


def main():
    assert prime(P)
    b, h = coordinate(P)
    terms = [b(P**j) for j in (1,2,3)]
    assert terms == [1,2,-3]
    individual = []
    for j in (1,2,3):
        basis, nodes, edges = descending_basis([P**j])
        assert basis.get(P,0) == terms[j-1]
        individual.append({'index':P**j,'target_coefficient':basis.get(P,0),
                           'scalar_T':basis.get(2,0),'rewrite_nodes':nodes,
                           'rewrite_edge_occurrences':edges})
    basis, nodes, edges = descending_basis([P,P**2,P**3])
    assert basis.get(P,0) == sum(terms) == 0
    side_rows = []
    for R in (P**3-1,P**3+1):
        nonzero = [[d,b(d)] for d in proper(R) if b(d)]
        independently, _, _ = descending_basis(proper(R))
        total = sum(v for d,v in nonzero)
        assert independently.get(P,0) == total
        side_rows.append({'index':R,'factors':factor(R),
                          'nonzero_child_rows':nonzero,'coefficient':total})
    assert [r['coefficient'] for r in side_rows] == [17,-11]
    assert all(q*q<P**3+1 for R in (P**3-1,P**3+1) for q,e in factor(R))

    m = P**4
    lower, upper = factor(m-2),factor(m+2)
    assert lower == ((71,1),(73748089,1))
    assert upper == ((3,1),(11,1),(158670131,1))
    n = m-1
    assert 73748089 > P**3 and 73748089**2 > n+1
    # Every other child is below the witness prime; its own c-column has
    # ordinary valuation one. No huge rational expansion is required.
    all_children = sorted(proper(n-1)+proper(n+1))
    assert all_children == [71,P,P**2,P**3,73748089]
    assert [b(d) for d in all_children] == [0,1,2,-3,0]
    ordinary = ordinary_coordinate(P)
    ordinary_rows = [ordinary(P**j) for j in (1,2,3)]

    offset_cases = []
    for r in (3,5,7,11,13):
        value,_ = coordinate(r)
        for a in range(1,r):
            for sign in (-1,1):
                x = a*r+sign
                got = value(x)
                if a == 1 or prime(x):
                    expected = 0
                else:
                    tau = prod(e+1 for q,e in factor(a))
                    expected = -(tau-1)-(value((a//2)*r+sign) if a%2 == 0 else 0)
                    assert -(tau-1) <= got <= -1
                assert got == expected
                offset_cases.append({'r':r,'a':a,'sign':sign,'index':x,
                                     'prime_stop':prime(x),'coordinate':got})

    inherited = []
    for q,r in ((3,13),(5,31),(7,43),(11,37),(17,307),(31,331)):
        assert prime(q) and prime(r) and r>q+2 and r*r >= q**3+1
        assert (q**3-1)%r==0 or (q**3+1)%r==0
        value,_ = coordinate(r)
        vals = [value(q**j) for j in (1,2,3)]
        assert vals[0] == vals[1] == 0 and vals[2]<0
        for sign in (-1,1):
            opposite = q**4+2*sign
            fs = factor(opposite)
            if sum(e for p,e in fs) <= 2:
                total = sum(value(d) for d in proper(q**4)+proper(opposite))
                assert total == sum(vals)<0
                inherited.append({'q':q,'r':r,'root':q**4+sign,
                                  'opposite_factors':fs,'branch_coefficients':vals,
                                  'full_S_coordinate':total})

    # Fixed examples chosen for the two exceptional equalities, prime
    # stops, and ordinary interior cases. This is not a prefix scan.
    size_parameters = ((3,5),(3,7),(5,7),(5,13),(5,17),(7,13),
                       (7,17),(11,31),(11,61),(13,43),(17,73))
    size_rows = []
    for q,p in size_parameters:
        assert prime(q) and prime(p) and q < p and q*q < 4*p
        value,_ = coordinate(p)
        correction = (-int(q*q == 2*p-1)
                      + int(q*q == 4*p-3 and not prime(2*p-1)))
        assert value(q*q) == correction
        assert value(p*q) == 1
        branch = sum(value(d) for d in proper(p*q*q))
        independent,_,_ = descending_basis(proper(p*q*q))
        assert branch == independent.get(p,0) == 2+correction
        assert branch in (1,2,3)
        roots = []
        for sign in (-1,1):
            opposite = p*q*q+2*sign
            fs = factor(opposite)
            if sum(e for _,e in fs) <= 2:
                total = branch+sum(value(d) for d in proper(opposite))
                assert total == branch
                roots.append({'root':p*q*q+sign, 'opposite_factors':fs,
                              'full_S_coordinate':total})
        size_rows.append({'q':q,'p':p,'q_square_coefficient':correction,
                          'D_pq_squared_coefficient':branch,
                          'prime_stop_at_2p_minus_1':prime(2*p-1),
                          'eligible_fixed_root_examples':roots})

    # Three fixed tests of the sharpened proof: beyond the earlier 4p
    # range, the possible positive-child boundary, and the known zero
    # exactly at the strict 10p-1 endpoint. No scan is added.
    sharp_rows = []
    for q,p,expected in ((11,13,3),(23,67,1),(13,17,0)):
        assert prime(q) and prime(p) and q < p
        value,_ = coordinate(p)
        branch = sum(value(d) for d in proper(p*q*q))
        independent,_,_ = descending_basis(proper(p*q*q))
        assert branch == independent.get(p,0) == expected
        if q*q < 10*p-1:
            assert value(q*q) >= -1 and branch >= 1
        else:
            assert q*q == 10*p-1 and branch == 0
        sharp_rows.append({'q':q,'p':p,'q_square':q*q,
                           'strict_cutoff':10*p-1,
                           'q_square_coefficient':value(q*q),
                           'D_pq_squared_coefficient':branch})

    result = {'status':'The mixed branch q^2<10p-1 is excluded; fourth-power own-basis nonvanishing is false at p=269; original conjecture remains open.',
              'p':P,'D_fourth_target_coefficient':0,'terms':terms,
              'independent_individual_rewrites':individual,
              'full_D_basis':basis,'D_scalar_T':basis.get(2,0),
              'full_rewrite_nodes':nodes,'full_rewrite_edge_occurrences':edges,
              'cubic_neighbor_rows':side_rows,
              'ordinary_p_valuation_rows':ordinary_rows,
              'ordinary_p_D_valuation':sum(ordinary_rows),
              'actual_semiprime_opposite_root':n,'actual_children':all_children,
              'opposite_factors':{'lower':lower,'upper':upper},
              'H1_witness':{'prime':73748089,'S_valuation':1,'proof':'The only selected index at or above this prime is that prime itself.'},
              'near_multiple_offset_cases':offset_cases,
              'conditional_inheritance_cases':inherited,
              'mixed_size_parameters':size_parameters,
              'mixed_size_checks':size_rows,
              'sharp_size_boundary_checks':sharp_rows,
              'factorization_limit':MAX_FACTOR_INPUT,'sieve_bound':BOUND,
              'all_checks_passed':True}
    (HERE/'minimal_support_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'p':P,'basis_terms':terms,'F':sum(terms),'D_T':basis.get(2,0),
                      'ordinary_p_D_valuation':sum(ordinary_rows),
                      'offset_cases':len(offset_cases),'inheritance_cases':len(inherited),
                      'mixed_size_cases':len(size_rows),
                      'sharp_size_boundary_cases':len(sharp_rows),
                      'all_checks_passed':True},indent=2))


if __name__ == '__main__':
    main()
