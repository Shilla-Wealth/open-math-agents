"""The complementary fixed-three3s normalized Hensel family.

A=333 followed by n ones=(2998*10^n-1)/9. For every r>=6 choose
n divisible by70 with v3(A)=r, while v3(s(A))=5. N=3A has digits999
followed by n threes and is provably not an A398769 counterexample.
The construction does not materialize exponentially long decimal words.
"""
import argparse
import json
from pathlib import Path


def v(n,p):
    assert n>0
    k=0
    while n%p==0:n//=p;k+=1
    return k


def generate(max_r):
    assert max_r>=6
    assert 10**9-2998==3**7*457246 and 457246%3
    root=0;period=1;rows=[];lifts=[]
    for r in range(max_r+1):
        lower=3**(r+2);higher=3*lower
        assert period==3**r and 0<=root<period
        assert (2998*pow(10,root,lower)-1)%lower==0
        base=root+(6+root%2)*period
        candidates=[base+2*j*period for j in range(3)]
        residues=[(2998*pow(10,n,higher)-1)%higher for n in candidates]
        assert sum(x==0 for x in residues)==1
        n=next(n for n,x in zip(candidates,residues) if x)
        step=2*3**(r+1)
        n+=step*((-n)*pow(step,-1,35)%35)
        residue=(2998*pow(10,n,higher)-1)%higher
        assert n%70==0 and n>=6*3**r and residue%lower==0 and residue
        if r>=6:
            assert v(n,3)==2 and v(n+9,3)==5
            assert v(n+9,5)==v(n+9,7)==0
            assert n+6>r+1 and n+8>2*r
            rows.append(dict(r=r,n=str(n),original_word="999 followed by n threes",
                             normalized_word="333 followed by n ones",original_length=str(n+3),
                             original_v3=r+1,normalized_v3=r,
                             original_digit_sum=str(3*(n+9)),original_sum_v3=6,
                             normalized_digit_sum=str(n+9),normalized_sum_v3=5,
                             normalized_count3=3,original_count9=3,run_count=2,
                             original_block_valuations=[3,3],normalized_block_valuations=[2,2],
                             original_product_v3=str(n+6),
                             full_five_seven_primary_conditions=True,
                             normalized_valuation_minus_sum_valuation=r-5,
                             lower_modulus=str(lower),higher_modulus=str(higher),
                             numerator_residue_mod_higher=str(residue),
                             weighted_defect=str(n+8-2*r),
                             original_product_divides=False,canonical_counterexample=False))
        candidates=[root+j*period for j in range(3)]
        survivors=[n for n in candidates if (2998*pow(10,n,higher)-1)%higher==0]
        assert len(survivors)==1
        lifts.append(dict(r=r,root=str(root),period=str(period),next_root=str(survivors[0])))
        root=survivors[0];period*=3
    result=dict(status="all_symbolic_modular_certificates_checked",rows=rows,lifting_steps=lifts,
                original_conjecture_solved=False,weighted_inequality_proved=False,
                scope="Instances accompany an unrestricted human proof; every word provably fails P|N.")
    Path("dual-concatenation-lift-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--max-r",type=int,default=80)
    args=parser.parse_args();generate(args.max_r)
