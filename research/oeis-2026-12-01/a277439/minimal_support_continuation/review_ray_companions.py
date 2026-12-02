#!/usr/bin/env python3
"""Independent review of the fixed companion covering and large H2 example.

Uses only the standard library. Certifies every supplied Lucas proof in
ascending order and evaluates the two large-example coordinates by forward
Laurent polynomials, not the reviewed recursive centered-kernel evaluator.
No original-conjecture interval or new parameter search is performed.
"""
from collections import defaultdict
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
RAY = HERE.parent/'ray_independent_continuation'


def all_divisors(n):
    lo,hi=[],[]
    for d in range(1,isqrt(n)+1):
        if n%d == 0:
            lo.append(d)
            if d*d != n:
                hi.append(n//d)
    return lo+hi[::-1]


def certify_all(data):
    rows = {int(n):row for n,row in data['certificates'].items()}
    leaves = sorted({q for row in rows.values()
                     for q,e in row['factors_n_minus_one'] if q not in rows})
    bound = data['trial_division_leaf_bound']
    assert bound == 10000
    accepted=set()
    for n in leaves:
        assert 2 <= n <= bound
        assert all(n%d for d in range(2,isqrt(n)+1))
        accepted.add(n)
    details=[]
    for n in sorted(rows):
        row=rows[n]
        factors=row['factors_n_minus_one']
        assert n>bound
        assert len({q for q,e in factors}) == len(factors)
        assert all(q in accepted and type(e) is int and e>0
                   for q,e in factors)
        assert prod(q**e for q,e in factors) == n-1
        a=row['base']
        assert 1<a<n and pow(a,n-1,n)==1
        gcds=[gcd(pow(a,(n-1)//q,n)-1,n) for q,e in factors]
        assert all(value==1 for value in gcds)
        accepted.add(n)
        details.append({'n':n,'base':a,'factorization_reconstructed':True,
                        'lucas_gcds':gcds})
    assert all(n in accepted for n in data['targets'])
    return accepted,leaves,details


def forward_kernels(targets):
    """P_a(z)=1-(z+z^-1) sum_(d|a,d<a) P_d(z^(a/d))."""
    required=sorted(set().union(*(set(all_divisors(n)) for n in targets)))
    polynomials={}
    for a in required:
        values=defaultdict(int)
        values[0]=1
        for d in all_divisors(a):
            if d==a:
                continue
            dilation=a//d
            for exponent,coefficient in polynomials[d].items():
                values[dilation*exponent-1]-=coefficient
                values[dilation*exponent+1]-=coefficient
        polynomials[a]={b:v for b,v in values.items() if v}
    return polynomials


def main():
    data=json.loads((RAY/'lucas_certificates.json').read_text())
    certified,leaves,certificates=certify_all(data)
    assert len(certificates)==9

    covering=[(5,2,0,1),(13,3,1,12),(7,3,2,5),(73,6,3,24)]
    modulus=prod(r for r,period,residue,p_residue in covering)
    assert modulus==33215
    crt=sum(p_residue*(modulus//r)*pow(modulus//r,-1,r)
            for r,period,residue,p_residue in covering)%modulus
    assert crt==22216
    periods=lcm(*(period for r,period,residue,p_residue in covering))
    assert periods==6
    covering_rows=[]
    for r,period,residue,p_residue in covering:
        assert all(r%d for d in range(2,isqrt(r)+1))
        assert pow(9,period,r)==1
        assert crt%r==p_residue
        assert (3*(2*p_residue+1)*pow(9,residue,r)+1)%r==0
        covering_rows.append({'prime':r,'period':period,'class':residue,
                              'p_residue':p_residue})
    assert all(any(k%period==residue for _,period,residue,_ in covering)
               for k in range(periods))
    # The checked periods extend this complete residue cover to every k>=0.
    assert 3*crt+2>max(r for r,_,_,_ in covering)

    p=9845446441; L=3**10; ell=2981352650893
    d=2*p+1; m=L*d; n=m+1; opposite=n+1
    assert p in certified and ell in certified and opposite in certified
    assert n==1162727533848268 and opposite==1162727533848269
    assert d==3**10*31**2*347 and m==3**20*31**2*347
    assert all(all(r%d for d in range(2,isqrt(r)+1)) for r in (3,31,347))
    assert all(r*r<n+1 for r in (3,31,347))
    assert p>2*L and p%modulus==crt
    assert m//3==130*ell-1 and n==390*ell-2

    intervals={}
    for witness in (p,ell):
        assert n<witness*witness and n%witness
        # This is exactly the strict first-source condition |n-a*witness|<a.
        coefficients=list(range(n//(witness+1)+1,(n-1)//(witness-1)+1))
        assert all(abs(n-a*witness)<a for a in coefficients)
        intervals[witness]=coefficients
    assert intervals[p]==[118098] and intervals[ell]==[390]
    polys=forward_kernels([118098,390])
    source_rows=[]
    for witness in (p,ell):
        rows=[(a,n-a*witness,polys[a].get(n-a*witness,0))
              for a in intervals[witness]]
        source_rows.append({'prime':witness,'complete_first_source_rows':rows,
                            'c_valuation':sum(row[2] for row in rows)})
    assert source_rows[0]['complete_first_source_rows']==[(118098,59050,0)]
    assert source_rows[1]['complete_first_source_rows']==[(390,-2,4)]
    assert polys[130].get(-1,0)==-4
    assert polys[390].get(-2,0)==-polys[130].get(-1,0)==4

    chain=[]
    for j in (1,3,5,7,9):
        k=(j-1)//2
        Q=(3**j*d+1)//2
        divisor=next(r for r,period,residue,_ in covering if k%period==residue)
        assert Q>divisor and Q%divisor==0
        selected=3**j*d
        assert 1<selected<m and m%selected==0
        assert Q>2*(L//(3**j))
        chain.append({'j':j,'companion':Q,'proper_factor':divisor,
                      'selected_child':selected,'cofactor':m//selected})
    assert chain[-1]['selected_child']==m//3
    result={
        'status':'Companion parity proof, infinite covering, and fixed H2 certificate accepted.',
        'lucas_nontrivial_certificates':certificates,
        'trial_division_leaves':leaves,'certified_targets':data['targets'],
        'crt_modulus':modulus,'crt_residue':crt,'cover_period':periods,
        'covering':covering_rows,
        'h2_root':n,'prime_opposite':opposite,
        'lower_factorization':[[3,20],[31,2],[347,1]],
        'complete_source_rows':source_rows,
        'forward_polynomial_sizes':{str(a):len(polys[a]) for a in (118098,390)},
        'available_odd_step_companions':chain,
        'full_S_ell_valuation':-4,'all_checks_passed':True,
        'scope':'Fixed-example certificate review; no conjecture interval or prime search.',
    }
    (HERE/'ray_companion_review_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'all_checks_passed':True,
                      'lucas_certificates':len(certificates),
                      'trial_division_leaves':len(leaves),
                      'complete_c_valuations':[row['c_valuation'] for row in source_rows],
                      'forward_polynomial_sizes':result['forward_polynomial_sizes']},
                     indent=2))


if __name__=='__main__':
    main()
