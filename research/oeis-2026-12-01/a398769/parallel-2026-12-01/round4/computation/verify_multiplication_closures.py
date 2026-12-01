"""Independent exact checker for closed multiplication-carry sets.

Does not import the exploration or shortest-path code. Closure and absence
of terminal carries prove no positive input word of any length can finish.
"""
from collections import Counter
import json
from pathlib import Path


def verify_closed_set(k,states):
    carries={int(c) for c in states}
    assert len(carries)==len(states)
    assert all(0 <= c <= k//3 for c in carries)
    edge_checks=0
    for digit in (1,3):
        value=k*digit
        if value%10 in (1,3):
            assert value//10 in carries
            edge_checks+=1
    for c in carries:
        assert c>0 and any(ch not in "13" for ch in str(c))
        for digit in (1,3):
            value=k*digit+c
            if value%10 in (1,3):
                assert value//10 in carries
                edge_checks+=1
    return edge_checks


def verify_power_certificates():
    rows=json.loads(Path("power-three-closed-sets.json").read_text())
    assert [row["exponent"] for row in rows] == list(range(2,513))
    edge_checks=sum(verify_closed_set(3**row["exponent"],row["states"]) for row in rows)
    return dict(exponents_verified=511,range=[2,512],
                closed_carry_states=sum(len(r["states"]) for r in rows),
                transition_checks=edge_checks,
                conclusion="For each integer t from2 through512, no positive A of any length has both A and3^t*A written using only digits1,3.")


def verify_synthesized_cycles():
    search=json.loads(Path("cycle-synthesis-results.json").read_text())
    certificates=json.loads(Path("cycle-synthesis-closed-sets.json").read_text())
    assert [int(r["multiplier"]) for r in certificates]==[r["template"]["multiplier"] for r in search["records"]]
    checks=0
    for record,certificate in zip(search["records"],certificates):
        t=record["template"];k=t["multiplier"];q=10**t["period_length"];p=10**t["prefix_length"]
        A,B,U,V=[int(t[name]) for name in ["period_input","period_output","prefix_input","prefix_output"]]
        c=int(t["cycle_carry"])
        assert k>3 and k%3==0 and k%2==1 and k%5!=0
        assert all(set(str(n)) <= {"1","3"} for n in [A,B,U,V])
        assert len(str(A))==len(str(B))==t["period_length"]
        assert len(str(U))==len(str(V))==t["prefix_length"]
        assert k*U-V==p*c and k*A-B==(q-1)*c
        checks+=verify_closed_set(k,certificate["states"])
    return dict(synthesized_multipliers_verified=len(certificates),transition_checks=checks,
                conclusion="Every listed reachable-cycle multiplier has no terminating accepted input word, at any length.")


def pair_examples():
    rows=[]
    for n,k in [(2307692,3),(1052631578947368421,9)]:
        x,y=str(n),str(k*n)
        left=Counter(zip(x,x[1:]));right=Counter(zip(y,y[1:]))
        assert left==right
        rows.append(dict(N=str(n),multiplier=k,product=str(k*n),
                         ordered_pair_counts={a+b:c for (a,b),c in sorted(left.items())},
                         first_last_before=[x[0],x[-1]],first_last_after=[y[0],y[-1]]))
    return rows


if __name__ == "__main__":
    result=dict(closed_carry_certificates=verify_power_certificates(),
                synthesized_cycles=verify_synthesized_cycles(),
                pair_potential_counterexamples=pair_examples(),
                original_target_proved=False,weighted_inequality_proved=False)
    Path("multiplication-closures-independent-check.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
