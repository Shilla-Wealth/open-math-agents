"""Exact independent audit: trial-factor canonical scalar recurrence.

Prime-factor source weights are evaluated before canonical subtraction;
no affine support pruning and no contracted prime-node cut are used.
The only cutoff is triangularity below the selected basis prime.
Large opposite-prime primality is checked by the companion Lucas verifier.
"""
from functools import cache
from math import isqrt,prod
from pathlib import Path
import json,time
from verify_prime_certificate import verify as verify_primes
P=60356909
QSMALL=103651
AUX=89
M=P*QSMALL*QSMALL
OPPOSITE=M+2
CHILDREN=(QSMALL,P,QSMALL*QSMALL,P*QSMALL)
EXTERNAL=446860998197
LIMIT=isqrt(max(CHILDREN)+1)
sieve=bytearray(b'\x01')*(LIMIT+1)
sieve[0:2]=b'\x00\x00'
for k in range(2,isqrt(LIMIT)+1):
    if sieve[k]:sieve[k*k::k]=b'\x00'*(((LIMIT-k*k)//k)+1)
PRIMES=[i for i in range(2,LIMIT+1) if sieve[i]]
@cache
def factors(n):
    assert 1 <= n <= max(CHILDREN)+1
    original=n
    out=[]
    for q in PRIMES:
        if q*q>n:break
        if n%q==0:
            e=0
            while n%q==0:n//=q;e+=1
            out.append((q,e))
    if n>1:out.append((n,1))
    assert prod(p**e for p,e in out)==original
    return tuple(out)
@cache
def proper(n):
    ds=[1]
    for p,e in factors(n):
        old=ds[:]
        for j in range(1,e+1):ds.extend(x*p**j for x in old)
    return tuple(x for x in ds if 1<x<n)

def basis(target):
    @cache
    def weight(r):
        if r<target:return 0
        assert factors(r)==((r,1),)
        return int(r==target)+sum(value(d) for x in(r-1,r+1) for d in proper(x))
    @cache
    def value(n):
        if n<target:return 0
        source=sum(e*weight(r) for r,e in factors(n))
        return source-sum(value(d) for x in(n-1,n+1) for d in proper(x))
    return value,weight

def ordinary(target):
    @cache
    def value(n):
        if n<target:return 0
        source=dict(factors(n)).get(target,0)
        return source-sum(value(d) for x in(n-1,n+1) for d in proper(x))
    return value

def main():
    start=time.time()
    prime_report=verify_primes()
    assert QSMALL*QSMALL==2*AUX*P-1
    assert P>QSMALL>2*AUX
    assert P*P<M+2 and QSMALL*QSMALL<M+2
    assert P*QSMALL-1==14*EXTERNAL
    result={'primality_audit':prime_report,'p':P,'q':QSMALL,'auxiliary':AUX,'root_n':M+1,'lower_neighbor':M,'upper_neighbor':OPPOSITE,'children':list(CHILDREN),'trial_bound':LIMIT,'basis':[]}
    for target,expected in((P,[0,1,-2,1]),(QSMALL,[1,0,2,-3])):
        value,weight=basis(target)
        terms=[value(d) for d in CHILDREN]
        assert terms==expected
        result['basis'].append({'target':target,'terms':terms,'sum':sum(terms),'value_states':value.cache_info().currsize,'prime_weight_states':weight.cache_info().currsize})
        print(json.dumps(result['basis'][-1]),flush=True)
    result['ordinary_own']=[]
    for target,expected in ((P,[0,1,-2,1]),(QSMALL,[1,0,2,-5])):
        ordinary_value=ordinary(target)
        ordinary_terms=[ordinary_value(d) for d in CHILDREN]
        assert ordinary_terms==expected
        result['ordinary_own'].append({'target':target,'terms':ordinary_terms,'sum':sum(ordinary_terms)})
    value=ordinary(EXTERNAL)
    terms=[value(d) for d in CHILDREN]
    assert terms==[0,0,0,-2]
    result['external']={'prime':EXTERNAL,'terms':terms,'sum':sum(terms),'root_remainder':(M+1)%EXTERNAL,'value_states':value.cache_info().currsize}
    result['factorization_count']=factors.cache_info().currsize
    result['elapsed_seconds']=time.time()-start
    result['status']='Both own basis coordinates vanish at an actual H2 prime-opposite root; an external ordinary valuation is -2, so S(n) is not 1.'
    Path(__file__).with_name('independent_audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
