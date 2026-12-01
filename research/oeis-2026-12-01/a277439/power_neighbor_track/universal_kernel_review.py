"""Independent global signed-path kernel and selected power-case reviews.

No large-index support-pruned recursion is used. The band sum has an explicit
term cap; passing it is a budget failure, never a claim of a counterexample.
"""
from functools import lru_cache
from fractions import Fraction
from math import gcd,isqrt
from pathlib import Path
import json,time

BASE=Path(__file__).parent

@lru_cache(None)
def divisors(n):
    out=[]
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            out.append(d)
            if d*d!=n:out.append(n//d)
    return sorted(out)

@lru_cache(None)
def C(a,b):
    value=int(b==0)
    for epsilon in(-1,1):
        for q in divisors(gcd(a,b-epsilon)):
            if q>=2:value-=C(a//q,(b-epsilon)//q)
    return value

def valuation(n,p,cap=20000):
    pp=p;power=1;value=0;terms=0;nonzero=[]
    while pp<=n:
        lo=n//(pp+1)+1;hi=(n-1)//(pp-1)
        terms+=max(0,hi-lo+1)
        if terms>cap:raise RuntimeError('explicit band-term budget exceeded')
        for a in range(lo,hi+1):
            b=n-a*pp;v=C(a,b);value+=v
            if v:nonzero.append({'prime_power_exponent':power,'a':a,'b':b,'coefficient':v})
        pp*=p;power+=1
    return {'value':value,'band_terms':terms,'nonzero_band_terms':nonzero}

def trial_prime(n):
    if n<2:return False
    if n in(2,3):return True
    if n%2==0 or n%3==0:return False
    for d in range(5,isqrt(n)+1,6):
        if n%d==0 or n%(d+2)==0:return False
    return True

def fraction_vp(x,p):
    a,b=x.numerator,x.denominator;e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e

def direct_crosscheck():
    limit=300;cs=[Fraction(0)]*(limit+1);cs[1]=Fraction(1);checks=0
    primes=[p for p in range(2,32) if trial_prime(p)]
    for n in range(2,limit+1):
        x=Fraction(n)
        for i in range(1,n):
            for m in(n-1,n+1):
                d=m//(i+1)
                if d<n and m%(i+1)==0:x/=cs[d]
        cs[n]=x
        for p in primes:
            actual=valuation(n,p)['value'];expected=fraction_vp(x,p)
            assert actual==expected,(n,p,actual,expected)
            checks+=1
    return {'direct_original_fraction_recurrence_through':limit,'prime_coordinates':primes,'comparisons':checks,'all_match':True}

start=time.monotonic();crosscheck=direct_crosscheck()
source=[json.loads(line) for line in(BASE/'power_neighbor_results.jsonl').read_text().splitlines()]
reviews=[]
for row in source:
    if row.get('own_prime',{}).get('value')!=0:continue
    m,P,k=row['m'],row['base_prime'],row['power']
    assert trial_prime(P) and m==P**k
    assert all(trial_prime(q) for q in row['prime_other_neighbors'])
    coordinates=[]
    for p,expected in [(P,row['own_prime']),*[(t['p'],t) for t in row['trials'] if 'value' in t]]:
        assert trial_prime(p)
        terms=[valuation(P**j,p) for j in range(1,k)]
        values=[t['value'] for t in terms]
        assert values==expected['term_values'] and sum(values)==expected['value']
        coordinates.append({'p':p,'sum':sum(values),'term_values':values,'term_reviews':terms})
    reviews.append({'m':m,'base_prime':P,'power':k,'prime_other_neighbors':row['prime_other_neighbors'],'coordinates':coordinates})

multi=[]
for line in(BASE/'budget_case_escalation.jsonl').read_text().splitlines():
    row=json.loads(line)
    if not any(t.get('value')==0 for t in row['trials']):continue
    P,k=row['base_prime'],row['power'];m=P**k
    assert trial_prime(m-2)
    coords=[]
    for t in row['trials']:
        if 'value' not in t:continue
        p=t['p'];assert trial_prime(p)
        terms=[valuation(P**j,p) for j in range(1,k)]
        values=[x['value'] for x in terms]
        assert values==t['term_values'] and sum(values)==t['value']
        coords.append({'p':p,'sum':sum(values),'term_values':values,'term_reviews':terms})
    multi.append({'m':m,'target_n':m-1,'other_neighbor_prime':m-2,'coordinates':coords})

alternation=[]
for r in range(15):
    value=C(2*3**r,3**r)
    assert value==C(2*3**r,-3**r)==(-1)**(r+1)
    alternation.append({'r':r,'value':value})

out={'method':'Exact sum of universal path coefficients over all prime-power support bands; exhaustive trial-division primality for reported critical inputs','crosscheck':crosscheck,'own_cancellation_reviews':reviews,'multiple_large_cancellation_reviews':multi,'alternating_kernel_checks':alternation,'kernel_cached_states':C.cache_info().currsize,'seconds':time.monotonic()-start,'limitations':'Selected finite inputs and universal kernel identities; no proof of the full OEIS conjecture. Band enumeration capped at20000 per coordinate.'}
(BASE/'universal_kernel_review.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'all_selected_reviews_passed':True,'crosscheck':crosscheck,'own_cancellation_m':[r['m'] for r in reviews],'multiple_large_cancellation_m':[r['m'] for r in multi],'kernel_cached_states':out['kernel_cached_states'],'seconds':out['seconds']}))
