"""Independent fixed scalar check of the adjacent fourth-power track."""
from pathlib import Path
import json
from independent_audit import basis,ordinary,factors

def main():
    p=367
    powers=[p,p*p,p**3]
    b,_=basis(p)
    basis_values=[b(n) for n in powers]
    own=ordinary(p)
    own_values=[own(n) for n in powers]
    external=ordinary(13469)
    external_values=[external(n) for n in powers]
    assert basis_values==[1,2,-3]
    assert own_values==[1,2,-4]
    assert external_values==[0,-2,0]
    N=p**4-2
    assert factors(N)==((N,1),)
    assert factors(13469)==((13469,1),)
    output={'scope':'Independent exact scalar recomputation of p=367 only; no search','p':p,'powers':powers,'basis_p':basis_values,'ordinary_p':own_values,'ordinary_13469':external_values,'opposite_prime':N,'opposite_primality':'Complete trial division through sqrt(N)','basis_states':b.cache_info().currsize}
    Path(__file__).with_name('fourth_power_review_checks.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))
if __name__=='__main__':main()
