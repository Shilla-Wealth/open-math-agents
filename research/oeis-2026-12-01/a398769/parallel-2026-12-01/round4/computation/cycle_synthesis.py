"""Synthesize reachable multiplication cycles from short rational templates.

If input/output period blocks A,B have length m and processed prefixes U,V
have length s, an exact repeated carry c requires
  k*A-B=(10^m-1)c,  k*U-V=10^s*c.
Eliminating c gives k as a ratio of two small signed integers. This seeks
constructive pumpable families without enumerating large input words.
"""
from itertools import product
import json
from pathlib import Path

from digit_safe_multiplication import analyze
from rational_cycle_attack import graph,coaccessible_cycle


def words(length):
    return [int("".join(ds)) for ds in product("13",repeat=length)]


def synthesize(max_period=5,max_prefix=5):
    cases={};pairs=0
    for m in range(1,max_period+1):
        q=10**m
        for s in range(1,max_prefix+1):
            p=10**s
            groups={1:{},-1:{}}
            for A in words(m):
                for U in words(s):
                    x=(q-1)*U-p*A
                    assert x != 0 and x%2 != 0 and x%5 != 0
                    groups[1 if x>0 else -1].setdefault(abs(x),(A,U))
            for values in groups.values():
                for denominator,(A,U) in values.items():
                    for numerator,(B,V) in values.items():
                        if numerator <= 3*denominator:
                            continue
                        pairs+=1
                        if numerator%denominator:
                            continue
                        k=numerator//denominator
                        if k%3:
                            continue
                        assert k%2==1 and k%5
                        assert (k*U-V)%p==0
                        c=(k*U-V)//p
                        assert c>0 and k*A-B==(q-1)*c
                        # These equalities certify the whole digit-safe
                        # prefix and cycle, not merely their final residues.
                        assert (k*U)%p==V
                        assert (k*A+c)%q==B and (k*A+c)//q==c
                        cases.setdefault(k,dict(multiplier=k,period_length=m,prefix_length=s,
                                                period_input=str(A),period_output=str(B),
                                                prefix_input=str(U),prefix_output=str(V),
                                                cycle_carry=str(c)))
    records=[];certificates=[]
    for k,spec in sorted(cases.items()):
        edges=graph(k)
        if edges is None:
            records.append(dict(template=spec,status="incomplete_carry_node_limit"))
            continue
        assert int(spec["cycle_carry"]) in edges
        good,cyclic=coaccessible_cycle(edges)
        record=dict(template=spec,status="exact_reachable_graph_completed",
                    reachable_states=len(edges),coaccessible_states=len(good),
                    coaccessible_cyclic_remainder=cyclic,
                    synthesized_cycle_can_exit=int(spec["cycle_carry"]) in good)
        if good:
            record["minimum_word"]=analyze(k)
        else:
            certificates.append(dict(multiplier=str(k),states=list(map(str,sorted(edges)))))
        records.append(record)
    result=dict(period_bound=max_period,prefix_bound=max_prefix,integer_ratios_tested=pairs,
                distinct_reachable_cycle_multipliers=len(cases),records=records,
                pumpable_multipliers=[r["template"]["multiplier"] for r in records if r.get("coaccessible_cyclic_remainder",0)],
                original_target_proved=False,weighted_inequality_proved=False)
    Path("cycle-synthesis-results.json").write_text(json.dumps(result,indent=2)+"\n")
    Path("cycle-synthesis-closed-sets.json").write_text(json.dumps(certificates,separators=(",",":"))+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    synthesize()
