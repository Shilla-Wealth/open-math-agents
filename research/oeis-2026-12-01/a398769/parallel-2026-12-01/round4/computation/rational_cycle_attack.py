"""Seek pumpable digit-safe multiplication families, not longer word scans.

A coaccessible cycle in the exact carry graph would give infinitely many
input words on {1,3} whose products remain in the alphabet. The multiplier
is required to have a 3-part, to seek a valuation amplification mechanism.
"""
from collections import deque
import json
from pathlib import Path

from digit_safe_multiplication import transitions, accepting, analyze


def graph(k,limit=10000):
    first=transitions(k,0)
    reached={c for _,_,c in first};todo=deque(reached);edges={}
    while todo:
        c=todo.popleft();edges[c]=transitions(k,c)
        for _,_,d in edges[c]:
            if d not in reached:
                reached.add(d);todo.append(d)
                if len(reached)>limit:
                    return None
    return edges


def coaccessible_cycle(edges):
    reverse={c:[] for c in edges}
    for c,trans in edges.items():
        for _,_,target in trans:
            reverse[target].append(c)
    good={c for c in edges if accepting(c)}
    todo=deque(good)
    while todo:
        c=todo.popleft()
        for d in reverse[c]:
            if d not in good:
                good.add(d);todo.append(d)
    indegree={c:0 for c in good}
    for c in good:
        for _,_,d in edges[c]:
            if d in good:
                indegree[d]+=1
    todo=deque(c for c in good if indegree[c]==0)
    removed=0
    while todo:
        c=todo.popleft();removed+=1
        for _,_,d in edges[c]:
            if d in good:
                indegree[d]-=1
                if indegree[d]==0:
                    todo.append(d)
    return good,len(good)-removed


if __name__ == "__main__":
    tested=0;unfinished=[];positive=[];cycles=[];largest=0
    for k in range(3,10000,2):
        if k%3 or k%5==0:
            continue
        tested+=1
        edges=graph(k)
        if edges is None:
            unfinished.append(k);continue
        largest=max(largest,len(edges))
        good,cyclic_states=coaccessible_cycle(edges)
        if good:
            result=analyze(k)
            row=dict(multiplier=k,accepted_graph_states=len(good),
                     cyclic_remainder_states=cyclic_states,result=result)
            positive.append(row)
            if cyclic_states:
                cycles.append(row)
    output=dict(multiplier_domain="Odd multiples of3 from3 through9999, coprime to5",
                tested_multipliers=tested,unfinished=unfinished,largest_reachable_graph=largest,
                positive_multipliers=positive,pumpable_cases=cycles,
                original_target_proved=False,weighted_inequality_proved=False)
    Path("rational-cycle-results.json").write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(output,indent=2))
