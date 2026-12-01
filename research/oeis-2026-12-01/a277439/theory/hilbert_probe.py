"""Exploratory exact Hilbert-symbol test, NOT a proof of A277439.

Input: temporary state.pickle produced by the full exponent-vector probe.
Searches for non-twin inputs where all three quaternion algebras
(S(n), n-1), (S(n), n), (S(n), n+1) split at every place.
Absence of examples in a finite range does not prove a universal criterion.
"""
import json,pickle,sys
from pathlib import Path
state=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/workspace/scratch/d850dbad56ba/a277439-research/state.pickle')
N,spf,divs,c,D,logs=pickle.load(state.open('rb'))
limit=min(N,int(sys.argv[2]) if len(sys.argv)>2 else 10000)
def squareclass(n):
    out=set()
    while n>1:
        p=spf[n]
        if p in out:out.remove(p)
        else:out.add(p)
        n//=p
    return out
def nonsplit_places(a,b):
    out=[]
    for p in a|b|{2}:
        alpha=int(p in a);beta=int(p in b)
        u=v=1;mod=8 if p==2 else p
        for q in a:
            if q!=p:u=u*q%mod
        for q in b:
            if q!=p:v=v*q%mod
        if p==2:
            bit=(((u-1)//2)*((v-1)//2)+alpha*((v*v-1)//8)+beta*((u*u-1)//8))%2
        else:
            bit=(alpha*beta*((p-1)//2)+beta*(pow(u,(p-1)//2,p)==p-1)+alpha*(pow(v,(p-1)//2,p)==p-1))%2
        if bit:out.append(p)
    # All rationals here are positive, so the real place is split.
    assert len(out)%2==0,('Hilbert reciprocity check failed',a,b,out)
    return out
count=0;all_split=[]
for n in range(3,limit+1):
    primes=D[n-1].keys()|D[n+1].keys()
    sf={p for p in primes if (D[n-1].get(p,0)+D[n+1].get(p,0))%2}
    if not sf:continue
    count+=1
    if not any(nonsplit_places(sf,squareclass(b)) for b in (n-1,n,n+1)):
        all_split.append({'n':n,'squareclass_primes':sorted(sf)})
result={'limit':limit,'nonsquare_inputs_examined':count,'all_three_split_examples':all_split,'warning':'No universal nonvanishing or reciprocity proof follows from this finite observation.'}
out=Path(__file__).with_name('hilbert_probe_results.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
