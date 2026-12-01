"""Light exact checks for the final proposed quotient invariant.

No new search bound or unrestricted exclusion is claimed.
"""
from math import prod
from pathlib import Path
import json
G={1,3,7,9};H={11,13,17,19}
assert {3*x%20 for x in G}==G
assert {3*x%20 for x in H}==H
assert 11%20 in H and 33%20 in H and 33%3==0 and 11%3!=0
transducer=[]
for remainder in range(3):
    for digit in (3,5,7,9):
        q,r=divmod(10*remainder+digit,3)
        assert 1<=q<=9
        transducer.append(dict(incoming_remainder=remainder,input_digit=digit,quotient_digit=q,outgoing_remainder=r))
n=357937935933375;ds=list(map(int,str(n)));p=prod(ds);s=sum(ds);m=n//3;pm=prod(map(int,str(m)))
assert n%p==0 and s%9==0 and n%3==0
assert m%pm!=0 and not set(str(m))<=set('3579')
# 10 has order42 modulo49: 10^6=8 (mod49), and8 has order7.
assert pow(10,6,49)==8
assert [pow(8,i,49)==1 for i in range(1,8)]==[False]*6+[True]
classes=[]
for L in (7,16):
    js=[j for j in range(3,42,6) if (7*pow(10,L,49)-18*pow(10,j,49)-25)%49==0]
    assert js==([39] if L==7 else [27])
    classes.append(dict(length_mod_18=L,other_five_position_mod_42=js[0],minimum_possible_length=43 if L==7 else 34))
report=dict(character_mod20=dict(digit_product_subgroup=sorted(G),required_quotient_coset_without_five=sorted(H),multiplication_by_three_preserves_both=True,consequence='This character does not distinguish a quotient divisible by3.'),division_by_three=transducer,division_does_not_preserve_product_divisible_sum9_class=dict(n=str(n),product=str(p),sum=s,divided_value=str(m),new_digit_product=str(pm),new_product_remainder=str(m%pm),original_quotient_divisible_by_three=False),two_five_sum9_congruences=classes,empty_word_domain_issue=dict(value=0,product=1,sum=0,quotient=0,literal_unrestricted_word_claim_false=True),strong_quotient_claim_status='Intended nonempty-word claim neither proved nor refuted; no original solution claimed.')
Path('quotient-invariant-checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
