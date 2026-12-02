#!/usr/bin/env python3
"""Propose Lucas certificates for three fixed primes; verify.py is stdlib-only."""
from functools import cache
from math import gcd
from pathlib import Path
import json
import sympy

TARGETS = (9845446441, 1162727533848269, 2981352650893)
certificates = {}


@cache
def build(n):
    if n <= 10000:
        return
    factors = {int(p): int(e) for p, e in sympy.factorint(n-1).items()}
    for p in factors:
        build(p)
    for a in range(2, 10000):
        if pow(a, n-1, n) == 1 and all(
            gcd(pow(a, (n-1)//p, n)-1, n) == 1 for p in factors
        ):
            certificates[n] = {'base': a, 'factors_n_minus_one': sorted(factors.items())}
            return
    raise ValueError(('No small Lucas base found', n))


for target in TARGETS:
    build(target)
out = {'targets': TARGETS, 'trial_division_leaf_bound': 10000,
       'certificates': {str(n): certificates[n] for n in sorted(certificates)}}
Path(__file__).with_name('lucas_certificates.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps({'targets': TARGETS, 'nontrivial_certificates': len(certificates)}))
