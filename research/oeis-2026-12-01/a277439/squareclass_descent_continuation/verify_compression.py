#!/usr/bin/env python3
"""Exact checks of the squareclass source compression and commutator family.

Two recurrences share the elementary certified factor/divisor routines,
but the compressed evaluator never calls the canonical evaluator.
"""
from functools import cache
from fractions import Fraction
from collections import Counter
from math import comb, isqrt, prod
from pathlib import Path
import json

import frozen_span_probe as base


def zeta_source_direct(n):
    out=base.source(n)
    for d in base.proper(n):
        out^=base.source(d)
    return out


def compressed_source(n):
    fs=base.factor(n)
    odd=[(p,e) for p,e in fs if e%2]
    if not odd:
        return base.source(isqrt(n))
    if len(odd)==1 and odd[0][1]%4==1:
        return base.source(odd[0][0])
    return 0


@cache
def compressed(n):
    if n<=1:
        return 0
    out=compressed_source(n)
    # P u.
    for d in base.proper(n):
        assert d<n
        out^=compressed(d)
    # L P u.
    for m in (n-1,n+1):
        for d in base.proper(m):
            assert d<n
            out^=compressed(d)
    # P L P u.
    for d in base.proper(n):
        for m in (d-1,d+1):
            for k in base.proper(m):
                assert k<n
                out^=compressed(k)
    return out


def commutator(n):
    pl=0;lp=0
    for d in base.proper(n):
        pl^=base.source(d-1)^base.source(d+1)
    for m in (n-1,n+1):
        for d in base.proper(m):
            lp^=base.source(d)
    return pl,lp


def q_row(n):
    out=set()
    def toggle(d):
        if d in out:out.remove(d)
        else:out.add(d)
    for d in base.proper(n):toggle(d)
    for m in (n-1,n+1):
        for d in base.proper(m):toggle(d)
    for d in base.proper(n):
        for m in (d-1,d+1):
            for k in base.proper(m):toggle(k)
    return out


def q_multiplicities(n):
    out=Counter(base.proper(n))
    for m in (n-1,n+1):
        out.update(base.proper(m))
    for d in base.proper(n):
        for m in (d-1,d+1):
            out.update(base.proper(m))
    return out


def j_branch_exponents(m):
    fs=base.factor(m)
    out={}
    for p,e in fs:
        first=comb(e+2,3)*prod(comb(f+2,2) for q,f in fs if q!=p)
        second=e*(e+1)//2*prod(f+1 for q,f in fs if q!=p)
        assert first>=second
        if first!=second:out[p]=first-second
    return out


def pair_source_formula(m):
    fs=base.factor(m)
    if all(e%2==0 for _,e in fs):
        return base.source(isqrt(m))
    coefficient=(prod(e+1 for _,e in fs)//2+prod(e//2+1 for _,e in fs))%2
    return base.source(m) if coefficient else 0


def trial_proper(n):
    out=set()
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            out.add(d);out.add(n//d)
    return tuple(sorted(out))


@cache
def literal(n):
    if n<=1:
        return Fraction(1)
    return Fraction(n)/prod(literal(d) for d in trial_proper(n-1)+trial_proper(n+1))


def main():
    source_cases=(1,2,4,8,9,12,15,16,18,27,36,50,72,81,108,225,675)
    source_rows=[]
    for n in source_cases:
        direct=zeta_source_direct(n);formula=compressed_source(n)
        assert direct==formula
        source_rows.append({'n':n,'factors':base.factor(n),'class':base.decode(formula)})
    selected=[int(r['n']) for r in base.INPUT_ROWS if base.h2(int(r['n']))]
    for n in selected:
        assert compressed(n)==base.canonical(n)
        ordinary=0;rewritten=0
        for d in base.proper(n-1)+base.proper(n+1):
            ordinary^=base.canonical(d);rewritten^=compressed(d)
        assert ordinary==rewritten
    rational_rows=[]
    for n in (3,6,10,26):
        q=literal(n)
        expected=base.source(q.numerator)^base.source(q.denominator)
        assert compressed(n)==base.canonical(n)==expected
        rational_rows.append({'n':n,'c_n':str(q),'class':base.decode(expected)})
    family=[]
    for p in (3,5,7,11,31,43):
        assert base.prime(p)
        n=p*p+1
        pl,lp=commutator(n)
        bit=base.source(p)
        assert (pl&bit)==0 and (lp&bit)==bit
        sources=[base.source(m) for m in (n-1,n,n+1)]
        assert all((s&bit)==0 for s in sources)
        direct_pl=prod(d*d-1 for d in trial_proper(n))
        direct_lp=prod(d for m in (n-1,n+1) for d in trial_proper(m))
        def ord_p(k):
            e=0
            while k%p==0:
                k//=p;e+=1
            return e
        assert ord_p(direct_pl)%2==0 and ord_p(direct_lp)==1
        pairs=[]
        ds=set(base.proper(n))
        while ds:
            d=min(ds);k=n//d
            assert d!=k and k in ds
            ds.remove(d);ds.remove(k)
            assert ord_p(d*d-1)==ord_p(k*k-1) in (0,1)
            pairs.append([d,k,ord_p(d*d-1)])
        family.append({'p':p,'n':n,'H2':base.h2(n),
                       'PL_a':base.decode(pl),'LP_a':base.decode(lp),
                       'commutator_class':base.decode(pl^lp),
                       'root_source_classes':[base.decode(s) for s in sources],
                       'proper_divisor_pairs':pairs,
                       'PL_integer_product':str(direct_pl),
                       'LP_integer_product':str(direct_lp),
                       'separating_prime':p})
    assert family[0]['H2'] and family[1]['H2']
    step_rows=[]
    for n in (26,28):
        A=set()
        for d in base.proper(n-1)+base.proper(n+1):
            if d in A:A.remove(d)
            else:A.add(d)
        B=set();H=0
        for d in A:
            B^=q_row(d);H^=compressed_source(d)
        assert H==pair_source_formula(n-1)^pair_source_formula(n+1)
        S=prod(literal(d) for d in base.proper(n-1)+base.proper(n+1))
        G=prod(literal(d) for d in B)
        h_integer=prod(base.decode(H))
        ratio=S/(G*h_integer)
        assert isqrt(ratio.numerator)**2==ratio.numerator
        assert isqrt(ratio.denominator)**2==ratio.denominator
        multiplicities=Counter()
        J=1
        for k in trial_proper(n-1)+trial_proper(n+1):
            J*=k*prod(trial_proper(k))
            multiplicities.update(q_multiplicities(k))
        K=prod(literal(d)**e for d,e in multiplicities.items())
        assert S*K==J
        assert all(d<=(n+3)//4 for d in multiplicities)
        j_exponents=Counter(j_branch_exponents(n-1))
        j_exponents.update(j_branch_exponents(n+1))
        assert prod(p**e for p,e in j_exponents.items())==J
        assert {d for d,e in multiplicities.items() if e%2}==B
        step_rows.append({'n':n,'A':sorted(A),'B':sorted(B),
                          'H_class':base.decode(H),'S':str(S),'G':str(G),
                          'square_ratio':str(ratio),'J':str(J),'K':str(K),
                          'exact_multiplicities':dict(sorted(multiplicities.items())),
                          'J_prime_exponents':dict(sorted(j_exponents.items()))})
    assert step_rows[0]['B']==[4,5] and step_rows[0]['H_class']==[5]
    assert step_rows[1]['B']==[3,4,5] and step_rows[1]['H_class']==[]
    assert q_row(3)=={2} and q_row(9)=={2,3,4,5}
    assert not base.h2(9)
    data={'source_classification_cases':source_rows,
          'compressed_recurrence_frozen_H2_roots':selected,
          'compressed_state_count':compressed.cache_info().currsize,
          'canonical_state_count':base.canonical.cache_info().currsize,
          'literal_checks':rational_rows,'commutator_family_checks':family,
          'one_step_examples':step_rows,
          'all_checks_passed':True,
          'scope':'Seventeen fixed source classifications, the 28 previously saved S2-zero H2 roots, four literal fractions, six fixed prime parameters, and two exact descent examples. The general statements rest on the written proofs.'}
    Path(__file__).with_name('compression_checks.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:data[k] for k in ('compressed_state_count','canonical_state_count','all_checks_passed','scope')},indent=2))


if __name__=='__main__':
    main()
