"""Exact challenges to auxiliary A398769 lemmas (Python integers only).

This extends the checkpoint's count-group MITM idea to arbitrary parity,
records all product-divisible words and their excess prime valuations, and
separately checks the stronger and unproved quotient divisibility obstacles.
No run of this program proves a statement about all lengths.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
import json
from math import prod
from pathlib import Path
import time

DIGITS=(3,5,7,9)
TAILS=('', '5', '75', '375', '9375', '59375', '359375', '3359375', '93359375')

def valuation(n,p):
    assert n>0 and p>=2
    v=0
    while n%p==0:
        n//=p;v+=1
    return v

def record(n):
    ds=list(map(int,str(n)));p=prod(ds);s=sum(ds)
    assert set(ds)<=set(DIGITS) and n%p==0
    q=n//p
    return dict(n=str(n),length=len(ds),counts={str(d):ds.count(d) for d in DIGITS},product=str(p),sum=s,quotient=str(q),v3_n=valuation(n,3),v3_product=valuation(p,3),v3_sum=valuation(s,3),v7_n=valuation(n,7),v7_product=valuation(p,7),q_mod_3=q%3,q_mod_9=q%9,q_mod_sum=q%s,counterexample=n%2==1 and q%s==0)

@lru_cache(None)
def groups(length,max5):
    out=defaultdict(list)
    def go(left,n,a,b,c,d):
        if not left:
            out[(a,b,c,d)].append(n);return
        go(left-1,n*10+3,a+1,b,c,d)
        if b<max5:go(left-1,n*10+5,a,b+1,c,d)
        go(left-1,n*10+7,a,b,c+1,d)
        go(left-1,n*10+9,a,b,c,d+1)
    go(length,0,0,0,0,0)
    return out

def mitm(L,sum_mod=3):
    """Exhaust every word with P|N and sum divisible by sum_mod.

    sum_mod=3 loses no P-divisible mixed word but may lose unmixed words;
    unmixed words are always retained explicitly. sum_mod=9 instead targets
    q divisible by3 for the mixed branch and is also the canonical necessary
    sum filter. Use sum_mod=1 for no sum restriction.
    """
    assert L>=1 and sum_mod in (1,3,9)
    t0=time.monotonic();hits=[];pairs=probes=0
    for t,tail in enumerate(TAILS):
        if t>L:break
        ds=list(map(int,tail));suffix=int(tail or 0)
        tc=tuple(ds.count(d) for d in DIGITS)
        missing=t-tc[1];left=L-t
        if not 0<=missing<=left:continue
        al=left//2;bl=left-al;ma=10**(bl+t);mb=10**t
        for ac,av in groups(al,missing).items():
            for bc,bv in groups(bl,missing).items():
                if ac[1]+bc[1]!=missing:continue
                counts=tuple(ac[i]+bc[i]+tc[i] for i in range(4))
                s=sum(d*c for d,c in zip(DIGITS,counts))
                if counts[0]+counts[3] and s%sum_mod:continue
                p=prod(d**c for d,c in zip(DIGITS,counts))
                pairs+=1
                # Every B with a colliding residue is kept; no probabilistic hash.
                residues=defaultdict(list)
                for b in bv:residues[b*mb%p].append(b)
                for a in av:
                    probes+=1
                    for b in residues.get((-a*ma-suffix)%p,()):
                        n=a*ma+b*mb+suffix
                        assert len(str(n))==L
                        assert Counter(str(n))==Counter({str(d):c for d,c in zip(DIGITS,counts) if c})
                        hits.append(record(n))
        # Half-word groups are regenerated per suffix if they would otherwise
        # accumulate large duplicate caches. This changes only speed/memory.
        groups.cache_clear()
    result=dict(method='count_group_mitm',length=L,sum_mod_filter=sum_mod,product_candidates=hits,group_pairs=pairs,hash_probes=probes,seconds=time.monotonic()-t0)
    return result

def threes_nines(max_length):
    results=[]
    for L in range(1,max_length+1):
        maxv=-1;maxn=None;bestdef=None;bestdefn=None;hits=[]
        for ds in product((3,9),repeat=L):
            n=0
            for d in ds:n=10*n+d
            v=valuation(n,3);need=L+ds.count(9)
            if v>maxv:maxv,maxn=v,n
            if bestdef is None or need-v<bestdef:bestdef,bestdefn=need-v,n
            if v>=need:hits.append(record(n))
        results.append(dict(length=L,words=2**L,max_v3=maxv,max_v3_example=str(maxn),min_product_valuation_deficit=bestdef,min_deficit_example=str(bestdefn),product_candidates=hits))
    return dict(method='complete_3_9_words',results=results)

def independent_brute(max_length):
    out=[]
    for L in range(1,max_length+1):
        hits=[]
        for ds in product(DIGITS,repeat=L):
            n=int(''.join(map(str,ds)))
            if n%prod(ds)==0:hits.append(record(n))
        out.append(dict(length=L,words=4**L,product_candidates=hits))
    return dict(method='independent_brute',results=out)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=('mitm','three_nine','brute'));ap.add_argument('lengths',nargs='+',type=int);ap.add_argument('--sum-mod',type=int,default=3);ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    if args.mode=='mitm':
        result=[]
        for L in args.lengths:
            result.append(mitm(L,args.sum_mod))
            if args.output:args.output.write_text(json.dumps(result,indent=2)+'\n')
            print(json.dumps({'completed_length':L,'product_candidates':len(result[-1]['product_candidates']),'seconds':result[-1]['seconds']}),flush=True)
    elif args.mode=='three_nine':result=threes_nines(max(args.lengths))
    else:result=independent_brute(max(args.lengths))
    text=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(text)
    print(text,flush=True)
