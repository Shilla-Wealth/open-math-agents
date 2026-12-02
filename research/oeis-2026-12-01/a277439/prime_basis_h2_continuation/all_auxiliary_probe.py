from mixed_probe import coord
from pathlib import Path
import sympy as s,json,time

def main():
    cases=[]
    for q in s.primerange(11,100000):
        fs=s.factorint((q*q+1)//2)
        if len(fs)!=2 or sum(fs.values())!=2:continue
        r,p=sorted(fs)
        if r==5 or p<=q:continue
        m=p*q*q
        opp=[m+d for d in(-2,2) if s.isprime(m+d)]
        if opp:cases.append((int(r),int(p),int(q),list(map(int,opp))))
    print('Candidates',len(cases),flush=True)
    out=[];start=time.time()
    for r,p,q,opp in cases:
        b=coord(q);terms=[b(d) for d in (q,p,q*q,p*q)]
        row=dict(r=r,p=p,q=q,m=p*q*q,opposite_primes=opp,terms=terms,small_sum=sum(terms),seconds=time.time()-start)
        print(json.dumps(row),flush=True);out.append(row)
        Path(__file__).with_name('all_auxiliary_probe.json').write_text(json.dumps(out,indent=2)+'\n')
        if sum(terms)==0:
            bp=coord(p);print('LARGE',[bp(d) for d in(q,p,q*q,p*q)],flush=True)
            break
if __name__=='__main__':main()
