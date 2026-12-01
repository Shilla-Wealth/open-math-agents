"""Minimum digit-product paths in a finite residue automaton.

Vertices encode (remainder modulo M, length parity, digit-class presence).
Appending d has multiplicative edge cost d. Dijkstra ordering uses exact
integer products, not floating point logarithms. For a fixed modulus this
minimizes product over words of ALL lengths. That is a finite-modulus
statement, not an unrestricted A398769 theorem.
"""
import argparse
import heapq
import json
from math import prod
from pathlib import Path
import time


def val(n,p):
    ans=0
    while n and n%p==0:n//=p;ans+=1
    return ans


def solve(modulus,digits=(3,7,9),odd=True,mixed=True,node_limit=500000,certificate=None):
    assert modulus>=1 and set(digits)<=set((3,7,9))
    required=3 if mixed else 1
    def encode(r,parity,mask):return (r*2+parity)*4+mask
    def decode(state):
        mask=state%4;state//=4;return state//2,state%2,mask
    dist={0:1};parent={};heap=[(1,0)];popped=0;started=time.monotonic()
    while heap:
        cost,u=heapq.heappop(heap)
        if dist[u]!=cost:continue
        popped+=1
        if popped>node_limit:
            return dict(status='incomplete_node_limit',modulus=modulus,digits=digits,odd_length=odd,mixed=mixed,popped=popped,seconds=time.monotonic()-started)
        r,parity,mask=decode(u)
        if r==0 and mask==required and (not odd or parity==1):
            word=[];state=u
            while state:
                previous,d=parent[state];word.append(str(d));state=previous
            word=''.join(reversed(word));n=int(word);p=prod(map(int,word))
            assert n%modulus==0 and p==cost and len(word)%2==parity
            assert (not odd or len(word)%2==1) and (not mixed or ('7' in word and any(d in word for d in '39')))
            # Capped shortest-path distances certify a global lower bound:
            # potential(v)<=d*potential(u) on every append edge.
            # Nonlisted states have potential=cost. Only a state below cost
            # can make an edge inequality nontrivial.
            below={k:v for k,v in dist.items() if v<cost}
            edge_checks=0
            for st,pot in below.items():
                rr,pp,mm=decode(st)
                for d in digits:
                    vv=encode((10*rr+d)%modulus,1-pp,mm|(2 if d==7 else 1))
                    assert below.get(vv,cost)<=d*pot
                    edge_checks+=1
            assert below.get(0,cost)==1 and below.get(u,cost)==cost
            if certificate is not None:
                cert=dict(kind="multiplicative_potential",modulus=modulus,digits=list(digits),odd_length=odd,required_mask=required,lower_bound=str(cost),witness=word,below_cap=[[state,str(value)] for state,value in sorted(below.items())])
                Path(certificate).write_text(json.dumps(cert,separators=(",",":"))+"\n")
            v3=val(n,3);v7=val(n,7);smooth=3**v3*7**v7
            return dict(status='exact_minimum',modulus=modulus,digits=digits,odd_length=odd,mixed=mixed,word=word,length=len(word),product=str(p),product_exponents=dict(v3=val(p,3),v7=val(p,7)),actual_valuations=dict(v3=v3,v7=v7),smooth_part=str(smooth),smooth_part_exceeds_product=smooth>p,quotient_if_product_divides=str(n//p) if n%p==0 else None,canonical_counterexample=n%(p*sum(map(int,word)))==0,settled_states=popped,below_optimum_potential_states=len(below),checked_potential_edges=edge_checks,seconds=time.monotonic()-started)
        for d in digits:
            v=encode((10*r+d)%modulus,1-parity,mask|(2 if d==7 else 1))
            new=cost*d
            if new<dist.get(v,new+1):
                dist[v]=new;parent[v]=(u,d);heapq.heappush(heap,(new,v))
    raise AssertionError('No accepted word reachable')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('moduli',nargs='+',type=int);ap.add_argument('--three-nine',action='store_true');ap.add_argument('--either-parity',action='store_true');ap.add_argument('--node-limit',type=int,default=500000);ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    results=[]
    for m in args.moduli:
        results.append(solve(m,digits=(3,9) if args.three_nine else (3,7,9),odd=not args.either_parity,mixed=not args.three_nine,node_limit=args.node_limit))
        args.output.write_text(json.dumps(results,indent=2)+'\n')
        print(json.dumps(results[-1]),flush=True)
