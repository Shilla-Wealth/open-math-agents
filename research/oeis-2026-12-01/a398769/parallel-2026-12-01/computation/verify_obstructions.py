"""Exact certificates showing why one prime alone cannot prove A398769."""
from math import prod
from pathlib import Path
import json
from attack import valuation

out=[]
for n,which in [(33777,3),(97335,7),(39755559375,3),(77737755375,3)]:
    ds=list(map(int,str(n)));p=prod(ds);s=sum(ds)
    a=ds.count(3)+2*ds.count(9);b=ds.count(5);c=ds.count(7)
    assert n%2==1 and len(ds)%2==1 and 1 not in ds
    assert set(ds)<=set((3,5,7,9)) and s%9==0
    divisor=(3**a if which==3 else 7**c)*5**b*s
    assert n%divisor==0
    assert n%(p*s)!=0
    out.append(dict(n=str(n),product=str(p),sum=s,digit3_exponent=a,digit5_exponent=b,digit7_exponent=c,satisfied_prime=which,satisfied_divisor=str(divisor),exact_quotient=str(n//divisor),v3_n=valuation(n,3),v3_required=valuation(p*s,3),v7_n=valuation(n,7),v7_required=valuation(p*s,7),full_remainder=str(n%(p*s)),original_counterexample=False))

# Multiplicative subgroup modulo20 for integers smooth over3and7.
G={1,3,7,9}
assert all(3*x%20 in G and 7*x%20 in G for x in G)
last_two_residues={10*t+u for t in (3,7,9) for u in (3,7,9)}
last_two_residues={x%20 for x in last_two_residues}
assert last_two_residues=={13,17,19} and G.isdisjoint(last_two_residues)
report=dict(one_prime_obstructions=out,smooth_mod20=dict(subgroup=sorted(G),multidigit_3_7_9_word_residues=sorted(last_two_residues),disjoint=True),scope='Exact small certificates and a finite residue-group verification. The original conjecture remains open.')
Path('obstructions.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
