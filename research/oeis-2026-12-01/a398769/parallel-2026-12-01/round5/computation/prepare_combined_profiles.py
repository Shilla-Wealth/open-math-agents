"""Deterministic exact-profile inputs for the revised-budget lemma attack."""
from collections import Counter
from fractions import Fraction
import json
from math import factorial,prod
from pathlib import Path

from combined_budget_milp import ranked_profiles,valuation,SUFFIX


def main():
    word="357937935933375"
    specs=[dict(label="known-P-positive-calibration",length=len(word),counts=dict(Counter(word)),calibration_v3=12)]
    for length in (13,15,17,19,21,23):
        for b in range(5):
            for spec in ranked_profiles(length,b):
                ratio=Fraction(int(spec["heuristic_ratio_numerator"]),int(spec["heuristic_ratio_denominator"]))
                if int(spec["suffix_compatible_placements"])<=5_000_000 and ratio>=Fraction(1,1000):
                    specs.append(spec)
    lines=[]
    for spec in specs:
        counts={d:int(spec["counts"].get(str(d),0)) for d in (3,5,7,9)}
        s=sum(d*c for d,c in counts.items());b=counts[5];c=counts[7]
        threshold=(s+6*b+3-9*c)//6+1
        r=spec.get("calibration_v3",max(0,threshold))
        beta=b+valuation(s,5);gamma=c+valuation(s,7)
        suffix=SUFFIX[beta];needed=Counter(map(int,suffix))
        remaining={d:counts[d]-needed[d] for d in counts}
        assert min(remaining.values())>=0
        placements=factorial(sum(remaining.values()))//prod(factorial(k) for k in remaining.values())
        spec.update(S=s,budget_threshold=threshold,model_v3=r,model_v5=beta,model_v7=gamma,
                    suffix=suffix,expected_placements=str(placements),
                    M=str(3**r*5**beta*7**gamma))
        lines.append(" ".join(map(str,[spec["label"],spec["length"],*[counts[d] for d in (3,5,7,9)],r,beta,gamma,suffix or "_"])))
    Path("combined-exact-profiles.json").write_text(json.dumps(specs,indent=2)+"\n")
    Path("combined-exact-input.txt").write_text("\n".join(lines)+"\n")
    print(json.dumps(dict(profiles=len(specs),attack_profiles=len(specs)-1,
                          expected_total_placements=sum(int(s["expected_placements"]) for s in specs),
                          expected_attack_placements=sum(int(s["expected_placements"]) for s in specs[1:]))))

if __name__=="__main__":main()
