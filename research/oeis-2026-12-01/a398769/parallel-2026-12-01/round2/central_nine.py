#!/usr/bin/env python3
"""Exact arithmetic certificate for central_nine.md; external analytic input."""
import argparse
import hashlib
import json
from pathlib import Path


def polynomial_residue(j, modulus):
    x = pow(10, j, modulus)
    return (10*x*x + 18*x - 1) % modulus


def produce():
    precision = 36
    root, period = 0, 1
    lifts = []
    for k in range(3, precision + 1):
        modulus = 3**k
        candidates = [root + digit*period for digit in range(3)
                      if polynomial_residue(root + digit*period, modulus) == 0]
        assert len(candidates) == 1
        root = candidates[0]
        period *= 3
        lifts.append({'precision': k, 'least_root': root, 'period': period})
    modulus = 3**precision
    assert period == 3**(precision-2)
    order_value = pow(10, period, modulus)
    proper_order_value = pow(10, period//3, modulus)
    assert order_value == 1 and proper_order_value != 1
    assert polynomial_residue(root, modulus) == 0
    assert 10**14 < root < period
    small = []
    for j in range(1, 17):
        word = '3'*j+'9'+'3'*j
        number = int(word)
        product = 3**(2*j+2)
        f = 10**(2*j+1) + 18*10**j - 1
        assert f == 3*number
        assert number % product != 0
        small.append({'j': j, 'N': str(number), 'P': str(product),
                      'N_mod_P': number % product})
    return {
        'status': 'exact modular and finite arithmetic certificate',
        'family': 'j threes, one central nine, j threes; j>=1',
        'analytic_bound_exclusive': 10**14,
        'analytic_source': 'Chim (2025), Theorem 2.1; human derivation in central_nine.md',
        'precision': precision,
        'modulus': modulus,
        'order': period,
        'order_residue': order_value,
        'proper_divisor_order_residue': proper_order_value,
        'least_root': root,
        'polynomial_at_root_residue': polynomial_residue(root, modulus),
        'lifts': lifts,
        'small_checks': small,
        'lean_formalized': False,
        'original_target_proved': False,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path('central-nine-certificate.json'))
    args = parser.parse_args()
    result = produce()
    result['generator_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('lifts','small_checks')}, indent=2))


if __name__ == '__main__':
    main()
