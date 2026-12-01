"""Independent exact check of two supplied factorial-cumulation witnesses.

No originating operator/search code is imported.  The original recurrence
is evaluated from paired trial divisors.  This is not a search or a new
verification interval for A277439.
"""

from functools import cache
from collections import defaultdict
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import sys


@cache
def proper(n):
    out=set()
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            out.add(d)
            out.add(n//d)
    return tuple(sorted(out))


def valuation(n,p):
    a=0
    while n%p==0:
        a+=1
        n//=p
    return a


def canonical_values(N,source):
    e=[0]*(N+1)
    for n in range(2,N+1):
        e[n]=source(n)-sum(e[d] for m in (n-1,n+1) for d in proper(m))
    return e


def cumulation(e,n):
    return sum((n//d)*e[d] for d in range(2,n+1))


def mu(n):
    answer=1
    d=2
    while d*d<=n:
        if n%d==0:
            n//=d
            if n%d==0:
                return 0
            answer=-answer
        d+=1
    if n>1:
        answer=-answer
    return answer


def main():
    sys.set_int_max_str_digits(100000)
    N=22575
    e=canonical_values(N,lambda n:valuation(n,2))
    J=cumulation(e,N)
    assert J==-18
    assert [e[2],e[6],e[7]]==[1,1,-3]
    @cache
    def j(n):
        return cumulation(e,n)
    factorial_source=sum(valuation(n,2) for n in range(1,N+1))
    correction=sum(mu(q)*j((N-1)//q+int((N+1)%q==0)) for q in range(2,N+2))
    assert factorial_source+correction==J

    # Expand the canonical product directly into ordinary integer sources,
    # independently of the rounded-Mobius/factorial reconstruction.
    weights=[0,0]+[N//d for d in range(2,N+1)]
    for d in range(N,1,-1):
        for m in (d-1,d+1):
            for h in proper(m):
                weights[h]-=weights[d]
    prime_exponents=defaultdict(int)
    for d in range(2,N+1):
        t=d
        q=2
        while q*q<=t:
            while t%q==0:
                prime_exponents[q]+=weights[d]
                t//=q
            q+=1
        if t>1:
            prime_exponents[t]+=weights[d]
    negative={p:a for p,a in prime_exponents.items() if a<0}
    assert negative=={2:-18,19:-2}
    numerator=denominator=1
    for p,a in prime_exponents.items():
        if a>0:
            numerator*=p**a
        elif a<0:
            denominator*=p**(-a)
    supplied=json.loads((Path(__file__).parent.parent/'global_operator_second_track'/
                         'factorial_cumulation_exact_fraction.json').read_text())
    assert supplied['n']==N
    assert str(numerator)==supplied['numerator'] and str(denominator)==supplied['denominator']
    assert numerator.bit_length()==150966 and denominator==94633984

    source_rows=[]
    for r in (3,9,27,81,243):
        er=canonical_values(284,lambda n,r=r:int(n%r==0))
        source_rows.append({'modulus':r,'cumulation':cumulation(er,284)})
    assert [x['cumulation'] for x in source_rows]==[-3,9,7,1,1]
    e3=canonical_values(284,lambda n:valuation(n,3))
    J3=cumulation(e3,284)
    assert J3==sum(x['cumulation'] for x in source_rows)==15

    result={'status':'Supplied operator witnesses independently verified from canonical recurrence.',
            'scope':'Only the stated cumulations at22575 and284, plus the degree13 ternary example; no new search.',
            'actual_prime_cumulation':{'n':N,'prime':2,'value':J,
                                      'factorial_source':factorial_source,
                                      'rounded_mobius_correction':correction},
            'source_modulus_cumulations_at_284':source_rows,
            'actual_three_valuation_at_284':J3,
            'full_canonical_source_reconstruction':{
                'matches_supplied_fraction':True,'numerator_bits':numerator.bit_length(),
                'denominator':denominator,'negative_prime_exponents':negative,
                'numerator_decimal_sha256':sha256(str(numerator).encode()).hexdigest()},
            'ternary_degree13':{'canonical_e2_values':{'2':e[2],'6':e[6],'7':e[7]},
                                'J3_coefficient':e[6]+e[2]+e[7],
                                'source_coefficient':1,'D3_term':0,'q2_term':1,'q4_term':1},
            'failures':[],
            'limitations':['The full rational was reconstructed by canonical source expansion, not by multiplying all c-values as Fractions.',
                           'The exact negative prime valuations already suffice for nonintegrality.',
                           'No counterexample to A277439 or complete proof is claimed.']}
    Path(__file__).with_name('operator_review_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
