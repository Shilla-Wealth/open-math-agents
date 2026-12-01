"""Focused full-vector filter for composite m with all own-prime D(m) valuations zero.

No general nonzero census is exported; records only failures of the proposed
own-prime shortcut, including balanced m=P^2 Q when present.
"""
from math import prod
from pathlib import Path
import json,sys,time
from sympy import isprime
N=int(sys.argv[1]) if len(sys.argv)>1 else 200000
start=time.monotonic();spf=list(range(N+3))
for p in range(2,N+3):
    if spf[p]==p:
        for k in range(p*p,N+3,p):
            if spf[k]==k:spf[k]=p
def factor(n):
    out={}
    while n>1:
        p=spf[n];out[p]=out.get(p,0)+1;n//=p
    return out
def add(a,b,mult=1):
    for p,e in b.items():
        v=a.get(p,0)+mult*e
        if v:a[p]=v
        else:a.pop(p,None)
divs=[[] for _ in range(N+2)]
for d in range(2,(N+1)//2+1):
    for m in range(2*d,N+2,d):divs[m].append(d)
c=[{} for _ in range(N+1)];D=[{} for _ in range(N+2)];records=[]
for n in range(2,N+1):
    m=n+1
    for d in divs[m]:add(D[m],c[d])
    c[n]=factor(n);add(c[n],D[n-1],-1);add(c[n],D[n+1],-1)
    if m<=N and divs[m]:
        fs=factor(m)
        if all(D[m].get(p,0)==0 for p in fs):
            nonzero=bool(D[m]);q=max(D[m]) if nonzero else None
            records.append({'m':m,'factorization':fs,'all_own_prime_coordinates_zero':True,'is_P2Q':len(fs)==2 and sorted(fs.values())==[1,2],
                            'D_vector':D[m],'nonzero_witness':{'p':q,'valuation':D[m][q]} if q else None,
                            'prime_other_neighbors':[m+s for s in(-2,2) if m+s>=2 and isprime(m+s)]})
out={'N':N,'method':'full exact prime-exponent vectors, with divisor sums calculated once','seconds':time.monotonic()-start,'all_own_prime_cancellation_records':records,'unit_D_candidates':[r['m'] for r in records if not r['D_vector']], 'purpose':'Test the all-own-prime shortcut and find difficult original candidates; not another general equality-range certificate.'}
base=Path(__file__).parent
(base/f'own_coordinate_filter_{N}.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'N':N,'seconds':out['seconds'],'records':[{k:r[k] for k in('m','factorization','is_P2Q','nonzero_witness','prime_other_neighbors')} for r in records],'unit_D_candidates':out['unit_D_candidates']}))
