"""Targeted falsification of a proposed two-own-prime obstruction.

Only pairs of primes satisfying q^2=10*p-1, q<p, are considered. No
consecutive interval of the original conjecture is checked. The exact
global alias formula evaluates each coordinate; zero coordinates never
constitute an original-conjecture counterexample. Independent literal
rational audits of the critical small examples are in audit_coupled_failures.py.
"""

from functools import cache
from math import gcd, isqrt
from pathlib import Path
import argparse
import json


def smallest_factor(n):
    if n < 2:
        return None
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return d
    return n


def prime(n):
    return n >= 2 and smallest_factor(n) == n


@cache
def divisors(n):
    out = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d*d != n:
                out.append(n // d)
    return sorted(out)


@cache
def kernel(a, b):
    if abs(b) >= a:
        return 0
    return int(b == 0) - sum(
        kernel(a // d, (b - sign) // d)
        for sign in (-1, 1)
        for d in divisors(gcd(a, b - sign)) if d > 1
    )


def valuation(n, p):
    assert prime(p) and n > 0
    pp, exponent, total, band_count = p, 1, 0, 0
    nonzero = []
    while pp <= n:
        lo, hi = n // (pp + 1) + 1, (n - 1) // (pp - 1)
        band_count += max(0, hi - lo + 1)
        for a in range(lo, hi + 1):
            b = n - a*pp
            coefficient = kernel(a, b)
            total += coefficient
            if coefficient:
                nonzero.append(dict(exponent=exponent, a=a, b=b,
                                    coefficient=coefficient))
        pp *= p
        exponent += 1
    return dict(value=total, band_count=band_count, nonzero=nonzero)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--q-limit', type=int, default=10000)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name(
        'exceptional_coupling_probe_results.json'))
    args = parser.parse_args()
    assert 17 <= args.q_limit <= 10000, 'This documented experiment is capped at q=10000.'
    records, zeros = [], []
    for q in range(17, args.q_limit + 1, 2):
        if not prime(q) or (q*q + 1) % 10:
            continue
        p = (q*q + 1) // 10
        if not prime(p) or p <= q:
            continue
        indices = [q, p, q*q, p*q]
        p_terms = [valuation(d, p) for d in indices]
        q_terms = [valuation(d, q) for d in indices]
        own_p = sum(t['value'] for t in p_terms)
        own_q = sum(t['value'] for t in q_terms)
        assert [t['value'] for t in p_terms] == [0, 1, -2, 1]
        assert own_p == 0 and q_terms[1]['value'] == 0
        m = p*q*q
        assert m - 2 == (2*p - 1)*(5*p + 2)
        row = dict(p=p, q=q, m=m, proper_divisors=indices,
                   p_terms=p_terms, q_terms=q_terms, D_p=own_p, D_q=own_q)
        if own_q == 0:
            f = smallest_factor(m + 2)
            row['other_upper_neighbor_smallest_factor'] = f
            row['other_upper_neighbor_prime'] = f == m + 2
            zeros.append(dict(p=p, q=q, m=m, other_upper_neighbor_factor=f,
                              other_upper_neighbor_prime=f == m + 2))
        records.append(row)
    result = dict(
        status='Exact targeted alias computations; A277439 remains open.',
        q_min=17, q_limit=args.q_limit, eligible_pairs=len(records),
        two_own_coordinate_zeros=zeros,
        limitations=(
            'Only the algebraic family q^2=10*p-1 is examined. The saved zeros '
            'all have composite opposite neighbors; this finite observation '
            'does not prove a coupling theorem when that neighbor is prime. '
            'A zero at both own primes does not prove D(m)=1. '
            'Independent Fraction audits are separate and cover the specified '
            'small critical examples, not every record.'),
        records=records,
    )
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'records'}, indent=2))


if __name__ == '__main__':
    main()
