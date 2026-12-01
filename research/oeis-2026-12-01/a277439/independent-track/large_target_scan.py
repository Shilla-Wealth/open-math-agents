"""Exact memoized obstruction tests at structured n beyond the prefix sieve.

An excluded candidate has a certified nonzero v2 or v3 denominator exponent.
A budget exhaustion is unresolved, never a pass or proof.
"""
from functools import lru_cache
from pathlib import Path
from math import prod
import json,mmap,signal,struct,time,sys
from sympy import factorint,isprime

BASE=Path(__file__).resolve().parent
assert sys.byteorder=='little'
f=(BASE/'valuation_base.bin').open('rb');mm=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
SMALL=struct.unpack_from('<Q',mm,0)[0]
PER_CANDIDATE=15.0;TOTAL_BUDGET=180.0;NODE_LIMIT=100_000

class Budget(Exception):pass
def alarm(signum,frame):raise Budget('wall-time budget')
signal.signal(signal.SIGALRM,alarm)

factors={};nodes=0;factor_calls=0;node_start=0;max_node=0
def fac(n):
    global factor_calls
    if n in factors:return factors[n]
    factor_calls+=1
    fs={int(p):int(e) for p,e in factorint(n).items()}
    assert prod(p**e for p,e in fs.items())==n
    assert all(isprime(p) for p in fs)
    factors[n]=fs
    return fs

@lru_cache(None)
def denominator(m):
    global nodes,max_node
    nodes+=1;max_node=max(max_node,m)
    if nodes-node_start>NODE_LIMIT:raise Budget('new dependency node budget')
    if m<4:return (0,0)
    fs=fac(m)
    if len(fs)==1 and next(iter(fs.values()))==1:return(0,0)
    ds=[1]
    for p,e in fs.items():
        old=ds[:];power=1
        for k in range(e):
            power*=p;ds.extend(d*power for d in old)
    s2=s3=0
    for d in sorted(ds):
        if 1<d<m:
            a,b=coefficient(d);s2+=a;s3+=b
    return s2,s3

@lru_cache(None)
def coefficient(n):
    if n<=SMALL:return struct.unpack_from('<ii',mm,8+8*n)
    a=n;v2=v3=0
    while a%2==0:a//=2;v2+=1
    while a%3==0:a//=3;v3+=1
    l2,l3=denominator(n-1);r2,r3=denominator(n+1)
    return v2-l2-r2,v3-l3-r3

def targets():
    data=json.loads((BASE/'smooth_candidates_47.json').read_text())
    out=[];seen=set()
    for r in data['candidates']:
        n=r['n'];seen.add(n)
        for x,key in ((n-1,'left_factors'),(n+1,'right_factors')):
            fs={int(p):e for p,e in r[key].items()}
            assert prod(p**e for p,e in fs.items())==x and all(isprime(p)for p in fs)
            factors[x]=fs
        out.append(dict(n=n,family='both neighbors 47-smooth'))
    # Pell x^2-2y^2=1 gives powerful neighboring integers, with factors
    # generally far below the full input size. Include all powers up to 1e18.
    x,y=3,2;k=1
    while x<=10**18:
        if x>100_000_000 and x not in seen:out.append(dict(n=x,family='Pell D=2',power=k));seen.add(x)
        x,y=3*x+4*y,2*x+3*y;k+=1
    return sorted(out,key=lambda r:r['n'])

def main():
    global node_start
    start=time.monotonic();records=[];todo=targets()
    for target in todo:
        elapsed=time.monotonic()-start
        if elapsed>=TOTAL_BUDGET:break
        t=time.monotonic();node_start=nodes;fc=factor_calls
        signal.setitimer(signal.ITIMER_REAL,min(PER_CANDIDATE,TOTAL_BUDGET-elapsed))
        record=dict(target)
        try:
            n=target['n'];a,b=denominator(n-1);c,d=denominator(n+1);s2=a+c;s3=b+d
            record.update(status='excluded' if s2 or s3 else 'joint-zero-needs-full-vector',s2=s2,s3=s3)
        except Budget as e:record.update(status='unresolved-budget',reason=str(e))
        finally:signal.setitimer(signal.ITIMER_REAL,0)
        record.update(seconds=time.monotonic()-t,new_denominator_nodes=nodes-node_start,new_factorizations=factor_calls-fc)
        records.append(record);print(json.dumps(record),flush=True)
        snapshot=dict(small_base=SMALL,per_candidate_seconds=PER_CANDIDATE,total_budget_seconds=TOTAL_BUDGET,node_budget=NODE_LIMIT,target_count=len(todo),records=records,elapsed=time.monotonic()-start,completed_denominator_cache=denominator.cache_info().currsize,completed_coefficient_cache=coefficient.cache_info().currsize)
        (BASE/'large_target_results.json').write_text(json.dumps(snapshot,indent=2)+'\n')
    print(json.dumps(dict(completed=len(records),targets=len(todo),excluded=sum(r['status']=='excluded'for r in records),joint_zero=sum(r['status']=='joint-zero-needs-full-vector'for r in records),budget_unresolved=sum(r['status']=='unresolved-budget'for r in records),elapsed=time.monotonic()-start)),flush=True)

if __name__=='__main__':main()
