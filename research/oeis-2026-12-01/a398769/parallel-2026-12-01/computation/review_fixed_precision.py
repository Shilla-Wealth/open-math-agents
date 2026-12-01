"""Independent light check of root's huge symbolic fixed-precision words.

Uses modular division for the repunit and binomial/hockey-stick expansion
for the sparse geometric sum, not root's binary-concatenation routine.
No enormous integer or decimal word is constructed.
"""
from math import comb
from pathlib import Path
import json

def repunit_mod(length,q):
    r=pow(10,length,9*q)
    assert (r-1)%9==0
    return ((r-1)//9)%q

def sparse_sum_mod(spacing,count,p,e):
    q=p**e
    u=(pow(10,spacing,q)-1)%q
    total=0;power=1
    for k in range(e+1):
        total=(total+comb(count,k+1)*power)%q
        power=power*u%q
        if power==0:return total
    raise AssertionError('p divides10^spacing-1, so terms should vanish by exponent e')

data=json.loads(Path('../fixed_precision_results.json').read_text())
checks=[]
for x in data['fixed_precision_examples']:
    L=x['length'];h=x['spacing'];m=x['count_7']
    assert L==h*(2*int(x['modulus'])-1)+1
    assert x['count_3']==L-m and 0<=(m-1)*h<L
    assert x['digit_sum']==3*L+4*m
    for p in (3,7):
        e=x['actual_valuations'][str(p)]
        vals=[]
        for exponent in (e,e+1):
            q=p**exponent
            nmod=(3*repunit_mod(L,q)+4*sparse_sum_mod(h,m,p,exponent))%q
            vals.append(nmod)
        assert vals[0]==0 and vals[1]!=0
        checks.append(dict(precision_3=x['precision_3'],precision_7=x['precision_7'],length=L,prime=p,valuation=e,residue_mod_next_power=vals[1],method='modular repunit division and hockey-stick binomial sum'))
Path('review-fixed-precision.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
