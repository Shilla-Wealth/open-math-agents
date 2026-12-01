"""Independent checker for finite product-potential certificates.

Does not import or execute Dijkstra. The edge inequalities prove the bound
for every finite accepted word by induction on its length.
"""
import json
from math import prod
from pathlib import Path
import sys

def verify(path):
    data=json.loads(Path(path).read_text());M=data['modulus'];digits=data['digits'];C=int(data['lower_bound']);mask=data['required_mask']
    assert data['kind']=='multiplicative_potential' and M>0 and C>0
    assert set(digits)<=set((3,7,9)) and digits
    rows=data['below_cap'];D={int(k):int(v) for k,v in rows}
    assert len(D)==len(rows) and all(0<=k<8*M and 0<v<C for k,v in D.items())
    assert D.get(0,C)==1
    targets=[4+mask] if data['odd_length'] else [mask,4+mask]
    assert all(D.get(t,C)==C for t in targets)
    checks=0
    for state,u in D.items():
        remainder=state//8;parity=(state//4)%2;presence=state%4
        for d in digits:
            nxt=8*((10*remainder+d)%M)+4*(1-parity)+(presence|(2 if d==7 else 1))
            assert D.get(nxt,C)<=d*u
            checks+=1
    # All omitted states have potential C. Their outgoing inequalities
    # follow from every potential <=C and every appended digit >=3.
    word=data['witness'];ds=list(map(int,word));n=int(word)
    assert ds and set(ds)<=set(digits) and prod(ds)==C and n%M==0
    assert not data['odd_length'] or len(ds)%2==1
    observed_mask=(1 if any(d in (3,9) for d in ds) else 0)|(2 if 7 in ds else 0)
    assert observed_mask==mask
    return dict(certificate=Path(path).name,status='independently_verified_exact_global_minimum_for_fixed_modulus',modulus=M,minimum_product=str(C),witness=word,listed_potential_states=len(D),edge_inequalities_checked=checks,scope='All lengths in the stated language for this fixed modulus; not A398769.')

if __name__=='__main__':
    rows=[verify(p) for p in sys.argv[1:]]
    Path('potential-verification.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(json.dumps(rows,indent=2))
