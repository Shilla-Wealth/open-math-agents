"""Independent exact coefficient and quotient-bijection audit.

No imports from the author's kernel or state code. The finite tests are
implementation checks; GENERAL_STATE_REVIEW.md contains the general proof.
"""
from functools import cache
from math import gcd,isqrt
from pathlib import Path
from collections import Counter
import json

@cache
def divisors(n):
    assert n>=1
    ds=[]
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            ds.append(d)
            if d*d!=n:ds.append(n//d)
    return tuple(sorted(ds))

@cache
def C(A,B):
    assert A>=1
    if abs(B)>=A:return 0
    val=int(B==0)
    for eps in(-1,1):
        for k in divisors(gcd(A,abs(B-eps))):
            if k>1:val-=C(A//k,(B-eps)//k)
    return val

def make_states(a,b):
    assert a>=2 and 0<b<a and gcd(a,b)==1
    states=[(u,z) for u in divisors(a) for z in range(1-u,u) if gcd(u,z)==1]
    assert len(states)==2*a-1 and states[0]==(1,0)
    transitions={}
    for u,z in states:
        edges=[]
        for eps in(-1,1):
            m=z+eps*u
            assert m!=0 and abs(m)<2*a
            for r in divisors(abs(m)):
                for v in divisors(a//u):
                    if r*v<2:continue
                    child=(u*v,m//r)
                    if gcd(*child)!=1:continue
                    assert child in states
                    assert r<2*a and (r>1 or child[0]>u)
                    edges.append((eps,r,v,child))
        transitions[(u,z)]=edges
    return states,transitions

def eligible(a,b,state,y):
    u,z=state
    return y>=1 and gcd(y,u)==1 and (b*y-z)%u==0

def f(a,b,state,y):
    if not eligible(a,b,state,y):return 0
    u,z=state
    return C((a//u)*y,(b*y-z)//u)

def run_case(a,b,N=128):
    states,edges=make_states(a,b)
    checks=0;quotients=0;ineligible=0
    for state in states:
        u,z=state
        for y in range(1,N+1):
            source=int(z>0 and z%b==0 and y==z//b)
            got=source-sum(f(a,b,child,y//r) for eps,r,v,child in edges[state] if y%r==0)
            assert got==f(a,b,state,y),(a,b,state,y,got,f(a,b,state,y))
            checks+=1
            reverse=[]
            for eps,r,v,child in edges[state]:
                if y%r or not eligible(a,b,child,y//r):continue
                k=r*v
                assert gcd(y,k)==r
                assert eligible(a,b,state,y)
                reverse.append((eps,k,r,v,child))
            if not eligible(a,b,state,y):
                assert not reverse and source==0
                ineligible+=1
                continue
            A=(a//u)*y;B=(b*y-z)//u
            direct=[]
            for eps in(-1,1):
                for k in divisors(gcd(A,abs(B-eps))):
                    if k==1:continue
                    r=gcd(y,k);v=k//r
                    child=(u*v,(z+eps*u)//r)
                    assert (z+eps*u)%r==0 and a%(u*v)==0
                    assert eligible(a,b,child,y//r)
                    direct.append((eps,k,r,v,child))
            assert Counter(direct)==Counter(reverse)
            quotients+=len(direct)
    return {'a':a,'b':b,'multiplier_max':N,'states':len(states),'coefficient_identities':checks,'original_quotient_pairs':quotients,'ineligible_inputs_checked':ineligible,'initial_ray_nonzero':[[d,C(a*d,b*d)] for d in range(1,N+1) if C(a*d,b*d)]}

def main():
    rows=[run_case(a,b) for a in(3,5,6) for b in range(1,a) if gcd(a,b)==1]
    output={'scope':'All reduced b for a=3,5,6; all declared states and multipliers 1..128; exact coefficient identities and two-way quotient bijection, no global theorem inferred from testing','rows':rows,'total_coefficient_identities':sum(r['coefficient_identities'] for r in rows),'total_quotient_pairs':sum(r['original_quotient_pairs'] for r in rows),'kernel_states':C.cache_info().currsize}
    Path(__file__).with_name('general_state_review_checks.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))
if __name__=='__main__':main()
