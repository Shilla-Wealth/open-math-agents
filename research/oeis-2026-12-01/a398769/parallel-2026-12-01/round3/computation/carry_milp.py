"""A fixed-count A398769 attack using decimal multiplication carries.

For fixed digit counts, M=P*S is a constant. The model enforces N=M*Q
using quotient digits and decimal carries; every matrix coefficient is a
small integer. It permits all placements of the four allowed digits,
subject to their counts and the forced suffix. HiGHS is a numerical MIP
solver. Every returned candidate is checked with Python integers, while
an infeasibility report is NOT treated as a rigorous exclusion.
"""

import argparse
from collections import Counter
import json
from math import prod
from pathlib import Path
import time
import warnings

from lattice_attack import SUFFIX, audit_word, valuation


def count_profile(length, fives, label=None):
    """Choose a deterministic central count profile with sum divisible by9."""
    options = []
    for c in range(length-fives+1):
        for d in range(length-fives-c+1):
            a = length-fives-c-d
            counts = {3:a,5:fives,7:c,9:d}
            s = 3*a+5*fives+7*c+9*d
            suffix_length = fives+valuation(s,5)
            if suffix_length > 8:
                continue
            suffix_counts = Counter(SUFFIX[suffix_length])
            if s%9 or any(counts[int(k)] < v for k,v in suffix_counts.items()):
                continue
            # Minimize squared distance from reciprocal-digit proportions
            # 21:9:7 for digits3:7:9, using integer scores only.
            rem = length-fives
            score = (37*a-21*rem)**2+(37*c-9*rem)**2+(37*d-7*rem)**2
            options.append((score,a,c,d))
    assert options
    _,a,c,d = min(options)
    return dict(label=label or f"full-profile-L{length}-b{fives}", length=length,
                counts={"3":a,"5":fives,"7":c,"9":d}, modulus_kind="PS")


def calibrations():
    word = "357937935933375"
    return [dict(label="known-word-fixed-calibration",length=15,
                 counts=dict(Counter(word)),modulus_kind="P",fixed_word=word),
            dict(label="known-word-free-placement-calibration",length=15,
                 counts=dict(Counter(word)),modulus_kind="P")]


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
    m = p*s if spec["modulus_kind"] == "PS" else p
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
    suffix_length = counts[5]+(valuation(s,5) if spec["modulus_kind"] == "PS" else 0)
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
            output["candidate"] = audit
        else:
            output["status"] = "numerical_candidate_rejected_by_exact_checks"
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds",type=float,default=5)
    parser.add_argument("--lengths",type=int,nargs="+",default=[25])
    parser.add_argument("--fives",type=int,nargs="+",default=[0,2,3,4])
    parser.add_argument("--output",type=Path,default=Path("carry-milp-results.json"))
    args = parser.parse_args()
    rows = []
    specs = calibrations()+[count_profile(L,b) for L in args.lengths for b in args.fives]
    for spec in specs:
        row = dict(profile=spec,result=solve(spec,args.seconds))
        rows.append(row)
        args.output.write_text(json.dumps(rows,indent=2)+"\n")
        print(json.dumps(row),flush=True)
        candidate = row["result"].get("candidate")
        if candidate is not None and candidate["canonical_counterexample"]:
            break
