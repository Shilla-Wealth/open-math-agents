#!/usr/bin/env python3
"""Targeted, exact audits of all-multiplier dyadic ray theorem."""
from functools import cache
from math import gcd, isqrt, prod
from fractions import Fraction

def divisors(n):
    if n<1: return ()
    out=set()
    for d in range(1,isqrt(n)+1):
        if n%d==0: out.update((d,n//d))
    return tuple(sorted(out))

def prime(n): return n>1 and len(divisors(n))==2

@cache
def C(a,b):
    if abs(b)>=a: return 0
    return int(b==0)-sum(C(a//q,(b+sgn)//q) for sgn in (-1,1)
                         for q in divisors(gcd(a,b+sgn)) if q>1)

def R(s,g):
    if g%2==0: return 0
    j=0
    while g%3==0: g//=3; j+=1
    return (-1)**(s+j) if g==1 else 0

def H(s,u):
    e=0
    while u%3==0: u//=3; e+=1
    return (-1)**s if e%2==0 else 0

def F(s,L,sgn,eps):
    t=0; u=L
    while u%2==0: u//=2; t+=1
    h=H(s,u); r=R(s,u)
    J=int(u==1 and s==1 and eps==-sgn)
    if t==0: return h-r if u>1 else -J
    f=r*int(eps==sgn)+J
    return f if t%2 else h-f

# Independent coefficient construction, no gcd recursion.
@cache
def P(a):
    out={0:1}
    for q in divisors(a):
        if q==1: continue
        for j,vv in P(a//q).items():
            for sig in (-1,1):
                k=q*j+sig
                out[k]=out.get(k,0)-vv
    return {k:vv for k,vv in out.items() if vv}

def v(n,p):
    assert n>0
    r=0
    while n%p==0: n//=p; r+=1
    return r

@cache
def val(n,p):
    if n<2: return 0
    return v(n,p)-sum(val(d,p) for m in (n-1,n+1)
                      for d in divisors(m) if 1<d<m)

# Literal rational implementation, separate quotient-trial divisor enumeration.
@cache
def D(m):
    return prod((c(m//k) for k in range(2,m//2+1) if m%k==0),
                start=Fraction(1))

@cache
def c(n): return Fraction(n)/(D(n-1)*D(n+1)) if n>=2 else Fraction(1)

def vr(x,p): return v(x.numerator,p)-v(x.denominator,p)

def h2(n):
    return all(prime(m) or all(d*d<n+1 for d in divisors(m) if prime(d))
               for m in (n-1,n+1))

def first_prime(lo,hi):
    return next(p for p in range(lo,hi) if prime(p))

def root_check(s,L,p,sig,eps,mode):
    a=2**s; A=L*a; n=L*(a*p+sig*(a-1))+eps
    B=n-A*p; f=F(s,L,sig,eps)
    assert p>A and p and n%p
    e=val(n,p); S=D(n-1)*D(n+1)
    assert vr(S,p)==-e
    assert S!=1
    if mode=='isolated':
        assert p>=A+abs(B+1)
        assert e==-f
    elif mode=='half-slope':
        assert s==1 and e==-f
    elif mode=='reinforced':
        if L%2: assert f>0 and e<=-f
        else: assert f<0 and e>=-f
    else: raise ValueError(mode)
    print(mode,s,L,p,sig,eps,n,f,e,'H2' if h2(n) else 'H1')

def main():
    count=0
    for s in range(1,6):
        for g in range(1,80,2):
            a=2**s*g; b=(2**s-1)*g
            for t in (-b,b):
                assert C(a,t)==P(a).get(t,0)==R(s,g)
                count+=1
    print('ray coefficient identities:',count)
    count=0
    for s in range(1,6):
        a=2**s
        for L in range(1,101):
            for sig in (-1,1):
                for eps in (-1,1):
                    B=L*sig*(a-1)+eps
                    assert F(s,L,sig,eps)==-C(L*a,B)
                    count+=1
    print('all-multiplier formula:',count)
    cases=[(1,9),(1,15),(1,25),(1,27),(1,45),(2,9),(2,15),(2,25),
           (2,27),(3,9),(3,21),(3,25),(4,9),(4,15),
           (1,2),(1,4),(1,6),(1,12),(1,20),(1,30),(2,2),(2,4),
           (2,6),(2,12),(2,18),(2,20),(2,30),(3,4),(3,8),(3,18),
           (3,20),(3,36),(3,60)]
    for s,L in cases:
        a=2**s
        p=first_prime(L*(2*a-1)+3,L*(2*a-1)+200)
        for sig in (-1,1):
            for eps in (-1,1): root_check(s,L,p,sig,eps,'isolated')
    print('isolated root checks:',4*len(cases))
    count=0
    for s,L in [(2,25),(2,27),(4,27),(4,25)]:
        A=L*2**s; p=first_prime(A+1,A+100)
        for sig in (-1,1):
            for eps in (-1,1):
                root_check(s,L,p,sig,eps,'reinforced'); count+=1
    print('even-root reinforced checks:',count)
    count=0
    for s,L in [(1,4),(1,20),(3,4),(3,20),(2,6),(2,18)]:
        A=L*2**s; p=first_prime(A+1,A+200)
        for sig in (-1,1):
            for eps in (-1,1):
                if F(s,L,sig,eps)<0:
                    root_check(s,L,p,sig,eps,'reinforced'); count+=1
    print('odd-root reinforced checks:',count)
    count=0
    for L in [2,3,4,5,6,9,12,15,18,20,25,27,30,36,45,54]:
        A=2*L; p=first_prime(A+1,A+100)
        for sig in (-1,1):
            for eps in (-1,1):
                root_check(1,L,p,sig,eps,'half-slope'); count+=1
    print('half-slope weak bound:',count)
if __name__=='__main__': main()
