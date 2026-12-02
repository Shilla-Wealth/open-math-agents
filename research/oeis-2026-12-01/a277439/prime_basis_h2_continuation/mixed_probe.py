from functools import cache
import sympy as s
import json,time
from pathlib import Path
@cache
def factor(n):
    return tuple((int(p),int(e)) for p,e in s.factorint(n).items())
@cache
def proper(n):
    ds=[1]
    for p,e in factor(n):
        old=ds[:]
        for j in range(1,e+1):ds.extend(d*p**j for d in old)
    return tuple(d for d in ds if 1<d<n)
def coord(p):
    @cache
    def source(r):
        if r==p:return 1
        if r<2*p-1:return 0
        return sum(value(d) for m in (r-1,r+1) for d in proper(m))
    @cache
    def value(n):
        if n==p:return 1
        if n<2*p-1:return 0
        # Affine source paths must meet one of the strict p-bands.
        if (n-1)//(p-1)<n//(p+1)+1:return 0
        fs=factor(n)
        if fs==((n,1),):return 0
        return sum(e*source(r) for r,e in fs)-sum(value(d) for m in (n-1,n+1) for d in proper(m))
    return value

def main():
    out=[]; start=time.time()
    # Prespecified precise residual family, primary filter: prime opposite m+2.
    cases=[]
    for q in s.primerange(11,10000):
        if (q*q+1)%10:continue
        p=(q*q+1)//10
        if not s.isprime(p):continue
        m=p*q*q
        if s.isprime(m+2):cases.append((int(p),int(q)))
    print('CASES',len(cases),flush=True)
    for p,q in cases:
        b=coord(q)
        vals=[b(x) for x in (q,p,q*q,p*q)]
        row=dict(p=p,q=q,m=p*q*q,small_terms=vals,small_sum=sum(vals),states=b.cache_info().currsize,seconds=time.time()-start)
        print(json.dumps(row),flush=True);out.append(row)
        Path(__file__).with_name('mixed_probe.json').write_text(json.dumps(out,indent=2)+'\n')
        if sum(vals)==0:break
if __name__=='__main__':main()
