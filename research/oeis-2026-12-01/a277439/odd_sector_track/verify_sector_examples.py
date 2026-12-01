#!/usr/bin/env python3
"""Independent recursive checks; no sieve state or previous research data used.

Exact trial-factor divisor enumeration and memoized decreasing recursion check
all reported collinear examples. Small cases are also checked using literal
Fraction arithmetic and the global alias kernel, independently of the positive
odd-quotient recurrence.
"""

from fractions import Fraction
from functools import cache
from math import gcd, isqrt
from pathlib import Path
import csv
import json
import time


@cache
def proper_divisors(m):
    if m < 4:
        return ()
    ds = set()
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            ds.add(d)
            ds.add(m // d)
    return tuple(sorted(ds))


def valuation(n, p):
    out = 0
    while n and n % p == 0:
        n //= p
        out += 1
    return out


@cache
def state(n):
    if n <= 1:
        return (0, 0, 0, 0)
    e2, e3 = valuation(n, 2), valuation(n, 3)
    o2, o3 = int(n % 2 == 0), valuation(n, 3) * (n % 2)
    for m in (n - 1, n + 1):
        for d in proper_divisors(m):
            assert d < n
            f2, f3, b2, b3 = state(d)
            e2 -= f2
            e3 -= f3
            if (m // d) % 2:
                o2 += b2
                o3 += b3
    return e2, e3, o2, o3


def sectors(n):
    e2, e3, o2, o3 = state(n)
    s2, s3 = valuation(n, 2) - e2, valuation(n, 3) - e3
    u2 = int(n % 2 == 0) - (-1) ** n * o2
    u3 = valuation(n, 3) * (n % 2) - (-1) ** (n - 1) * o3
    return dict(n=n, s2=s2, s3=s3, o2=o2, o3=o3,
                u2=u2, u3=u3, v2=s2-u2, v3=s3-u3)


@cache
def rational_c(n):
    if n <= 1:
        return Fraction(n)
    ans = Fraction(n)
    for m in (n - 1, n + 1):
        for d in proper_divisors(m):
            ans /= rational_c(d)
    return ans


@cache
def divisors_ge2(m):
    if m < 2:
        return ()
    return proper_divisors(m) + (m,)


@cache
def kernel(a, b):
    if a < 1 or abs(b) >= a:
        return 0
    return int(b == 0) - sum(
        kernel(a // q, (b - sign) // q)
        for sign in (-1, 1)
        for q in divisors_ge2(gcd(a, b - sign)))


def alias_sectors(n, p):
    odd, even = 0, 0
    pk = p
    while pk <= n:
        for a in range(n // (pk + 1) + 1, (n - 1) // (pk - 1) + 1):
            k = kernel(a, n-a*pk)
            if a % 2:
                odd += k
            else:
                even += k
        pk *= p
    odd_source = int(n % 2 == 0) if p == 2 else valuation(n, p) * (n % 2)
    return odd_source-odd, valuation(n, p)-odd_source-even


def main():
    started = time.monotonic()
    here = Path(__file__).resolve().parent
    results = []
    with (here / 'collinear_sectors.csv').open() as f:
        for row in csv.DictReader(f):
            n = int(row['n'])
            got = sectors(n)
            for key in ('s2', 's3', 'u2', 'u3', 'v2', 'v3'):
                assert got[key] == int(row[key]), (n, key, got, row)
            got['ratio'] = str(Fraction(got['v2'], got['u2']) if got['u2']
                               else Fraction(got['v3'], got['u3']))
            got['orientation'] = row['orientation']
            got['neighbor_proper_divisors'] = {
                str(n-1): proper_divisors(n-1), str(n+1): proper_divisors(n+1)}
            results.append(got)
    for n in range(2, 2001):
        got = state(n)
        c = rational_c(n)
        assert got[:2] == tuple(valuation(c.numerator, p) - valuation(c.denominator, p)
                                for p in (2, 3)), n
    alias_checks = []
    for n in (3, 8, 10, 20, 26, 29, 34, 99, 182, 250):
        got = sectors(n)
        for p in (2, 3):
            pair = alias_sectors(n, p)
            assert pair == (got[f'u{p}'], got[f'v{p}']), (n, p, pair, got)
        alias_checks.append(got)
    payload = {
        'method': 'Independent exact trial-divisor recursive valuations and positive odd-quotient counts',
        'all_collinear_rows_checked': len(results),
        'antiparallel_rows_checked': sum(r['orientation'] == 'opposite' for r in results),
        'direct_Fraction_checks': {'first': 2, 'last': 2000, 'count': 1999},
        'small_global_alias_checks': alias_checks,
        'collinear_examples': results,
        'recursive_states': state.cache_info().currsize,
        'seconds': time.monotonic()-started,
        'limitations': 'Checks selected exact examples and small formulas; no universal noncancellation theorem.'
    }
    (here/'sector_examples_verified.json').write_text(json.dumps(payload, indent=2)+'\n')
    print(json.dumps({k: v for k,v in payload.items()
                      if k not in ('collinear_examples', 'small_global_alias_checks')}, indent=2))


if __name__ == '__main__':
    main()
