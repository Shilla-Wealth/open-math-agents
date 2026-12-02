from mixed_probe import coord
from pathlib import Path
import sympy as s,json,time

def main():
    params=(13,17,29,37,41,53,61,73,89,97)
    cases=[]
    for r in params:
        for q in s.primerange(2*r+1,10000):
            if (q*q+1)%(2*r):continue
            p=(q*q+1)//(2*r)
            if p<=q or not s.isprime(p):continue
            m=p*q*q
            primes=[m+d for d in(-2,2) if s.isprime(m+d)]
            if primes:cases.append((int(r),int(p),int(q),list(map(int,primes))))
    cases.sort(key=lambda x:x[2])
    print('candidates',len(cases),flush=True)
    out=[];start=time.time()
    for r,p,q,opp in cases:
        b=coord(q); terms=[b(d) for d in(q,p,q*q,p*q)]
        row=dict(r=r,p=p,q=q,m=p*q*q,opposite_primes=opp,terms=terms,small_sum=sum(terms),seconds=time.time()-start)
        out.append(row);print(json.dumps(row),flush=True)
        Path(__file__).with_name('generalized_probe.json').write_text(json.dumps(out,indent=2)+'\n')
        if not sum(terms):
            bp=coord(p);print('LARGE', [bp(d) for d in(q,p,q*q,p*q)],flush=True)
            break
if __name__=='__main__':main()
