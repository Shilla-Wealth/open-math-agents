"""Exact primewise residue-label search for the stronger3P obstruction.

Tracks exponent pairs (alpha,gamma) for product3^alpha*7^gamma separately.
A state contains residue modulo3^max(A+1,2)*7^C, parity, and digit presence.
At the same state a coordinatewise smaller label dominates a larger one.
The acceptance condition lcm(3P,9)|N is downward closed under this order.
"""
import heapq
import json
from math import prod
from pathlib import Path
import time


def search(A,C,*,digits=(3,7,9),odd=True,mixed=True,node_limit=200000,certificate=None):
    assert A>=0 and C>=0 and set(digits)<=set((3,7,9))
    M=3**max(A+1,2)*7**C
    labels={0:[(0,0)]};parents={};queue=[(0,0,0,0)];pops=0;started=time.monotonic()
    def accept(state,a,c):
        remainder=state//8;parity=(state//4)%2;mask=state%4
        present=mask==3 if mixed else mask!=0
        return present and (not odd or parity==1) and remainder%(3**max(a+1,2)*7**c)==0
    while queue:
        _,a,c,state=heapq.heappop(queue)
        if (a,c) not in labels.get(state,()):continue
        pops+=1
        if pops>node_limit:
            return dict(status='incomplete_node_limit',alpha_max=A,gamma_max=C,modulus=str(M),odd_length=odd,mixed=mixed,settled_labels=pops,seconds=time.monotonic()-started)
        if accept(state,a,c):
            word=[];key=(state,a,c)
            while key!=(0,0,0):
                previous,d=parents[key];word.append(str(d));key=previous
            word=''.join(reversed(word));n=int(word);p=prod(map(int,word));S=sum(map(int,word))
            assert p==3**a*7**c and n%(3*p)==0 and S%9==0
            return dict(status='auxiliary_claim_counterexample',alpha_max=A,gamma_max=C,word=word,product=str(p),sum=S,quotient=str(n//p),canonical_counterexample=n%(p*S)==0,seconds=time.monotonic()-started)
        rem=state//8;parity=(state//4)%2;mask=state%4
        for d in digits:
            aa=a+(1 if d==3 else 2 if d==9 else 0);cc=c+(d==7)
            if aa>A or cc>C:continue
            nxt=8*((10*rem+d)%M)+4*(1-parity)+(mask|(2 if d==7 else 1))
            old=labels.get(nxt,[])
            if any(x<=aa and y<=cc for x,y in old):continue
            labels[nxt]=[(x,y) for x,y in old if not(aa<=x and cc<=y)]+[(aa,cc)]
            parents[(nxt,aa,cc)]=((state,a,c),d)
            heapq.heappush(queue,(aa+cc,aa,cc,nxt))
    # A closed antichain family is a compact exact no-acceptance certificate.
    edge_checks=0
    for state,pairs in labels.items():
        rem=state//8;parity=(state//4)%2;mask=state%4
        for a,c in pairs:
            assert not accept(state,a,c)
            for d in digits:
                aa=a+(1 if d==3 else 2 if d==9 else 0);cc=c+(d==7)
                if aa>A or cc>C:continue
                nxt=8*((10*rem+d)%M)+4*(1-parity)+(mask|(2 if d==7 else 1))
                assert any(x<=aa and y<=cc for x,y in labels.get(nxt,()))
                edge_checks+=1
    if certificate is not None:
        cert=dict(kind='primewise_pareto_closed_invariant',alpha_max=A,gamma_max=C,modulus=str(M),digits=list(digits),odd_length=odd,mixed=mixed,labels=[[str(state),pairs] for state,pairs in sorted(labels.items())])
        Path(certificate).write_text(json.dumps(cert,separators=(',',':'))+'\n')
    return dict(status='exact_no_auxiliary_counterexample_in_exponent_box',alpha_max=A,gamma_max=C,modulus=str(M),digits=digits,odd_length=odd,mixed=mixed,settled_labels=pops,final_states=len(labels),final_labels=sum(map(len,labels.values())),checked_closure_edges=edge_checks,seconds=time.monotonic()-started,scope='All words whose digit product exponents fit this fixed box; not all exponent boxes.')

if __name__=='__main__':
    results=[]
    cases=[(7,4,(3,7,9),True,True),(12,3,(3,7,9),True,True),(2,50,(3,7,9),True,True),(3,30,(3,7,9),True,True),(20,0,(3,9),True,False),(20,0,(3,9),False,False)]
    for a,c,digits,odd,mixed in cases:
        cert='certificate-pareto-7-4.json' if (a,c)==(7,4) else None
        results.append(search(a,c,digits=digits,odd=odd,mixed=mixed,certificate=cert))
        Path('pareto-results.json').write_text(json.dumps(results,indent=2)+'\n')
        print(json.dumps(results[-1]),flush=True)
