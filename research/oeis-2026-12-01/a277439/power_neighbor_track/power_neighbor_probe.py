"""Targeted search for own-prime cancellation in D(P**k), k>=4.

Only cases with P**k-2 or P**k+2 prime are retained, so the corresponding
neighboring-product question is exactly D(P**k)=1. A zero own-prime
coordinate is a filter, not a counterexample. Work is explicitly bounded.
"""
from functools import lru_cache
from math import prod
from pathlib import Path
from contextlib import contextmanager
import argparse,json,signal,time
from sympy import factorint,isprime,primerange

BASE=Path(__file__).resolve().parent

class BudgetExceeded(Exception):pass

@contextmanager
def timeout(seconds):
    def alarm(*_):raise BudgetExceeded('wall_time')
    old=signal.signal(signal.SIGALRM,alarm)
    signal.setitimer(signal.ITIMER_REAL,seconds)
    try:yield
    finally:
        signal.setitimer(signal.ITIMER_REAL,0)
        signal.signal(signal.SIGALRM,old)

@lru_cache(None)
def factors(n):
    fs=tuple(sorted((int(p),int(e)) for p,e in factorint(n).items()))
    assert prod(p**e for p,e in fs)==n and all(isprime(p) for p,e in fs)
    return fs

@lru_cache(None)
def divisors(n):
    ds=[1]
    for p,e in factors(n):
        old=ds[:];power=1
        for _ in range(e):
            power*=p;ds.extend(d*power for d in old)
    return tuple(sorted(d for d in ds if 1<d<n))

def vp(n,p):
    out=0
    while n and n%p==0:out+=1;n//=p
    return out

def evaluate_terms(indices,p,node_limit):
    expanded=0;pruned=0
    @lru_cache(None)
    def e(n):
        nonlocal expanded,pruned
        if n<p:pruned+=1;return 0
        lo=n//(p+1)+1;hi=(n-1)//(p-1)
        if lo>hi:pruned+=1;return 0
        if n+1<2*p:return vp(n,p)
        expanded+=1
        if expanded>node_limit:raise BudgetExceeded('expanded_nodes')
        return vp(n,p)-sum(e(d) for d in divisors(n-1))-sum(e(d) for d in divisors(n+1))
    values=[e(n) for n in indices]
    return {'value':sum(values),'term_values':values,'expanded_nodes':expanded,'pruned_nodes':pruned,'cached_values':e.cache_info().currsize}

def candidate_primes(indices):
    out=set()
    for x in indices:
        for z in (x-1,x+1):
            if z<4:continue
            fs=factors(z)
            if len(fs)==1 and fs[0][1]==1:continue
            out.update(p for p,e in fs)
    return sorted(out,reverse=True)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime-limit',type=int,default=5000)
    ap.add_argument('--n-limit',type=int,default=10**18)
    ap.add_argument('--case-seconds',type=float,default=.5)
    ap.add_argument('--total-seconds',type=float,default=90)
    ap.add_argument('--node-limit',type=int,default=8000)
    ap.add_argument('--max-cases',type=int,default=300)
    ap.add_argument('--output',default='power_neighbor_results.jsonl')
    args=ap.parse_args();start=time.monotonic()
    cases=[]
    for p in primerange(3,args.prime_limit+1):
        p=int(p);m=p**4;k=4
        while m+1<args.n_limit:
            neighbors=[m+s for s in(-2,2) if isprime(m+s)]
            if neighbors:cases.append((m,p,k,neighbors))
            m*=p;k+=1
    cases.sort();rows=[]
    path=BASE/args.output
    with path.open('w') as f:
        for m,p,k,neighbors in cases:
            if len(rows)>=args.max_cases or time.monotonic()-start>=args.total_seconds:break
            indices=[p**j for j in range(1,k)]
            row={'m':m,'base_prime':p,'power':k,'prime_other_neighbors':neighbors,'target_n':[int((m+q)//2) for q in neighbors],'indices':indices,'status':'pending','trials':[]}
            try:
                with timeout(args.case_seconds):
                    own=evaluate_terms(indices,p,args.node_limit)
                row['own_prime']=own
                if own['value']:
                    row['status']='excluded_by_own_prime'
                else:
                    row['status']='own_prime_cancels'
                    with timeout(args.case_seconds):candidates=candidate_primes(indices)
                    row['candidate_primes']=candidates
                    for q in candidates[:12]:
                        if q==p:continue
                        try:
                            with timeout(args.case_seconds):v=evaluate_terms(indices,q,args.node_limit)
                            row['trials'].append({'p':q,**v})
                            if v['value']:
                                row['status']='excluded_after_own_prime_cancellation';break
                        except BudgetExceeded as ex:
                            row['trials'].append({'p':q,'budget':str(ex)})
                    else:row['status']='needs_escalation'
            except BudgetExceeded as ex:
                row['status']='budget_limited';row['budget']=str(ex)
            row['elapsed_total']=time.monotonic()-start
            rows.append(row);f.write(json.dumps(row)+'\n');f.flush()
    summary={'configuration':vars(args),'eligible_cases':len(cases),'processed_cases':len(rows),'total_seconds':time.monotonic()-start,'status_counts':{s:sum(r['status']==s for r in rows) for s in sorted({r['status'] for r in rows})},'own_prime_cancellation_cases':[r['m'] for r in rows if r.get('own_prime',{}).get('value')==0],'unprocessed_cases':len(cases)-len(rows),'limitations':'Explicit wall-time and node budgets apply. A zero at selected primes is not a counterexample. k=3 excluded from the search because the proved square valuation formula already gives v_P(D(P^3))>0.'}
    path.with_suffix('.summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary))

if __name__=='__main__':main()
