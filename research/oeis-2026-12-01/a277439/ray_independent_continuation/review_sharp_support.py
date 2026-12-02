#!/usr/bin/env python3
"""Fixed boundary checks for the proved low-support and size lemmas.

No interval of original roots or parameter pairs is searched. This reuses
only the independent ordinary-column evaluator in this review directory.
"""
from pathlib import Path
import json
from review_minimal_support import factor, proper, vector, basis, add_vectors


def prime(n):
    return n > 1 and factor(n) == ((n,1),)


def b(p,n):
    return basis(vector(n)).get(p,0)


def main():
    support_rows = []
    for p in (5,7,13):
        expected = {k*p:1 for k in (1,2,3,4)}
        for sign in (-1,1):
            inner = 2*p+sign
            expected[inner] = 0 if prime(inner) else -1
            expected[3*p+sign] = -1
            outer = 4*p+sign
            expected[outer] = 0 if prime(outer) else -2+int(not prime(inner))
            expected[4*p+2*sign] = int(prime(inner))
            outer = 4*p+3*sign
            expected[outer] = 0 if prime(outer) else int(not prime(inner))
        expected[5*p-1] = -1
        for n in (p-1,p+1,2*p-2,2*p+2,3*p-2,3*p+2,5*p-2):
            if n not in expected:
                expected[n] = 0
        for n,want in sorted(expected.items()):
            assert 2 <= n < 5*p
            got = b(p,n)
            assert got == want, (p,n,got,want)
            support_rows.append({'p':p,'n':n,'coordinate':got})

    size_rows = []
    fixed_pairs = ((3,5),(5,13),(7,13),(11,13),(17,37),(23,67),
                   (13,17),(17,29),(23,53))
    for q,p in fixed_pairs:
        assert prime(q) and prime(p) and q < p
        got = b(p,q*q)
        boundary = q*q == 10*p-1
        assert q*q <= 10*p-1
        if boundary:
            assert got == -2
        else:
            assert got >= -1
        branch = basis(add_vectors(proper(p*q*q))).get(p,0)
        assert branch == 2+got
        positive_children = [(d,b(p,d)) for R in (q*q-1,q*q+1)
                             for d in proper(R) if b(p,d)>0]
        if not boundary:
            assert len(positive_children) <= 1
            assert all(v == 1 for d,v in positive_children)
        size_rows.append({'q':q,'p':p,'q_squared':q*q,
                          'endpoint':boundary,'b_p_q_squared':got,
                          'B_p_D_pq_squared':branch,
                          'positive_children':positive_children,
                          'lower_opposite_factors':factor(p*q*q-2),
                          'upper_opposite_factors':factor(p*q*q+2)})

    n = 362
    fs = [factor(n-1),factor(n+1)]
    assert fs == [((19,2),),((3,1),(11,2))]
    assert all(p*p < n+1 for f in fs for p,e in f)
    children = proper(n-1)+proper(n+1)
    composite = [d for d in children if not prime(d)]
    assert composite == [33,121]
    nonunit_coordinate = basis(add_vectors(children)).get(11,0)
    assert nonunit_coordinate == 4

    out = {'status':'All fixed support, size, and orientation checks pass.',
           'support_boundary_rows':support_rows,'size_boundary_rows':size_rows,
           'H2_semiprime_scope_boundary':{
               'n':n,'neighbor_factors':fs,'composite_children':composite,
               'B_11_S':nonunit_coordinate,
               'interpretation':'Actual H2 semiprime configurations exist in the previously excluded repeated-largest-prime class.'},
           'all_assertions_passed':True}
    Path(__file__).with_name('sharp_support_review_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'support_boundary_cases':len(support_rows),
                      'size_cases':size_rows,'scope_boundary_B11':nonunit_coordinate,
                      'all_assertions_passed':True},indent=2))


if __name__ == '__main__':
    main()
