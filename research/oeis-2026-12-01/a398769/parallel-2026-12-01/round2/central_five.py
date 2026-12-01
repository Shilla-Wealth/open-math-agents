#!/usr/bin/env python3
"""Exact arithmetic for central_five.md; analytic cutoff is external input."""
import argparse
import hashlib
import json
from pathlib import Path


def polynomial_residue(j, modulus):
    x = pow(10, j, modulus)
    return (70*x*x-18*x-25) % modulus


def produce():
    precision = 23
    root, period = 3, 6
    lifts = [{'precision': 1, 'least_root': root, 'period': period}]
    for k in range(2, precision+1):
        modulus = 7**k
        roots = [root+d*period for d in range(7)
                 if polynomial_residue(root+d*period, modulus) == 0]
        assert len(roots) == 1
        root = roots[0]
        period *= 7
        lifts.append({'precision': k, 'least_root': root, 'period': period})
    modulus = 7**precision
    order_residue = pow(10, period, modulus)
    proper_residues = {str(p): pow(10, period//p, modulus) for p in (2,3,7)}
    assert order_residue == 1
    assert all(v != 1 for v in proper_residues.values())
    assert polynomial_residue(root, modulus) == 0
    assert 10**16 < root < period
    small = []
    for j in range(1,12):
        digits = ['7']*(2*j+1)
        digits[0] = digits[j] = '5'
        number = int(''.join(reversed(digits)))
        product = 25*7**(2*j-1)
        f = 7*10**(2*j+1)-18*10**j-25
        assert f == 9*number
        assert number % product != 0
        small.append({'j':j,'N':str(number),'P':str(product),'N_mod_P':number % product})
    return {
        'status':'exact modular and finite arithmetic certificate',
        'family':'two 5s at positions 0,j, all other digits7, length2j+1, j>=1',
        'analytic_source':'Chim (2025), Theorem2.1; human derivation in central_five.md',
        'analytic_bound_exclusive':10**16,
        'precision':precision,'modulus':modulus,'order':period,
        'order_residue':order_residue,'proper_divisor_order_residues':proper_residues,
        'least_root':root,'polynomial_at_root_residue':polynomial_residue(root,modulus),
        'lifts':lifts,'small_checks':small,
        'lean_formalized':False,'original_target_proved':False,
    }


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path('central-five-certificate.json'))
    args=parser.parse_args()
    result=produce()
    result['generator_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('lifts','small_checks')},indent=2))


if __name__=='__main__':
    main()
