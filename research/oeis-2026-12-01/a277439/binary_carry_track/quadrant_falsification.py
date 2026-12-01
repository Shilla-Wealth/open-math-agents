"""Exact targeted falsification of a proposed smooth-ideal quadrant rule.

Search only m=3*p*q with distinct odd primes 3<p<q<3*p.  This makes
q^2<m, so all primes dividing m satisfy the strict smooth condition.
Stop at the first (v2(D(m)),v3(D(m))) in the closed nonnegative quadrant.
The search coordinate recurrence and the independent literal Fraction
recurrence use different divisor-list constructions.  No all-index theorem
or exact infeasibility claim is made.
"""
from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


def prime_sieve(limit):
    flags = bytearray(b'\x01') * (limit + 1)
    flags[0:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p:limit+1:p] = b'\x00' * ((limit-p*p)//p + 1)
    return [p for p in range(2, limit+1) if flags[p]]


@cache
def factor(n):
    """Exhaustive integer trial division, independent of the prime sieve."""
    result = []
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            result.append((p, e))
        p += 1
    if n > 1:
        result.append((n, 1))
    return tuple(result)


@cache
def divisors_from_factorization(n):
    ds = [1]
    for p, e in factor(n):
        ds = [d*p**j for d in ds for j in range(e+1)]
    return tuple(sorted(ds))


@cache
def scalar_coordinates(n):
    if n < 2:
        return (0, 0)
    vals = [0, 0]
    for i, p in enumerate((2, 3)):
        x = n
        while x % p == 0:
            x //= p
            vals[i] += 1
    for m in (n-1, n+1):
        for d in divisors_from_factorization(m):
            if 1 < d < m:
                x, y = scalar_coordinates(d)
                vals[0] -= x
                vals[1] -= y
    return tuple(vals)


@cache
def divisors_by_pairs(n):
    """Independent proper-divisor construction for the rational verifier."""
    ds = set()
    for d in range(2, isqrt(n)+1):
        if n % d == 0:
            ds.add(d)
            if n//d < n:
                ds.add(n//d)
    return tuple(sorted(ds))


@cache
def rational_c(n):
    if n == 1:
        return Fraction(1)
    if n == 0:
        return Fraction(0)
    result = Fraction(n)
    for m in (n-1, n+1):
        for d in divisors_by_pairs(m):
            assert 1 < d < n
            result /= rational_c(d)
    return result


def rational_valuation(x, p):
    result = 0
    numerator, denominator = x.numerator, x.denominator
    assert numerator > 0 and denominator > 0
    while numerator % p == 0:
        numerator //= p
        result += 1
    while denominator % p == 0:
        denominator //= p
        result -= 1
    return result


def main():
    prime_ceiling = 2000
    case_ceiling = 5000
    pp = [p for p in prime_sieve(prime_ceiling) if p > 3]
    pairs = sorted((p*q, p, q) for i, p in enumerate(pp)
                   for q in pp[i+1:] if q < 3*p)
    found = None
    for tested, (cofactor, p, q) in enumerate(pairs[:case_ceiling], 1):
        m = 3*p*q
        children = (3, p, q, 3*p, 3*q, p*q)
        coordinates = [scalar_coordinates(d) for d in children]
        total = tuple(sum(v[i] for v in coordinates) for i in range(2))
        if min(total) >= 0:
            found = (m, p, q, children, coordinates, total)
            break
    assert found is not None, 'No witness in the stated capped construction'
    m, p, q, children, coordinates, total = found
    assert m == 15369 and (p, q) == (47, 109) and total == (21, 1)
    assert tuple(sorted(children)) == divisors_by_pairs(m)
    assert q*q < m

    exact = prod((rational_c(d) for d in children), start=Fraction(1))
    assert tuple(rational_valuation(exact, ell) for ell in (2, 3)) == total
    rational_rows = []
    for d, expected in zip(children, coordinates):
        value = rational_c(d)
        actual = tuple(rational_valuation(value, ell) for ell in (2, 3))
        assert expected == actual
        rational_rows.append({'d': d, 'v2': actual[0], 'v3': actual[1],
                              'numerator': str(value.numerator),
                              'denominator': str(value.denominator)})

    adjacent = []
    for n in (m-1, m+1):
        fs = {str(k): dict(factor(k)) for k in (n-1, n+1)}
        # At both roots the other neighbor is composite and has a large prime.
        large = [(k, prime) for k in (n-1, n+1)
                 if sum(e for _, e in factor(k)) > 1
                 for prime, _ in factor(k) if prime*prime >= n+1]
        assert large
        adjacent.append({'n': n, 'neighbor_factorizations': fs,
                         'large_prime_obstructions': large})

    embedding_checks = []
    for multiplier in [1] + [p for p in prime_sieve(97) if p != 2]:
        mm = 13695 * multiplier
        ee = [scalar_coordinates(d) for d in divisors_from_factorization(mm) if 1 < d < mm]
        pair = tuple(sum(v[i] for v in ee) for i in range(2))
        assert pair[0] < 0
        embedding_checks.append({'multiplier': multiplier, 'm': mm, 'v2': pair[0], 'v3': pair[1]})
    assert tuple(embedding_checks[0][key] for key in ('v2','v3')) == (-321,144)

    result = {
        'status': 'Exact counterexample to smooth-single-ideal quadrant lemma only; A277439 remains open.',
        'candidate_refuted': 'If odd composite m has every prime factor ell satisfying ell^2<m, then min(v2(D(m)),v3(D(m)))<0.',
        'construction': 'm=3*p*q, primes 3<p<q<3*p, ordered by p*q',
        'prime_ceiling': prime_ceiling,
        'case_ceiling': case_ceiling,
        'cases_actually_tested': tested,
        'stopped_at_first_failure_in_construction': True,
        'm': m, 'factorization': dict(factor(m)),
        'precursor_principal_closure_checks': embedding_checks,
        'largest_prime_square': q*q,
        'coordinates': {'2': total[0], '3': total[1]},
        'proper_divisors_and_rational_checks': rational_rows,
        'D_exact': {'numerator': str(exact.numerator), 'denominator': str(exact.denominator)},
        'D_bits': {'numerator': exact.numerator.bit_length(), 'denominator': exact.denominator.bit_length()},
        'adjacent_original_indices_are_H1': adjacent,
        'independent_rational_recursion_nodes': rational_c.cache_info().currsize,
        'failures': [],
    }
    out = Path(__file__).with_name('quadrant_falsification_results.json')
    out.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in
        ('proper_divisors_and_rational_checks', 'D_exact', 'precursor_principal_closure_checks')}, indent=2))


if __name__ == '__main__':
    main()
