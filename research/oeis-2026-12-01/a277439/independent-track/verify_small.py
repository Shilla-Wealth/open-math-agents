"""Independent exact prime-vector check of the first 1,999 sieve rows."""
from collections import defaultdict
import csv
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
N=2000
divs=[[] for _ in range(N+2)]
for d in range(2,(N+1)//2+1):
    for m in range(2*d,N+2,d):divs[m].append(d)

def factor(n):
    ans={};p=2
    while p*p<=n:
        while n%p==0:ans[p]=ans.get(p,0)+1;n//=p
        p+=1
    if n>1:ans[n]=ans.get(n,0)+1
    return ans

def add(dst,src,mult=1):
    for p,e in src.items():
        v=dst.get(p,0)+mult*e
        if v:dst[p]=v
        else:dst.pop(p,None)

c=[{} for _ in range(N+1)]
for n in range(2,N+1):
    c[n]=factor(n)
    for d in divs[n-1]+divs[n+1]:add(c[n],c[d],-1)
D=[{} for _ in range(N+2)]
for n in range(2,N+2):
    for d in divs[n]:add(D[n],c[d])

MASK=(1<<64)-1
def label(p):
    z=(p+0x9e3779b97f4a7c15)&MASK
    z=((z^(z>>30))*0xbf58476d1ce4e5b9)&MASK
    z=((z^(z>>27))*0x94d049bb133111eb)&MASK
    return z^(z>>31)
def image(v):
    ans=0
    for p,e in v.items():
        if e%2:ans^=label(p)
    return ans

counts={}
for filename in ('first_2000.csv','squareclass_first_2000.csv'):
    checked=0
    for row in csv.DictReader((BASE/filename).open()):
        n=int(row['n'])
        if filename=='first_2000.csv':
            actual=(int(row['s2']),int(row['s3']),int(row['v2c']),int(row['v3c']))
            expected=(D[n-1].get(2,0)+D[n+1].get(2,0),D[n-1].get(3,0)+D[n+1].get(3,0),c[n].get(2,0),c[n].get(3,0))
        else:
            actual=tuple(int(row[k]) for k in ('s_hash','c_hash','d_hash'))
            expected=(image(D[n-1])^image(D[n+1]),image(c[n]),image(D[n]))
        assert actual==expected,(n,actual,expected)
        checked+=1
    counts[filename]=checked
result=dict(method='Independent Python complete prime-exponent recurrence, computed directly over proper-divisor lists',checked=counts,mismatches=0)
(BASE/'independent_small_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
