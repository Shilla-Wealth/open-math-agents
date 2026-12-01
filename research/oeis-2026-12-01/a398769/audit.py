"""Independent arbitrary-precision checks for the A398769 checkpoint."""
import json
import re
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import prod
from pathlib import Path
import sys
import time

TAILS = ['', '5', '75', '375', '9375', '59375', '359375', '3359375', '93359375']

def small_check():
    out=[]
    for L in (1,3,5,7,9,11):
        raw=tail=filtered=productpass=witness=0
        for ds in product((3,5,7,9),repeat=L):
            raw+=1
            n=int(''.join(map(str,ds))); p=prod(ds); s=sum(ds); t=ds.count(5)
            if n%(5**t)==0:
                tail+=1
                if not any(d in (3,9) for d in ds) or s%9==0:
                    filtered+=1
                    productpass+=n%p==0
            witness+=n%(p*s)==0
        rec=dict(length=L,raw_words=raw,tail_compatible_words=tail,sum9_or_unmixed=filtered,digit_product_divides=productpass,witnesses=witness)
        print(rec,flush=True);out.append(rec)
    Path('independent-small-check.json').write_text(json.dumps(out,indent=2)+'\n')

@lru_cache(None)
def groups(length,max5):
    out=defaultdict(list)
    def rec(left,n,a,b,c,d):
        if left==0:out[(a,b,c,d)].append(n);return
        rec(left-1,n*10+3,a+1,b,c,d)
        if b<max5:rec(left-1,n*10+5,a,b+1,c,d)
        rec(left-1,n*10+7,a,b,c+1,d)
        rec(left-1,n*10+9,a,b,c,d+1)
    rec(length,0,0,0,0,0)
    return out

def mitm(L):
    """Independent meet-in-the-middle enumeration with Python big integers.

    Each half is grouped by its full digit-count vector. For a pair of groups,
    digit product and sum are constant. Hashing B*10^suffix mod product tests
    ALL pairs without visiting them one by one. Hash collisions retain every B.
    """
    t0=time.monotonic(); candidates=[]; pairs=0; probes=0
    for t,tail in enumerate(TAILS):
        if t>L:break
        ds=list(map(int,tail)); suff=int(tail or '0'); sc=tuple(ds.count(d) for d in (3,5,7,9))
        k=L-len(tail); needed=t-sc[1]
        if needed<0 or needed>k:continue
        al=k//2;bl=k-al; ca=10**(bl+t);cb=10**t
        for ac, av in groups(al,needed).items():
            for bc,bv in groups(bl,needed).items():
                if ac[1]+bc[1]!=needed:continue
                cnt=tuple(ac[i]+bc[i]+sc[i] for i in range(4))
                s=sum(c*d for c,d in zip(cnt,(3,5,7,9)))
                if cnt[0]+cnt[3] and s%9:continue
                p=3**cnt[0]*5**cnt[1]*7**cnt[2]*9**cnt[3]
                pairs+=1
                residues=defaultdict(list)
                for b in bv:residues[(b*cb)%p].append(b)
                for a in av:
                    probes+=1
                    for b in residues.get((-a*ca-suff)%p,()):
                        n=a*ca+b*cb+suff
                        assert len(str(n))==L and n%p==0
                        assert Counter(str(n))==Counter({str(d):c for d,c in zip((3,5,7,9),cnt) if c})
                        candidates.append(dict(n=n,product=p,sum=s,quotient=n//p,quotient_mod_sum=(n//p)%s,is_counterexample=n%(p*s)==0))
    result=dict(length=L,group_pairs=pairs,hash_probes=probes,product_candidates=candidates,seconds=time.monotonic()-t0)
    print(json.dumps(result),flush=True)
    Path(f'independent-mitm-{L}.json').write_text(json.dumps(result,indent=2)+'\n')
    return result

def sparse_check():
    hits=[]
    for L,j in [(7804535,7035855),(9505571,5916429),(9967021,3125595)]:
        r=1
        while (7*pow(10,L,7**r)-18*pow(10,j,7**r)-25)%7**r==0:r+=1
        hits.append(dict(length=L,other_five_position=j,valuation_7=r-1,required_valuation_7=L-2))
    small=[]
    for L in range(1,19,2):
        for j in range(3,L,6):
            n=7*(10**L-1)//9-2*(10**j+1)
            p=25*7**(L-2);s=7*L-4
            assert n%(p*s)!=0
            small.append(dict(length=L,j=j,remainder=n%(p*s)))
    out=dict(modulus=7**16,max_length=10000000,surviving_pairs=hits,small_lengths=small)
    Path('sparse-audit.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)

def collect():
    records=[]
    for line in Path('exhaustive-1-19.txt').read_text().splitlines():
        if line.startswith('EXHAUSTIVE_DONE '):
            record={k:(float(v) if k=='seconds' else int(v)) for k,v in re.findall(r'(\w+)=([\deE.+-]+)',line)}
            records.append(record)
    mitm_results=[json.loads(p.read_text()) for p in sorted(Path('.').glob('independent-mitm-*.json'))]
    Path('results.json').write_text(json.dumps(dict(exhaustive=records,sparse=json.loads(Path('sparse-audit.json').read_text()),independent_small=json.loads(Path('independent-small-check.json').read_text()),meet_in_middle=mitm_results),indent=2)+'\n')

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='mitm':
        for L in map(int,sys.argv[2:]):mitm(L)
    elif len(sys.argv)>1 and sys.argv[1]=='small':small_check()
    else:sparse_check();collect()
