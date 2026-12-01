"""Independent arbitrary-precision verifier for smooth_attack.cpp output."""
from collections import Counter
import json
from math import prod
from pathlib import Path
import sys
from attack import record
rows=0;alphabet_hits=[];product_hits=[];counterexamples=[];duplicates=0;seen=set()
for line in Path(sys.argv[1]).read_text().splitlines():
    h,a,b,c,residue=map(int,line.split());rows+=1
    n=h*3**a*5**b*7**c
    assert n%10**12==residue
    ds=str(n)
    if set(ds)<=set('3579'):
        digits=list(map(int,ds));p=prod(digits);s=sum(digits)
        rec=dict(n=ds,h=h,exponent3=a,exponent5=b,exponent7=c,length=len(ds),counts=dict(Counter(ds)),sum=s,product=str(p),product_divides=n%p==0,full_product_sum_divides=n%(p*s)==0)
        alphabet_hits.append(rec)
        if n%p==0:
            rr=record(n);rr.update(h=h,exponent3=a,exponent5=b,exponent7=c)
            product_hits.append(rr)
            if n%(p*s)==0:counterexamples.append(rr)
        if n in seen:duplicates+=1
        seen.add(n)
result=dict(method='exact_structured_multiplicative_family',checked_suffix_rows=rows,alphabet_hits=alphabet_hits,product_hits=product_hits,counterexamples=counterexamples,duplicate_hits=duplicates)
Path(sys.argv[2]).write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(checked_suffix_rows=rows,alphabet_hit_count=len(alphabet_hits),product_hits=product_hits,counterexamples=counterexamples,duplicate_hits=duplicates),indent=2))
