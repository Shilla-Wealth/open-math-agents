"""Independent exact audit of profile outputs and a small enumeration sample.

No search module is imported. The independent enumeration chooses positions
of non3 digits using combinations instead of the C++ prefix recursion.
Large negative outputs are not rerun here. Every reported witness and all
profile arithmetic/coverage counts are checked with Python integers.
"""
from collections import Counter
from itertools import combinations
import json
from math import factorial,prod
from pathlib import Path


def v(n,p):
    assert n>0
    k=0
    while n%p==0:n//=p;k+=1
    return k


def independently_enumerate(spec):
    length=spec["length"];suffix=spec["suffix"];beta=len(suffix)
    counts=Counter({int(k):n for k,n in spec["counts"].items()})
    counts.subtract(Counter(map(int,suffix)))
    place=tuple(range(beta,length))
    powers=[10**i for i in range(length)]
    base=3*(10**length-1)//9
    for i,digit in enumerate(reversed(suffix)):
        base+=(int(digit)-3)*powers[i]
    modulus=int(spec["M"]);hits=[];visited=0
    def recurse(j,available,n):
        nonlocal visited
        if j==3:
            visited+=1
            if n%modulus==0:hits.append(str(n))
            return
        digit=(5,7,9)[j]
        for selection in combinations(available,counts[digit]):
            used=set(selection)
            remainder=tuple(i for i in available if i not in used)
            recurse(j+1,remainder,n+(digit-3)*sum(powers[i] for i in selection))
    recurse(0,place,base)
    return visited,sorted(hits)


def main():
    specs=json.loads(Path("combined-exact-profiles.json").read_text())
    results=[json.loads(line) for line in Path("combined-exact-results.jsonl").read_text().splitlines()]
    assert len(specs)==len(results)==59
    records=[];independent=[]
    for spec,result in zip(specs,results):
        assert spec["label"]==result["label"]
        length=spec["length"];counts={d:spec["counts"].get(str(d),0) for d in (3,5,7,9)}
        assert sum(counts.values())==length and length%2==1
        s=sum(d*c for d,c in counts.items());p=prod(d**c for d,c in counts.items())
        r=(s+6*counts[5]+3-9*counts[7])//6+1
        model_r=spec.get("calibration_v3",max(0,r))
        beta=counts[5]+v(s,5);gamma=counts[7]+v(s,7)
        assert (r,model_r,beta,gamma)==(spec["budget_threshold"],spec["model_v3"],spec["model_v5"],spec["model_v7"])
        assert s==spec["S"] and s%9==0
        modulus=3**model_r*5**beta*7**gamma
        assert modulus==int(spec["M"])==int(result["modulus"])
        suffix=spec["suffix"]
        assert len(suffix)==beta
        suffix_value=int(suffix or 0)
        assert suffix_value%5**beta==0
        needed=Counter(map(int,suffix));remaining=[counts[d]-needed[d] for d in (3,5,7,9)]
        assert min(remaining)>=0
        placements=factorial(sum(remaining))//prod(factorial(c) for c in remaining)
        assert placements==int(spec["expected_placements"])==result["visited"]
        assert result["hits"]==len(result["witnesses"])
        for word in result["witnesses"]:
            n=int(word);ds=list(map(int,word))
            assert Counter(ds)==Counter({d:c for d,c in counts.items() if c})
            assert len(word)==length and sum(ds)==s and prod(ds)==p
            assert n%modulus==0 and word.endswith(suffix)
            lhs=6*v(n,3)+9*counts[7];rhs=s+6*counts[5]+3
            full_primary=n%(5**beta*7**gamma)==0
            violation=full_primary and s%9==0 and lhs>rhs
            if "calibration_v3" not in spec:assert violation
            records.append(dict(label=spec["label"],N=word,P=str(p),S=s,
                                v3=v(n,3),v5=v(n,5),v7=v(n,7),
                                lhs=lhs,rhs=rhs,revised_budget_counterexample=violation,
                                canonical_counterexample=n%(p*s)==0,
                                required_original_v3=v(p*s,3),
                                quotient_by_model_modulus=str(n//modulus)))
        if placements<=75_000 or "calibration_v3" in spec:
            visited,hits=independently_enumerate(spec)
            assert visited==placements and hits==sorted(result["witnesses"])
            independent.append(dict(label=spec["label"],visited=visited,hits=len(hits)))
    output=dict(status="all_exact_checks_passed",profiles=len(specs),attack_profiles=len(specs)-1,
                total_visited=sum(r["visited"] for r in results),
                attack_visited=sum(r["visited"] for r in results[1:]),witnesses=records,
                independent_enumeration=independent,
                large_negative_results_independently_rerun=False,
                original_conjecture_solved=False)
    Path("combined-profile-independent-audit.json").write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(output,indent=2))

if __name__=="__main__":main()
