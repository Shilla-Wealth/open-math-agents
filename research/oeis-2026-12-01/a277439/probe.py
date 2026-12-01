from collections import Counter
from math import log
from time import time
import sys,json
from pathlib import Path

N=int(sys.argv[1]) if len(sys.argv)>1 else 20000
t0=time()
spf=list(range(N+2))
for p in range(2,N+2):
    if spf[p]==p:
        for k in range(p*p,N+2,p):
            if spf[k]==k: spf[k]=p

def fac(n):
    ans={}
    while n>1:
        p=spf[n]; ans[p]=ans.get(p,0)+1; n//=p
    return ans

def add(out,a,mul=1):
    for p,v in a.items():
        w=out.get(p,0)+v*mul
        if w: out[p]=w
        else: out.pop(p,None)

divs=[[] for _ in range(N+2)]
for d in range(2,(N+1)//2+1):
    for m in range(2*d,N+2,d): divs[m].append(d)
c=[{} for _ in range(N+1)]
D=[{} for _ in range(N+2)]
logc=[0.]*(N+1)
logD=[0.]*(N+2)
above=[]; equal=[]; mindenom=(1e9,None); cross=[]; integ=[]
for n in range(2,N+1):
    den={}
    for d in divs[n-1]+divs[n+1]: add(den,c[d])
    c[n]=fac(n); add(c[n],den,-1)
    denlog=sum(v*log(p) for p,v in den.items())
    if denlog<-1e-8 and len(above)<20: above.append([n,den,denlog])
    if denlog and denlog<mindenom[0]: mindenom=(denlog,n)
    if not den: equal.append(n)
    if all(v>=0 for v in c[n].values()): integ.append(n)
for n in range(2,N+2):
    for d in divs[n]: add(D[n],c[d])
    logD[n]=sum(v*log(p) for p,v in D[n].items())
out={"N":N,"time":time()-t0,"c_above_n":above,"min_den_log":mindenom,"equality_count":len(equal),"integer_count":len(integ),"integers_not_twin":[n for n in integ if n>2 and not(spf[n-1]==n-1 and spf[n+1]==n+1)]}
print(json.dumps(out))
if __name__=='__main__':
    import pickle
    with open(Path(__file__).parent/'state.pickle','wb') as f: pickle.dump((N,spf,divs,c,D,logD),f)
