"""Attack an unproved combined 3/5/7-adic digit budget, with exact witnesses.

For a fixed count profile, target M=3^R*5^(b+v5(S))*7^(c+v7(S)), where
R=max(0,floor((S+6b+3-9c)/6)+1). A multiple of M with these digits refutes
6*v3(N)+9*c <= S+6*b+3 under the proposed full5/7-primary hypotheses.
This is a decimal carry integer model with numerical SciPy/HiGHS search.
No infeasibility report is accepted as a rigorous exclusion. Returned
witnesses are checked against every integer constraint and directly.

Model adapted from frozen round3/computation/carry_milp.py. No earlier
files are imported or changed. All solver runs use one thread.
"""

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import factorial, prod
from pathlib import Path
import time
import warnings

SUFFIX={0:"",1:"5",2:"75",3:"375",4:"9375",5:"59375",
        6:"359375",7:"3359375",8:"93359375"}


def valuation(n,p):
    assert n>0
    v=0
    while n%p==0:
        n//=p;v+=1
    return v


def audit_word(word):
    ds=list(map(int,word));n=int(word);p=prod(ds);s=sum(ds)
    return dict(word=word,length=len(word),counts=dict(Counter(word)),N=str(n),P=str(p),S=s,
                v3=valuation(n,3),v5=valuation(n,5),v7=valuation(n,7),
                required_v3=valuation(p*s,3),required_v5=valuation(p*s,5),required_v7=valuation(p*s,7),
                product_divides=n%p==0,canonical_counterexample=n%(p*s)==0,
                product_quotient=str(n//p) if n%p==0 else None,
                primitive=all(word!=word[:j]*(len(word)//j) for j in range(1,len(word)) if len(word)%j==0))


def ranked_profiles(length,fives):
    """Deterministic heuristic ordering, never a probability certificate.

    Rank each full count profile by the number of allowed suffix-compatible
    permutations divided by the remaining 3/7 modulus. All words already
    have N=0 modulo9 because S is a multiple of9. The ranking does not
    assume that any residues actually occur or are equidistributed.
    """
    options=[]
    for c in range(1,length-fives+1):
        for d in range(length-fives-c+1):
            a=length-fives-c-d
            if not a+d: continue
            counts={3:a,5:fives,7:c,9:d}
            s=sum(k*v for k,v in counts.items())
            if s%9: continue
            beta=fives+valuation(s,5)
            if beta>8: continue
            suffix=Counter(map(int,SUFFIX[beta]))
            if any(counts[k]<v for k,v in suffix.items()): continue
            r=max(0,(s+6*fives+3-9*c)//6+1)
            gamma=c+valuation(s,7)
            remaining={k:v-suffix.get(k,0) for k,v in counts.items()}
            placements=factorial(length-beta)//prod(factorial(v) for v in remaining.values())
            ratio=Fraction(placements,3**max(0,r-2)*7**gamma)
            options.append((ratio,dict(label=f"budget-L{length}-a{a}-b{fives}-c{c}-d{d}",
                                      length=length,counts={str(k):v for k,v in counts.items()},
                                      heuristic_ratio_numerator=str(ratio.numerator),
                                      heuristic_ratio_denominator=str(ratio.denominator),
                                      suffix_compatible_placements=str(placements))))
    return [spec for _,spec in sorted(options,key=lambda x:(-x[0],x[1]["label"]))]


def solve(spec, limit_seconds=5.0, node_limit=5000):
    import numpy as np
    import scipy
    from scipy.optimize import milp, Bounds, LinearConstraint
    from scipy.sparse import coo_matrix
    started = time.monotonic()
    length = spec["length"]
    ds = (3,5,7,9)
    counts = {d:int(spec["counts"].get(str(d),0)) for d in ds}
    assert sum(counts.values()) == length and length%2 == 1
    p = prod(d**counts[d] for d in ds)
    s = sum(d*counts[d] for d in ds)
    threshold = (s+6*counts[5]+3-9*counts[7])//6+1
    r = spec.get("calibration_v3",max(0,threshold))
    beta = counts[5]+valuation(s,5)
    gamma = counts[7]+valuation(s,7)
    m = 3**r * 5**beta * 7**gamma
    largest_word = "".join(str(d)*counts[d] for d in reversed(ds))
    if m > int(largest_word):
        return dict(status="exact_size_obstruction",P=str(p),S=s,M=str(m))
    md = list(map(int,reversed(str(m))))
    qlength = length-len(md)+1
    assert qlength >= 1
    # Variables: four one-hot digit indicators per position; quotient
    # decimal digits; then carries c1,...,c_(L-1). c0=cL=0 are implicit.
    qstart = 4*length
    cstart = qstart+qlength
    dimension = cstart+length-1
    lower = np.zeros(dimension)
    upper = np.ones(dimension)
    upper[qstart:cstart] = 9
    upper[cstart:] = 9*min(len(md),qlength)
    suffix_length = beta
    if suffix_length > 8:
        return dict(status="exact_five_adic_obstruction",P=str(p),S=s,M=str(m),
                    required_suffix_length=suffix_length)
    required_suffix = SUFFIX[suffix_length]
    if any(counts[int(d)] < count for d,count in Counter(required_suffix).items()):
        return dict(status="exact_suffix_count_obstruction",P=str(p),S=s,M=str(m),
                    required_suffix=required_suffix)
    fixed = {i:int(d) for i,d in enumerate(reversed(required_suffix))}
    if "fixed_word" in spec:
        fixed = {i:int(d) for i,d in enumerate(reversed(spec["fixed_word"]))}
    for pos,d in fixed.items():
        for j,digit in enumerate(ds):
            lower[4*pos+j] = upper[4*pos+j] = int(digit == d)
    matrix_rows, matrix_cols, matrix_values, rhs = [],[],[],[]
    integer_rows = []
    def add(coefficients,value):
        row = len(rhs)
        for column,coefficient in coefficients.items():
            if coefficient:
                matrix_rows.append(row);matrix_cols.append(column);matrix_values.append(coefficient)
        integer_rows.append(coefficients)
        rhs.append(value)
    for i in range(length):
        add({4*i+j:1 for j in range(4)},1)
    for j,d in enumerate(ds):
        add({4*i+j:1 for i in range(length)},counts[d])
    for i in range(length):
        coefficients = {4*i+j:-d for j,d in enumerate(ds)}
        for j in range(qlength):
            if 0 <= i-j < len(md):
                coefficients[qstart+j] = md[i-j]
        if i:
            coefficients[cstart+i-1] = 1
        if i+1 < length:
            coefficients[cstart+i] = -10
        add(coefficients,0)
    matrix = coo_matrix((matrix_values,(matrix_rows,matrix_cols)),shape=(len(rhs),dimension)).tocsc()
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = milp(np.zeros(dimension),integrality=np.ones(dimension),
                      bounds=Bounds(lower,upper),
                      constraints=LinearConstraint(matrix,np.array(rhs,dtype=float),np.array(rhs,dtype=float)),
                      options={"time_limit":limit_seconds,"node_limit":node_limit,
                               "presolve":True,"threads":1,"random_seed":20261201})
    status = {0:"solver_finished",1:"incomplete_solver_limit",
              2:"solver_reported_infeasible_unverified",3:"solver_reported_unbounded",
              4:"solver_error"}.get(result.status,"unknown_solver_status")
    if result.x is None and "Solution limit reached" in result.message:
        status = "incomplete_solution_limit_without_incumbent"
    output = dict(status=status,scipy_version=scipy.__version__,solver_message=result.message,
                  raw_scipy_status=int(result.status),required_suffix=required_suffix,
                  required_five_adic_exponent=suffix_length,
                  required_seven_adic_exponent=gamma,
                  budget_violation_v3_threshold=threshold,model_required_v3=r,
                  n_variables=dimension,n_constraints=len(rhs),quotient_digit_bound=qlength,
                  P=str(p),S=s,M=str(m),time_limit_seconds=limit_seconds,node_limit=node_limit,
                  mip_node_count=int(result.mip_node_count) if getattr(result,"mip_node_count",None) is not None else None,
                  warnings=[str(w.message) for w in caught],seconds=time.monotonic()-started,
                  rigorous_exclusion=False,candidate=None)
    if result.x is not None:
        ints = [int(round(x)) for x in result.x]
        max_error = max(abs(a-b) for a,b in zip(result.x,ints))
        valid = max_error < 1e-5 and all(int(lo) <= x <= int(hi) for x,lo,hi in zip(ints,lower,upper))
        valid = valid and all(sum(ints[j]*c for j,c in row.items()) == value for row,value in zip(integer_rows,rhs))
        output["maximum_rounding_distance"] = float(max_error)
        if valid:
            n_digits = [sum(d*ints[4*i+j] for j,d in enumerate(ds)) for i in range(length)]
            word = "".join(map(str,reversed(n_digits)))
            qdigits = ints[qstart:cstart]
            quotient = sum(d*10**i for i,d in enumerate(qdigits))
            audit = audit_word(word)
            assert int(word) == m*quotient
            assert int(audit["P"]) == p and audit["S"] == s
            audit["model_quotient"] = str(quotient)
            audit["quotient_digits_little_endian"] = qdigits
            audit["carries"] = [0]+ints[cstart:]+[0]
            audit["budget_lhs"] = 6*audit["v3"]+9*counts[7]
            audit["budget_rhs"] = s+6*counts[5]+3
            audit["full_five_seven_primary_conditions"] = audit["v5"]>=beta and audit["v7"]>=gamma
            audit["digit_sum_condition"] = (not(counts[3]+counts[9])) or s%9==0
            audit["revised_budget_counterexample"] = (
                audit["full_five_seven_primary_conditions"] and audit["digit_sum_condition"]
                and audit["budget_lhs"]>audit["budget_rhs"])
            if "calibration_v3" not in spec:
                assert audit["revised_budget_counterexample"]
            output["candidate"] = audit
        else:
            output["status"] = "numerical_candidate_rejected_by_exact_checks"
    return output


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--seconds",type=float,default=2)
    parser.add_argument("--lengths",type=int,nargs="+",default=[13,15,17,21,25,31])
    parser.add_argument("--fives",type=int,nargs="+",default=[0,1,2,3])
    parser.add_argument("--profiles-per-case",type=int,default=1)
    parser.add_argument("--output",type=Path,default=Path("combined-budget-results.json"))
    parser.add_argument("--list-only",action="store_true")
    args=parser.parse_args()
    word="357937935933375"
    specs=[dict(label="known-P-positive-calibration",length=len(word),counts=dict(Counter(word)),calibration_v3=12),
           dict(label="repaired-five-profile-L11",length=11,counts={"3":8,"5":1,"7":1,"9":1})]
    specs += [spec for L in args.lengths for b in args.fives
              for spec in ranked_profiles(L,b)[:args.profiles_per_case]]
    if args.list_only:
        print(json.dumps(specs,indent=2))
    else:
        rows=[]
        for spec in specs:
            row=dict(profile=spec,result=solve(spec,args.seconds))
            rows.append(row);args.output.write_text(json.dumps(rows,indent=2)+"\n")
            print(json.dumps(row),flush=True)
            candidate=row["result"].get("candidate")
            if candidate and candidate["revised_budget_counterexample"]:
                break
