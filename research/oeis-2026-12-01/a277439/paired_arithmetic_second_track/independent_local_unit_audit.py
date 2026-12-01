"""Independent exact audit by signed source propagation, not unit recursion.

No imports from local_unit_probe.  The graph is built with direct paired
trial divisors; weights are propagated down in descending index order.
It also computes the small prime-power witness with literal Fraction.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
import json


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


@cache
def proper_trial(n):
    ans=set()
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            ans.add(d)
            ans.add(n//d)
    return sorted(ans)


@cache
def children(n):
    return proper_trial(n-1)+proper_trial(n+1)


def source_weights(roots):
    todo=list(roots)
    seen=set()
    while todo:
        n=todo.pop()
        if n in seen:
            continue
        seen.add(n)
        todo.extend(children(n))
    w=defaultdict(int)
    for n in roots:
        w[n]+=1
    for n in sorted(seen,reverse=True):
        for d in children(n):
            assert 1<d<n
            w[d]-=w[n]
    return [(n,w[n]) for n in sorted(seen) if w[n]],len(seen)


def unit_from_sources(weights,p):
    assert prime(p)
    valuation=0
    unit=1
    for n,w in weights:
        exponent=0
        while n%p==0:
            n//=p
            exponent+=1
        valuation+=w*exponent
        unit=unit*pow(n,w,p)%p
    return valuation,unit


def localize(x,primes):
    a,b=x.numerator,x.denominator
    for r in primes:
        while a%r==0:
            a//=r
        while b%r==0:
            b//=r
    return Fraction(a,b)


@cache
def rational(n):
    # Independent literal recurrence; only used at the small roots <=343.
    return Fraction(n,1)/prod((rational(d) for d in children(n)),start=Fraction(1,1))


def main():
    result={'status':'Specified local-unit failures independently verified; A277439 remains open.',
            'scope':'Only m=7^4 and m=373649*1933^2; no parameter or interval scan.',
            'cases':[],'failures':[]}
    for p,q in ((7,None),(373649,1933)):
        if q is None:
            m=p**4
            roots=[p,p*p,p**3]
        else:
            assert prime(q) and p>q and q*q==10*p-1
            m=p*q*q
            roots=[q,p,q*q,p*q]
        assert prime(p)
        weights,count=source_weights(roots)
        payload=json.dumps(weights,separators=(',',':')).encode()
        row={'m':m,'roots':roots,'dependency_indices':count,
             'nonzero_source_weights':len(weights),'weights_sha256':sha256(payload).hexdigest(),
             'own_primes':[]}
        for r in ([p] if q is None else [p,q]):
            v,u=unit_from_sources(weights,r)
            assert v==0
            sqrt=next(a for a in range(1,r) if a*a%r==u)
            assert pow(u,(r-1)//2,r)==1 and sqrt%r
            row['own_primes'].append({'prime':r,'valuation':v,'unit':u,
                                     'square_root_mod_prime':sqrt,'quadratic_character':1})
        if q is None:
            D=prod((rational(n) for n in roots),start=Fraction(1,1))
            assert D==Fraction(477420775,926323347210346778591232)
            assert D.numerator%p*pow(D.denominator,-1,p)%p==row['own_primes'][0]['unit']
            assert prime(m-2) and p*p<m
            row.update({'literal_numerator':str(D.numerator),'literal_denominator':str(D.denominator),
                        'actual_H2_root':m-1,'opposite_prime':m-2,
                        'opposite_prime_unit':D.numerator%(m-2)*pow(D.denominator,-1,m-2)%(m-2)})
            assert pow(row['opposite_prime_unit'],(m-3)//2,m-2)==m-3
        else:
            assert [x['unit'] for x in row['own_primes']]==[50027,1634]
            assert m-2==(2*p-1)*(5*p+2)
            assert (m+2)%11==0
            row['both_adjacent_opposite_neighbors_composite']=True
        result['cases'].append(row)
    # Exact audit of the conditional correction at the saved own-zero root.
    roots=(7,49,343)
    R_primes=(7,2399)
    D=prod((rational(d) for d in roots),start=Fraction(1))
    correction=[localize(Fraction(d)/rational(d),R_primes) for d in roots]
    assert 1/prod(correction,start=Fraction(1))==D
    result['conditional_correction_check']={
        'n':2400,'R_primes':R_primes,
        'localized_child_S':[{'d':d,'numerator':str(x.numerator),'denominator':str(x.denominator)}
                             for d,x in zip(roots,correction)],
        'product_inverse_equals_S':True}
    # A direct child obstruction can disappear under the root's localization.
    n=58906
    primes=(3,5,7,11,17,58907)
    assert all(prime(r) for r in primes)
    assert n-1==3**2*5*7*11*17 and prime(n+1)
    assert max(r*r for r in primes[:-1])<n+1
    assert (n-1)%99==0 and 1<99<n-1
    S99=Fraction(99)/rational(99)
    assert S99==Fraction(6125,51) and S99!=1
    assert localize(S99,primes)==1
    result['erased_child_obstruction']={
        'n':n,'lower_neighbor_factorization':[[3,2],[5,1],[7,1],[11,1],[17,1]],
        'upper_neighbor_prime':n+1,'H2':True,'child':99,
        'S_child_numerator':6125,'S_child_denominator':51,
        'R_primes':primes,'localized_S_child':'1',
        'limitation':'The original root is not asserted to satisfy the zero-own-coordinate hypothesis.'}
    Path(__file__).with_name('independent_local_unit_audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
