#!/usr/bin/env python3
"""Independent scalar/basis audit of the coordinator's three fixed height cases."""
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import prod
from pathlib import Path
import json
import sys

sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent/'odd_height_h2_continuation'


@cache
def factor(n):
    fs=[];rest=n;p=2
    while p*p<=rest:
        e=0
        while rest%p==0:
            rest//=p;e+=1
        if e:fs.append((p,e))
        p=3 if p==2 else p+2
    if rest>1:fs.append((rest,1))
    assert prod(p**e for p,e in fs)==n
    return tuple(fs)


@cache
def proper(n):
    result=[1]
    for p,e in factor(n):
        result=[d*p**k for d in result for k in range(e+1)]
    return tuple(sorted(d for d in result if 1<d<n))


@cache
def children(n):
    return proper(n-1)+proper(n+1)


@cache
def height(n):
    if n==2:return 1
    fs=factor(n)
    if fs==((n,1),):return 0
    return sum(e*source_height(p) for p,e in fs)-sum(height(d) for d in children(n))


@cache
def source_height(p):
    if p==2:return 1
    assert factor(p)==((p,1),)
    return sum(height(d) for d in children(p))


@cache
def literal(n):
    return Fraction(n)/prod(literal(d) for d in children(n))


def main():
    raw=(SOURCE/'height_failure_audit.json').read_bytes()
    saved=json.loads(raw)
    rows=[]
    for row in saved['cases']:
        n=row['n']
        assert n in (99,1405,243587)
        fs=[factor(n-1),factor(n+1)]
        assert all(p*p<n+1 for f in fs for p,e in f)
        ds=[proper(n-1),proper(n+1)]
        H=[sum(height(d) for d in branch) for branch in ds]
        assert H==row['T_D_pair'] and sum(H)==row['T_S']
        S=prod(literal(d) for branch in ds for d in branch)
        assert S==Fraction(int(row['literal_S_numerator']),int(row['literal_S_denominator']))
        ordinary=prod(Fraction(int(p))**e for p,e in row['ordinary_prime_vector'].items())
        assert ordinary==S
        basis=Fraction(2)**sum(H)
        for p,e in row['prime_basis_coefficients'].items():
            assert factor(int(p))==((int(p),1),)
            basis*=literal(int(p))**e
        assert basis==S
        assert S!=1
        rows.append({'n':n,'H2':True,'T_D_pair':H,'T_S':sum(H),
                     'ordinary_S2':row['ordinary_S2'],'ordinary_S3':row['ordinary_S3'],
                     'independent_scalar_height_matches':True,
                     'independent_fraction_matches':True,
                     'both_saved_coordinate_reconstructions_match':True})
    assert len(rows)==3
    assert next(r for r in rows if r['n']==1405)['T_S']==-10
    big=next(r for r in rows if r['n']==243587)
    assert big['T_D_pair']==[-910,-2] and big['T_S']==-912
    assert big['ordinary_S2']==0 and big['ordinary_S3']==1307
    result={'status':'Independent review confirms both odd-H2 residual-height failures.',
            'root_verifier_sha256':sha256((SOURCE/'verify_height_failure.py').read_bytes()).hexdigest(),
            'root_audit_sha256':sha256(raw).hexdigest(),'cases':rows,
            'height_states':height.cache_info().currsize,
            'literal_states':literal.cache_info().currsize,
            'all_assertions_passed':True}
    (HERE/'height_review_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
