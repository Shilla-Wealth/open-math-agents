"""Exact all-own-coordinate filter for m=P^2 Q from saved full vectors.

Requires P^2 and P*Q within the precomputed range. Focuses on m beyond the
contiguous own-coordinate filter; does not claim all m below max(m).
"""
from pathlib import Path
import json,pickle,time
from sympy import isprime
BASE=Path(__file__).parent
start=time.monotonic()
N,spf,divs,c,D,logs=pickle.load(open('/workspace/scratch/d850dbad56ba/a277439-research/state.pickle','rb'))
ps=[p for p in range(3,N+1) if spf[p]==p]
eligible=0;single_zero=0;records=[];maxm=0
for p in ps:
    if p*p>N:break
    for q in ps:
        if p*q>N:break
        if q==p or q>p*p:continue
        m=p*p*q
        if m<=200000:continue
        neighbors=[m+s for s in(-2,2) if isprime(m+s)]
        if not neighbors:continue
        eligible+=1;maxm=max(maxm,m)
        indices=[p,p*p,q,p*q]
        vp=sum(c[x].get(p,0) for x in indices)
        vq=sum(c[x].get(q,0) for x in indices)
        single_zero+=vp==0 or vq==0
        if vp or vq:continue
        full={}
        for x in indices:
            for r,e in c[x].items():full[r]=full.get(r,0)+e
        full={r:e for r,e in full.items() if e}
        r=max(full) if full else None
        records.append({'m':m,'P':p,'Q':q,'indices':indices,'prime_other_neighbors':neighbors,'D_vector':full,'witness':{'p':r,'valuation':full[r]} if r else None})
out={'source_vector_bound':N,'m_min_exclusive':200000,'P_Q_odd_distinct_primes':True,'additional_restrictions':'P^2 <=50000; P*Q<=50000; Q<=P^2; at least one of m±2 prime','eligible_cases':eligible,'largest_eligible_m':maxm,'at_least_one_own_coordinate_zero':single_zero,'all_own_coordinates_zero_records':records,'seconds':time.monotonic()-start,'scope':'A parameter grid, not a contiguous range.'}
(BASE/'balanced_grid_filter.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
