"""Challenge2*v3(N)<=S(N)/3+1 for decimal words on{3,9}.

NormalizeN/3 to a word on{1,3}; retain additive costs1,3 corresponding to
original digits3,9. Exact Dijkstra minimizes S(N)/3 over all lengths at a
fixed3-adic threshold. No unrestricted inequality is assumed.
"""
import heapq
import json
from pathlib import Path
import time

def valuation(n,p):
    out=0
    while n and n%p==0:n//=p;out+=1
    return out

def solve(r,node_limit=300000):
    assert r>=1
    M=3**(r-1)
    # Initial state0 is separate; started states have index2*residue+1.
    dist={0:0};parents={};heap=[(0,0)];count=0;t=time.monotonic()
    while heap:
        cost,state=heapq.heappop(heap)
        if dist[state]!=cost:continue
        count+=1
        if count>node_limit:return dict(status='incomplete_node_limit',required_v3=r,popped=count)
        if state==1:
            chars=[];cur=state
            while cur:
                previous,d=parents[cur];chars.append(str(3*d));cur=previous
            word=''.join(reversed(chars));n=int(word);S=sum(map(int,word));v=valuation(n,3)
            assert v>=r and S==3*cost
            below={s:w for s,w in dist.items() if w<cost}
            for st,w in below.items():
                rem=st//2
                for d in (1,3):
                    nxt=2*((10*rem+d)%M)+1
                    assert below.get(nxt,cost)<=w+d
            assert below.get(0,cost)==0 and below.get(1,cost)==cost
            return dict(status='exact_minimum',required_v3=r,minimum_digit_sum_over_three=cost,threshold_2r_minus1=2*r-1,word=word,length=len(word),actual_v3=v,sum=S,inequality_holds_for_witness=2*v<=cost+1,required_threshold_holds=cost>=2*r-1,settled_states=count,potential_states=len(below),seconds=time.monotonic()-t)
        rem=state//2
        for d in (1,3):
            nxt=2*((10*rem+d)%M)+1;nc=cost+d
            if nc<dist.get(nxt,nc+1):
                dist[nxt]=nc;parents[nxt]=(state,d);heapq.heappush(heap,(nc,nxt))
    raise AssertionError('unreachable')

if __name__=='__main__':
    rows=[]
    for r in range(1,15):
        x=solve(r);rows.append(x)
        Path('additive-three-nine-results.json').write_text(json.dumps(rows,indent=2)+'\n')
        print(json.dumps(x),flush=True)
        if x.get('inequality_holds_for_witness') is False:
            break
