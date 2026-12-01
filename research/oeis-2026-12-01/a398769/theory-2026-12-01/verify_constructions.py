"""Exact checks of the unrestricted constructions in THEORY.md.

This does not repeat a bounded search for counterexamples to A398769.
It checks explicit families disproving proposed stronger valuation bounds.
"""
from collections import deque
from math import prod
from pathlib import Path
import json,sys

sys.set_int_max_str_digits(100000)

def vp(n,p):
    a=0
    while n%p==0:a+=1;n//=p
    return a

def one_three(r):
    modulus=3**r;period=3**(r-2)
    k=max(0,(period-7+53)//54);L=7+54*k
    assert L>=period and L%54==7
    repunit_mod=(pow(10,L,9*modulus)-1)//9
    target=7*repunit_mod*pow(4,-1,modulus)%modulus
    x=1;j=None
    for i in range(period):
        if x==target:j=i;break
        x=x*10%modulus
    assert j is not None and 0<=j<L
    word=list('7'*L);word[L-1-j]='3';word=''.join(word)
    N=int(word);S=sum(map(int,word))
    assert N==7*(10**L-1)//9-4*10**j
    assert L%2==1 and word.count('3')==1 and word.count('7')==L-1
    assert N%modulus==0 and vp(S,3)==2 and N%7!=0
    return dict(r=r,length=L,position_from_units=j,v3_N=vp(N,3),v3_digit_product=1,v3_digit_sum=2,N_mod_7=N%7,decimal_N=N if L<50 else None)

def path(M,start,target):
    prev=[None]*M;prev[start]=(-1,0);q=deque([start])
    while q and prev[target] is None:
        x=q.popleft()
        for d in (3,7,9):
            y=(10*x+d)%M
            if prev[y] is None:prev[y]=(x,d);q.append(y)
    assert prev[target] is not None
    ds=[];x=target
    while x!=start:x,d=prev[x];ds.append(str(d))
    return ''.join(reversed(ds))

def fixed_modulus(r,s):
    M=3**r*7**s;middle=M-1;target=-775*pow(1000,-1,M)%M
    P=path(M,5%M,middle);Q=path(M,middle,target)
    for q in range(1,21):
        word='5'+P+'9'*q+Q+'775'
        S=sum(map(int,word))
        if len(word)%2==1 and S%5:break
    else:raise AssertionError('required loop choice absent')
    N=int(word);product=prod(map(int,word))
    assert set(word)<={'3','5','7','9'} and word.count('5')==2
    assert N%M==0 and vp(N,5)==2 and S%9==0 and S%5!=0
    assert len(word)%2==1
    return dict(r=r,s=s,modulus=M,N=N,length=len(word),digit_sum=S,digit_product=product,v3_N=vp(N,3),v7_N=vp(N,7),v5_N=2,contains_one=False,count_five=2,loop_nines=q,original_conjecture_counterexample=N%(product*S)==0)

suffixes=(5,75,375,9375,59375,359375,3359375,93359375)
suffix_vals=[vp(n,5)for n in suffixes]
assert suffix_vals==[1,2,3,5,5,6,7,8]
out=dict(one_three_family=[one_three(r)for r in range(3,11)],fixed_modulus_family=[fixed_modulus(r,s)for r,s in ((2,1),(3,1),(2,2),(4,2))],five_adic_suffix_values=[dict(suffix=n,v5=v)for n,v in zip(suffixes,suffix_vals)])
Path(__file__).with_name('construction_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
