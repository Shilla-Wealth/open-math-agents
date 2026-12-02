"""Standard-library complete Lucas primality certificate verifier."""
from pathlib import Path
from math import gcd,prod
import json

def verify(path=None):
    path=Path(path) if path else Path(__file__).with_name('prime_certificate.json')
    obj=json.loads(path.read_text())
    rows=obj['certificates']
    assert len({r['prime'] for r in rows})==len(rows)
    proven=set()
    for row in sorted(rows,key=lambda x:x['prime']):
        n=row['prime']
        assert isinstance(n,int) and n>=2
        if n==2:
            assert row=={'prime':2};proven.add(2);continue
        factors=row['factors_n_minus_one'];a=row['base']
        assert n%2==1 and 1<a<n
        assert len({q for q,e in factors})==len(factors)
        assert all(q in proven and isinstance(e,int) and e>=1 for q,e in factors)
        assert prod(q**e for q,e in factors)==n-1
        assert pow(a,n-1,n)==1
        assert all(gcd(pow(a,(n-1)//q,n)-1,n)==1 for q,e in factors)
        proven.add(n)
    assert all(n in proven for n in obj['roots'])
    return {'verified_prime_roots':obj['roots'],'certificate_nodes':len(rows),'method':'complete recursive Lucas criterion; integer modular powers and gcd only'}
if __name__=='__main__':print(json.dumps(verify(),indent=2))
