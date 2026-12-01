"""Independent exact rational audit of the H2 quadrant counterexample.

This verifier imports no search script and reads no sieve state.  It
recomputes the canonical proper-divisor recurrence with Fraction, using
exhaustive trial-divisor lists and independent integer prime tests.
"""
from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


@cache
def proper_divisors(n):
    ds = set()
    for d in range(2, isqrt(n)+1):
        if n % d == 0:
            ds.add(d)
            if n//d < n:
                ds.add(n//d)
    return tuple(sorted(ds))


def factor(n):
    out = {}
    d = 2
    while d*d <= n:
        while n % d == 0:
            n //= d
            out[d] = out.get(d, 0) + 1
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def is_prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))


@cache
def c(n):
    if n == 0:
        return Fraction(0)
    if n == 1:
        return Fraction(1)
    x = Fraction(n)
    for m in (n-1, n+1):
        for d in proper_divisors(m):
            assert 1 < d < n
            x /= c(d)
    return x


def val(x, p):
    a, b = x.numerator, x.denominator
    assert a > 0 and b > 0
    result = 0
    while a % p == 0:
        a //= p
        result += 1
    while b % p == 0:
        b //= p
        result -= 1
    return result


def main():
    n = 18230
    assert is_prime(18229)
    assert factor(n+1) == {3:1, 59:1, 103:1}
    assert all(p*p < n+1 for p in factor(n+1))
    assert proper_divisors(n-1) == ()
    children = proper_divisors(n+1)
    assert children == (3, 59, 103, 177, 309, 6077)
    D = prod((c(d) for d in children), start=Fraction(1))
    cn = c(n)
    assert cn == n/D
    assert (val(D, 2), val(D, 3)) == (52, 52)
    assert (val(cn, 2), val(cn, 3)) == (-51, -52)
    assert cn.denominator > 1 and cn != n
    rows = [{'d':d, 'numerator':str(c(d).numerator),
             'denominator':str(c(d).denominator),
             'v2':val(c(d),2), 'v3':val(c(d),3)} for d in children]
    result = {
        'status': 'Independent literal rational verification passed. This refutes the proposed H2 quadrant lemma, not A277439.',
        'n':n, 'neighbor_factorizations':{str(k):factor(k) for k in (n-1,n+1)},
        'H2':True, 'non_twin':True,
        'largest_composite_neighbor_prime_square':103**2,
        'proper_divisors':list(children), 'children':rows,
        'S2':val(D,2), 'S3':val(D,3),
        'c_valuations':{'2':val(cn,2),'3':val(cn,3)},
        'D_exact':{'numerator':str(D.numerator), 'denominator':str(D.denominator)},
        'D_factorizations':{'numerator':factor(D.numerator), 'denominator':factor(D.denominator)},
        'D_bits':{'numerator':D.numerator.bit_length(),'denominator':D.denominator.bit_length()},
        'c_exact':{'numerator':str(cn.numerator), 'denominator':str(cn.denominator)},
        'c_bits':{'numerator':cn.numerator.bit_length(),'denominator':cn.denominator.bit_length()},
        'recurrence_nodes':c.cache_info().currsize,
        'failures':[],
    }
    Path(__file__).with_name('h2_quadrant_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('children','D_exact','c_exact')},indent=2))


if __name__ == '__main__':
    main()
