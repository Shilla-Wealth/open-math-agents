#!/usr/bin/env python3
"""Independent exact H2 height-failure audit.

No H/t scalar evaluator is imported. Canonical integer prime-exponent
columns are reduced by descending odd-prime-column elimination. Each
full original product is independently reconstructed with Fraction.
"""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import isqrt,prod
from pathlib import Path
import json
import sys

sys.set_int_max_str_digits(0)

@cache
def factor(n):
    assert n>=1
    original=n;fs={};p=2
    while p*p<=n:
        while n%p==0:
            fs[p]=fs.get(p,0)+1;n//=p
        p=3 if p==2 else p+2
    if n>1:fs[n]=fs.get(n,0)+1
    assert prod(p**e for p,e in fs.items())==original
    return fs

@cache
def proper(n):
    ds=[]
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            ds.append(d)
            if d*d!=n:ds.append(n//d)
    return tuple(sorted(ds))

@cache
def vector(n):
    v=defaultdict(int,factor(n))
    for d in proper(n-1)+proper(n+1):
        for p,e in vector(d).items():v[p]-=e
    return {p:e for p,e in v.items() if e}

@cache
def literal(n):
    return Fraction(n)/prod(literal(d) for d in proper(n-1)+proper(n+1))

def product_vector(indices):
    v=defaultdict(int)
    for d in indices:
        for p,e in vector(d).items():v[p]+=e
    return {p:e for p,e in v.items() if e}

def normal_form(v):
    v=defaultdict(int,v);beta={}
    while True:
        candidates=[p for p,e in v.items() if p>2 and e]
        if not candidates:break
        p=max(candidates);e=v[p];beta[p]=e
        assert vector(p).get(p)==1
        assert all(q<=p for q in vector(p))
        for q,k in vector(p).items():v[q]-=e*k
    return v.get(2,0),beta

def audit(n,expected):
    assert n>2 and n%2
    fs=[factor(n-1),factor(n+1)]
    assert all(p*p<n+1 for F in fs for p in F)
    branches=[proper(n-1),proper(n+1)]
    vals=[product_vector(ds) for ds in branches]
    heights=[normal_form(v)[0] for v in vals]
    combined=product_vector(branches[0]+branches[1])
    total,beta=normal_form(combined)
    assert total==sum(heights)==expected
    rational=prod(literal(d) for d in branches[0]+branches[1])
    reconstructed=prod(Fraction(p)**e for p,e in combined.items())
    assert rational==reconstructed
    basis_reconstructed=Fraction(2)**total
    for p,e in beta.items():basis_reconstructed*=literal(p)**e
    assert basis_reconstructed==rational
    return {'n':n,'H2':True,'neighbor_factors':fs,'T_D_pair':heights,
            'T_S':total,'ordinary_S2':combined.get(2,0),
            'ordinary_S3':combined.get(3,0),
            'ordinary_prime_vector':dict(sorted(combined.items())),
            'prime_basis_coefficients':dict(sorted(beta.items())),
            'literal_S_numerator':str(rational.numerator),
            'literal_S_denominator':str(rational.denominator),
            'literal_fraction_matches_both_reconstructions':True}

def main():
    cases=[audit(n,v) for n,v in ((99,6),(1405,-10),(243587,-912))]
    assert cases[2]['ordinary_S2']==0 and cases[2]['ordinary_S3']==1307
    result={'status':'Odd-H2 residual-height positivity is false.',
            'scope':'Three declared H2 roots. The positive control99 and the two negative witnesses1405,243587.',
            'methods':'Canonical integer vectors, odd-prime-column elimination, literal Fraction products, and basis-product reconstruction.',
            'full_conjecture_status':'Not refuted; all three products are nonunit.',
            'cases':cases,'canonical_vector_states':vector.cache_info().currsize,
            'literal_fraction_states':literal.cache_info().currsize,
            'all_assertions_passed':True}
    Path(__file__).with_name('height_failure_audit.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    print(json.dumps({'cases':[{k:r[k] for k in('n','T_D_pair','T_S','ordinary_S2','ordinary_S3')} for r in cases],
                      'canonical_vector_states':result['canonical_vector_states'],
                      'literal_fraction_states':result['literal_fraction_states'],
                      'all_assertions_passed':True},indent=2))

if __name__=='__main__':main()
