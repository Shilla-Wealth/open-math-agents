"""Independent checker for a primewise closed antichain certificate.

No search and no Dijkstra/Pareto implementation is imported.
"""
import json
from pathlib import Path
import sys

def verify(path):
    data=json.loads(Path(path).read_text());A=data['alpha_max'];C=data['gamma_max'];M=int(data['modulus']);digits=data['digits']
    assert data['kind']=='primewise_pareto_closed_invariant'
    assert M==3**max(A+1,2)*7**C and A>=0 and C>=0
    assert set(digits)<=set((3,7,9)) and digits
    states={int(k):[tuple(pair) for pair in pairs] for k,pairs in data['labels']}
    assert len(states)==len(data['labels']) and (0,0) in states[0]
    checks=0
    for state,pairs in states.items():
        assert 0<=state<8*M and pairs
        rem=state//8;parity=state//4%2;mask=state%4
        for a,c in pairs:
            assert 0<=a<=A and 0<=c<=C
            present=(mask==3) if data['mixed'] else mask!=0
            if present and (not data['odd_length'] or parity==1):
                assert rem%(3**max(a+1,2)*7**c)!=0
            for d in digits:
                aa=a+(1 if d==3 else 2 if d==9 else 0);cc=c+int(d==7)
                if aa>A or cc>C:continue
                target=8*((10*rem+d)%M)+4*(1-parity)+(mask|(2 if d==7 else 1))
                assert any(x<=aa and y<=cc for x,y in states.get(target,()))
                checks+=1
    return dict(certificate=Path(path).name,status='independently_verified_closed_primewise_invariant',alpha_max=A,gamma_max=C,states=len(states),labels=sum(map(len,states.values())),checked_closure_edges=checks,conclusion='No accepted word in this exponent box; not an unrestricted A398769 proof.')

if __name__=='__main__':
    rows=[verify(p) for p in sys.argv[1:]]
    Path('pareto-verification.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(json.dumps(rows,indent=2))
