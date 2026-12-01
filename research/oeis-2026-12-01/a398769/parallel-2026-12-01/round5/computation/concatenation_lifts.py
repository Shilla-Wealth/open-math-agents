"""Construct exact symbolic high-valuation concatenations with two runs.

N=334*10^n-1 is decimal333 followed by n nines. For every requested r>=4,
choose n divisible by70, n>=2*3^r, with v3(N)=r+1. Both concatenated blocks have
valuation2; the digit sum has valuation4. The enormous word is represented
by n and exact modular certificates, not materialized.
"""

import argparse
import json
from pathlib import Path


def valuation(n,p=3):
    assert n>0
    result=0
    while n%p==0:
        n//=p;result+=1
    return result


def generate(max_r=80):
    assert max_r>=4
    # For r=2: 334*10^2-1 = 3^3*1237.
    root=2
    period=3
    rows=[]
    lifts=[]
    for r in range(2,max_r+1):
        lower=3**(r+1)
        higher=3*lower
        assert 0<=root<period and period==3**(r-1)
        assert (334*pow(10,root,lower)-1)%lower==0
        assert root%3==2
        # All three candidates are even, share the lower-precision root,
        # and cover the three next-precision lifts. Exactly one has higher
        # valuation; choose either of the other two.
        base=root+(6+root%2)*period
        candidates=[base+2*j*period for j in range(3)]
        residues=[(334*pow(10,n,higher)-1)%higher for n in candidates]
        assert sum(residue==0 for residue in residues)==1
        n=next(n for n,residue in zip(candidates,residues) if residue)
        # A shift by 2*3^r preserves evenness and F(n) modulo 3^(r+2).
        # Its inverse modulo35 exists. This makes S=9(n+1) coprime to
        # both5 and7, so the full5/7-primary hypotheses are satisfied.
        step=2*3**r
        n+=step*((-n)*pow(step,-1,35)%35)
        residue=(334*pow(10,n,higher)-1)%higher
        assert n%70==0 and n%3==2 and n>=2*3**r
        assert residue%lower==0 and residue!=0
        if r>=4:
            assert valuation(n+1)==2
            normalized_sum=3*(n+1)
            original_sum=9*(n+1)
            assert valuation(normalized_sum)==3 and valuation(original_sum)==4
            product_exponent=2*n+3
            assert product_exponent>r+1
            assert normalized_sum-1-2*r>0
            rows.append(dict(r=r,n=str(n),original_length=str(n+3),
                             original_word="333 followed by n nines",
                             normalized_word="111 followed by n threes",
                             original_v3=r+1,normalized_v3=r,
                             original_digit_sum=str(original_sum),original_sum_v3=4,
                             original_sum_v5=valuation(original_sum,5),
                             original_sum_v7=valuation(original_sum,7),
                             full_five_seven_primary_conditions=True,
                             normalized_digit_sum=str(normalized_sum),normalized_sum_v3=3,
                             fixed_block_valuations=[2,2],
                             original_product_v3=str(product_exponent),
                             valuation_minus_sum_valuation=r-3,
                             lower_modulus=str(lower),higher_modulus=str(higher),
                             numerator_residue_mod_higher=str(residue),
                             weighted_defect=str(normalized_sum-1-2*r),
                             original_product_divides=False,canonical_counterexample=False))
        # Construct the next root explicitly; no discrete-log oracle.
        next_candidates=[root+j*period for j in range(3)]
        survivors=[x for x in next_candidates if (334*pow(10,x,higher)-1)%higher==0]
        assert len(survivors)==1
        lifts.append(dict(r=r,root=str(root),period=str(period),next_root=str(survivors[0])))
        root=survivors[0]
        period*=3
    out=dict(status="all_symbolic_modular_certificates_checked",rows=rows,lifting_steps=lifts,
             original_target_proved=False,weighted_inequality_proved=False,
             scope="Instances accompany an unrestricted construction proof; every constructed word is proved not to be an A398769 counterexample.")
    Path("concatenation-lift-results.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--max-r",type=int,default=80)
    args=parser.parse_args();generate(args.max_r)
