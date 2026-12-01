"""Falsify own-prime coupling in the classified square-cofactor subcase.

The pre-existing parameter range is q <= 10000. This pass varies the odd
prime ell in q^2 + 1 = 2*ell*p, rather than fixing ell=5. It stops at the
first simultaneous own-prime zero with a prime opposite neighbor. It is
not a consecutive A277439 scan and does not assume a global conjecture.
"""

from functools import cache
from math import gcd, isqrt
from pathlib import Path
import json


def smallest_factor(n):
    if n % 2 == 0:
        return 2
    for d in range(3, isqrt(n) + 1, 2):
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
    return tuple(sorted(out))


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
    pp, exponent, total = p, 1, 0
    nonzero, bands = [], 0
    while pp <= n:
        lo, hi = n // (pp + 1) + 1, (n - 1) // (pp - 1)
        bands += max(0, hi - lo + 1)
        for a in range(lo, hi + 1):
            b = n - a * pp
            value = kernel(a, b)
            total += value
            if value:
                nonzero.append(dict(exponent=exponent, a=a, b=b, value=value))
        pp *= p
        exponent += 1
    return dict(value=total, bands=bands, nonzero=nonzero)


def main():
    rows, own_zeros, witness = [], [], None
    last_q = 1
    for q in range(3, 10001, 2):
        last_q = q
        if not prime(q):
            continue
        half = (q*q + 1) // 2
        ell = smallest_factor(half)
        p = half // ell
        if p <= q or not prime(p):
            continue
        assert prime(ell) and ell > 2
        indices = [q, p, q*q, p*q]
        p_terms = [valuation(d, p) for d in indices]
        q_terms = [valuation(d, q) for d in indices]
        assert [t['value'] for t in p_terms] == [0, 1, -2, 1]
        assert q_terms[1]['value'] == 0
        own_q = sum(t['value'] for t in q_terms)
        m = p*q*q
        row = dict(q=q, p=p, ell=ell, m=m, own_q=own_q,
                   p_terms=p_terms, q_terms=q_terms)
        rows.append(row)
        if own_q == 0:
            row['opposite_neighbors'] = [dict(m=m+s, smallest_factor=smallest_factor(m+s))
                                         for s in (-2, 2)]
            own_zeros.append(row)
            if any(t['m'] == t['smallest_factor'] for t in row['opposite_neighbors']):
                witness = row
                break
        kernel.cache_clear()
    result = dict(
        purpose='Falsify coupled-own-prime rule with a prime opposite neighbor.',
        original_conjecture_status='Unresolved; zero own coordinates are insufficient.',
        declared_q_cap=10000, stopped_q=last_q, eligible_cases_processed=len(rows),
        first_counterexample=witness, simultaneous_own_zeros=own_zeros,
        processed_cases=rows,
        primality_method='Exhaustive odd trial division to the exact square root.',
    )
    Path(__file__).with_name('coupling_prime_opposite_probe.json').write_text(
        json.dumps(result, separators=(',', ':')) + '\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('processed_cases','simultaneous_own_zeros')}, indent=2))


if __name__ == '__main__':
    main()
