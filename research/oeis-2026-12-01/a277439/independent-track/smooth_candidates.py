"""Generate structured large inputs with both neighbors S-smooth via Pell equations."""
from math import isqrt,prod
from pathlib import Path
import json,time,sys

MAX_PRIME=int(sys.argv[1]) if len(sys.argv)>1 else 31
if not 2<=MAX_PRIME<=71:raise ValueError('Supported prime-alphabet cutoff is 2..71')
PRIMES=tuple(p for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71) if p<=MAX_PRIME)
LIMIT=10**18
MINIMUM=100_000_000

def fundamental(D,limit):
    a0=isqrt(D);m=0;d=1;a=a0
    p0,p1=1,a;q0,q1=0,1
    while p1<=limit:
        if p1*p1-D*q1*q1==1:return p1,q1
        m=d*a-m;d=(D-m*m)//d;a=(a0+m)//d
        p0,p1=p1,a*p1+p0;q0,q1=q1,a*q1+q0
    return None

def smooth_factor(n):
    fs={}
    for p in PRIMES:
        while n%p==0:fs[p]=fs.get(p,0)+1;n//=p
    return fs if n==1 else None

def run():
    start=time.monotonic();records=[];units=0;pell_solutions=0
    for bits in range(1,1<<len(PRIMES)):
        D=prod(p for i,p in enumerate(PRIMES) if bits>>i&1)
        unit=fundamental(D,LIMIT)
        if unit is None:continue
        units+=1;x1,y1=unit;x,y=unit;k=1
        while x<=LIMIT:
            pell_solutions+=1
            if x>MINIMUM:
                a=smooth_factor(x-1);b=smooth_factor(x+1)
                if a is not None and b is not None:
                    assert x*x-D*y*y==1
                    records.append(dict(n=x,D=D,pell_power=k,y=y,left_factors=a,right_factors=b))
            x,y=x1*x+D*y1*y,x1*y+y1*x;k+=1
    records.sort(key=lambda r:r['n'])
    assert len({r['n']for r in records})==len(records)
    out=dict(primes=PRIMES,minimum_exclusive=MINIMUM,limit=LIMIT,squarefree_D_count=(1<<len(PRIMES))-1,units_below_limit=units,pell_solutions_examined=pell_solutions,candidates=records,seconds=time.monotonic()-start)
    Path(__file__).with_name(f'smooth_candidates_{MAX_PRIME}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(candidate_count=len(records),smallest=records[:5],largest=records[-5:],seconds=out['seconds']),indent=2))

if __name__=='__main__':run()
