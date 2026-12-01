"""Exact carry transducers for multiplication inside the digit alphabet13.

For a fixed positive multiplier k, explore every reachable multiplication
carry when both input and output digits lie in {1,3}. A completed closed
graph with no accepting carry proves there is no positive A of ANY length
such that A and k*A both use only digits1,3. A node cap proves nothing.
Accepted paths are reconstructed and checked with full Python integers.
"""

import argparse
from collections import deque
import heapq
import json
from pathlib import Path
import time

DIGITS = (1,3)


def digit_sum(n):
    return sum(map(int,str(n)))


def valuation(n,p):
    assert n > 0
    r = 0
    while n%p == 0:
        n//=p;r+=1
    return r


def accepting(carry):
    return carry == 0 or set(str(carry)) <= {"1","3"}


def transitions(k,carry):
    out = []
    for a in DIGITS:
        value = k*a+carry
        b = value%10
        if b in DIGITS:
            out.append((a,b,value//10))
    return out


def analyze(k,node_limit=10000,certificate=None,return_states=False):
    started = time.monotonic()
    assert k > 0
    first = transitions(k,0)
    reached = {carry for _,_,carry in first}
    todo = deque(reached)
    graph = {}
    while todo:
        carry = todo.popleft()
        edges = transitions(k,carry)
        graph[carry] = edges
        for _,_,target in edges:
            assert 0 <= target <= k//3
            if target not in reached:
                reached.add(target)
                todo.append(target)
                if len(reached) > node_limit:
                    return dict(status="incomplete_node_limit",reachable_states_at_stop=len(reached),
                                node_limit=node_limit,seconds=time.monotonic()-started)
    accepted = [c for c in reached if accepting(c)]
    if not accepted:
        if certificate is not None:
            data = dict(kind="closed_nonaccepting_multiplication_carry_set",multiplier=str(k),
                        digits=list(DIGITS),states=list(map(str,sorted(reached))))
            Path(certificate).write_text(json.dumps(data,separators=(",",":"))+"\n")
        result = dict(status="exact_no_digit_safe_multiple_for_any_input_length",
                    reachable_states=len(reached),edges=sum(map(len,graph.values())),
                    certificate=certificate,seconds=time.monotonic()-started)
        if return_states:
            result["closed_states"] = list(map(str,sorted(reached)))
        return result
    # Exact minimum OUTPUT digit sum over all accepted paths. The source
    # before any input digit is separate from carry0 reached by a word.
    distances = {}
    parents = {}
    heap = []
    for a,b,c in first:
        if b < distances.get(c,b+1):
            distances[c] = b;parents[c] = (None,a,b)
            heapq.heappush(heap,(b,c))
    best = None
    while heap:
        cost,c = heapq.heappop(heap)
        if cost != distances[c]:
            continue
        if accepting(c):
            total = cost+digit_sum(c)
            if best is None or total < best[0]:
                best = total,c
        for a,b,target in graph[c]:
            new = cost+b
            if new < distances.get(target,new+1):
                distances[target] = new;parents[target] = (c,a,b)
                heapq.heappush(heap,(new,target))
    assert best is not None
    output_cost,terminal = best
    inputs=[];outputs=[];c=terminal
    while c is not None:
        previous,a,b = parents[c]
        inputs.append(str(a));outputs.append(str(b));c=previous
    # Parent traversal reverses least-significant-first processing, so
    # the reconstructed input list is already most-significant first.
    A = int("".join(inputs))
    B = k*A
    assert set(str(A)) <= {"1","3"} and set(str(B)) <= {"1","3"}
    assert digit_sum(B) == output_cost
    va,vb = valuation(A,3),valuation(B,3)
    return dict(status="digit_safe_multiple_found",reachable_states=len(reached),
                edges=sum(map(len,graph.values())),accepting_states=len(accepted),
                minimum_output_digit_sum=output_cost,A=str(A),B=str(B),
                input_digit_sum=digit_sum(A),v3_A=va,v3_B=vb,
                weighted_inequality_counterexample=2*vb > output_cost-1,
                output_defect=output_cost-1-2*vb,seconds=time.monotonic()-started)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--max-exponent",type=int,default=512)
    parser.add_argument("--node-limit",type=int,default=10000)
    parser.add_argument("--output",type=Path,default=Path("power-three-transducers.json"))
    args=parser.parse_args()
    assert 1 <= args.max_exponent <= 5000
    results=[];closures=[];k=1
    for exponent in range(1,args.max_exponent+1):
        k*=3
        certificate = f"carry-certificate-3pow{exponent}.json" if exponent in (2,3,4,8,16,32,64,128,256,512) else None
        result=analyze(k,args.node_limit,certificate,return_states=True)
        if "closed_states" in result:
            closures.append(dict(exponent=exponent,states=result.pop("closed_states")))
        row=dict(exponent=exponent,multiplier_decimal_length=len(str(k)),result=result)
        results.append(row)
        if result["status"] != "exact_no_digit_safe_multiple_for_any_input_length":
            print(json.dumps(row),flush=True)
        if exponent%32==0 or exponent==args.max_exponent:
            args.output.write_text(json.dumps(results,indent=2)+"\n")
            Path("power-three-closed-sets.json").write_text(json.dumps(closures,separators=(",",":"))+"\n")
            print(json.dumps(dict(completed_through_exponent=exponent,
                                  largest_graph=max(r["result"].get("reachable_states",0) for r in results))),flush=True)
        if result.get("weighted_inequality_counterexample"):
            args.output.write_text(json.dumps(results,indent=2)+"\n")
            break
