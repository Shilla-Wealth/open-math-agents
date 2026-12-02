#!/usr/bin/env python3
"""Fixed independent ordinary-column audit of the p=269 basis cancellation.

This does not import the source-substitution or descending composite-rewrite
algorithms under review. It constructs ordinary prime valuation columns,
then reduces them by prime-index canonical columns.
"""
from collections import defaultdict
from functools import cache
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'minimal_support_continuation'


@cache
def factor(n):
    assert n >= 1
    original = n
    fs = []
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            fs.append((p,e))
        p = 3 if p == 2 else p+2
    if n > 1:
        fs.append((n,1))
    assert prod(p**e for p,e in fs) == original
    return tuple(fs)


@cache
def proper(n):
    ds = []
    for d in range(2,isqrt(n)+1):
        if n % d == 0:
            ds.append(d)
            if d*d != n:
                ds.append(n//d)
    return tuple(sorted(ds))


@cache
def vector(n):
    out = defaultdict(int,dict(factor(n)))
    for d in proper(n-1)+proper(n+1):
        for p,e in vector(d).items():
            out[p] -= e
    return {p:e for p,e in out.items() if e}


def add_vectors(indices):
    out = defaultdict(int)
    for n in indices:
        for p,e in vector(n).items():
            out[p] += e
    return {p:e for p,e in out.items() if e}


def basis(v):
    work = defaultdict(int,v)
    result = {}
    while True:
        odd = [p for p,e in work.items() if p > 2 and e]
        if not odd:
            break
        p = max(odd)
        e = work[p]
        vp = vector(p)
        assert vp.get(p) == 1 and all(q <= p for q in vp)
        result[p] = e
        for q,a in vp.items():
            work[q] -= e*a
    if work[2]:
        result[2] = work[2]
    return dict(sorted(result.items()))


def main():
    raw = (SOURCE/'minimal_support_checks.json').read_bytes()
    saved = json.loads(raw)
    p = 269
    assert factor(p) == ((p,1),)
    indices = [p,p*p,p**3]
    rows = []
    for n in indices:
        normal = basis(vector(n))
        rows.append({'n':n,'B_269_c':normal.get(p,0),
                     'ordinary_v269_c':vector(n).get(p,0),
                     'T_c':normal.get(2,0)})
    assert [r['B_269_c'] for r in rows] == [1,2,-3]
    assert [r['ordinary_v269_c'] for r in rows] == [1,2,-7]
    vD = add_vectors(indices)
    bD = basis(vD)
    assert bD == {int(q):e for q,e in saved['full_D_basis'].items()}
    assert bD.get(p,0) == 0 and bD[2] == -32173
    assert vD[p] == -4

    side_rows = []
    for R in (p**3-1,p**3+1):
        side = basis(add_vectors(proper(R)))
        side_rows.append({'R':R,'factors':factor(R),'B_269_D':side.get(p,0)})
    assert [r['B_269_D'] for r in side_rows] == [17,-11]

    n = p**4-1
    lower = factor(n-1)
    upper = factor(n+1)
    assert lower == ((71,1),(73748089,1))
    assert upper == ((269,4),)
    child_list = sorted(proper(n-1)+proper(n+1))
    assert child_list == [71,p,p*p,p**3,73748089]
    assert 73748089 > p**3 and 73748089**2 > n+1
    assert n == saved['actual_semiprime_opposite_root']
    # At the large witness prime, every other child has all ordinary
    # prime factors below it; c(witness) has diagonal coefficient one.
    assert factor(73748089) == ((73748089,1),)

    fixed_offsets = []
    for row in saved['near_multiple_offset_cases']:
        r,a,sign = row['r'],row['a'],row['sign']
        assert r in (3,5,7,11,13) and 1 <= a < r and sign in (-1,1)
        x = a*r+sign
        got = basis(vector(x)).get(r,0)
        assert got == row['coordinate']
        fixed_offsets.append((r,a,sign,got))

    result = {
        'status':'Independent ordinary-column elimination confirms the declared basis cancellation.',
        'reviewed_verifier_sha256':sha256((SOURCE/'audit_minimal_support.py').read_bytes()).hexdigest(),
        'reviewed_json_sha256':sha256(raw).hexdigest(),
        'p':p,'individual_rows':rows,'cubic_neighbor_rows':side_rows,
        'D_basis_269':0,'D_ordinary_v269':-4,'D_T':-32173,
        'entire_saved_D_basis_matches':True,
        'actual_root':n,'actual_children':child_list,
        'actual_root_H2':False,'ordinary_S_witness_prime':73748089,
        'ordinary_S_witness_valuation':1,
        'fixed_near_multiple_cases_checked':len(fixed_offsets),
        'canonical_vector_states':vector.cache_info().currsize,
        'all_assertions_passed':True}
    (HERE/'minimal_support_review_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
