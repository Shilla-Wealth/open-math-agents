"""Two fixed tests of prime-opposite residue obstructions.

1. Revisit only the four saved prime-power own-coordinate cancellations.
2. Test the concrete full-residue candidate at odd composite m<=10000,
   with one prime opposite neighbor m+-2.  This stays inside the prior
   original-conjecture prefix and establishes no new equality interval.
"""

from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path
import json

from local_unit_probe import evaluator, factor, proper


def jacobi(a,n):
    assert n > 0 and n%2
    a%=n
    s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                s=-s
        a,n=n,a
        if a%4==n%4==3:
            s=-s
        a%=n
    return s if n==1 else 0


def character_evaluator(Q):
    assert factor(Q)==((Q,1),)

    @cache
    def cchi(n):
        # All roots and descendants used here are strictly below Q.
        assert 1 <= n < Q
        s=jacobi(n,Q)
        assert s in (-1,1)
        for m in (n-1,n+1):
            if m>0:
                for d in proper(m):
                    if d<n:
                        s*=cchi(d)
        return s
    return cchi


@cache
def rational(n):
    return Fraction(n)/prod((rational(d) for t in (n-1,n+1) if t>0
                            for d in proper(t) if d<n),start=Fraction(1))


def main():
    powers=[]
    for P,k in ((7,4),(17,6),(953,4),(4327,4)):
        m=P**k
        Q=m-2
        assert factor(P)==((P,1),) and factor(Q)==((Q,1),)
        assert P*P<m
        roots=[P**j for j in range(1,k)]
        ev=evaluator(P)
        terms=[ev(d) for d in roots]
        v=sum(z[0] for z in terms)
        u=prod(z[1] for z in terms)%P
        assert v==0
        ownchi=jacobi(u,P)
        evchi=character_evaluator(Q)
        opposite_terms=[evchi(d) for d in roots]
        opposite_chi=prod(opposite_terms)
        powers.append({'P':P,'k':k,'m':m,'actual_root':m-1,'opposite_prime':Q,
                       'H2':True,'own_valuation':v,'own_unit':u,'own_character':ownchi,
                       'opposite_character':opposite_chi,'opposite_term_characters':opposite_terms,
                       'character_product':ownchi*opposite_chi,
                       'largest_recurrence_index':max(roots),
                       'dependency_indices':evchi.cache_info().currsize})

    failures=[]
    count=h2_count=0
    for m in range(9,10001,2):
        fs=factor(m)
        if fs==((m,1),):
            continue
        for Q in (m-2,m+2):
            if factor(Q)!=((Q,1),):
                continue
            n=(m+Q)//2
            h2=max(p*p for p,e in fs)<n+1
            count+=1
            h2_count+=h2
            D=prod((rational(d) for d in proper(m)),start=Fraction(1))
            assert D.numerator%Q and D.denominator%Q
            residue=D.numerator%Q*pow(D.denominator,-1,Q)%Q
            if residue==1:
                assert D!=1
                failures.append({'m':m,'Q':Q,'n':n,'factorization':fs,'H2':h2,
                                 'D_numerator':str(D.numerator),'D_denominator':str(D.denominator),
                                 'residue_mod_opposite_prime':residue})
    assert count==2045 and h2_count==585
    assert [r['n'] for r in failures]==[52,162,1908]
    result={'status':'Finite exact residue tests; no complete A277439 proof.',
            'saved_power_cases':powers,
            'full_residue_candidate':{
                'candidate':'At a prime opposite neighbor Q, the other D-product is never 1 mod Q.',
                'scope':'Odd composite m<=10000; Q=m+-2 prime; both signs retained separately.',
                'eligible_pairs':count,'eligible_H2_pairs':h2_count,
                'failures':failures,'H2_failures_found':[]},
            'limitations':['The full-residue candidate is false in H1.',
                           'Its H2-only restriction is unproved; finite absence is not a theorem.',
                           'The four power-character products equal -1 only in the stated cases.',
                           'No new original-conjecture interval has been established.']}
    Path(__file__).with_name('paired_unit_probe_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
