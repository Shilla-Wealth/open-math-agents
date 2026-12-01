"""Independent squareclass audit of the supplied local-square failure.

This imports no paired-arithmetic code. It propagates full prime-parity
sets directly through the canonical recurrence, alongside the two exact
own-prime valuations. This differs from both normalized-unit recursion
and descending signed-source propagation.
"""

from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path
import json


@cache
def factor(n):
    assert n >= 1
    out = []
    d = 2
    while d*d <= n:
        exponent = 0
        while n % d == 0:
            n //= d
            exponent += 1
        if exponent:
            out.append((d, exponent))
        d = 3 if d == 2 else d + 2
    if n > 1:
        out.append((n, 1))
    return tuple(out)


@cache
def proper(n):
    assert n >= 1
    out = [1]
    for p, exponent in factor(n):
        out = [d*p**k for d in out for k in range(exponent + 1)]
    return tuple(d for d in out if 1 < d < n)


def prime(n):
    return n >= 2 and factor(n) == ((n, 1),)


def large_case():
    p, q = 373649, 1933
    assert prime(p) and prime(q) and q*q == 10*p - 1 and q < p
    m = p*q*q
    roots = (q, p, q*q, p*q)
    assert set(proper(m)) == set(roots)

    @cache
    def c_data(n):
        fs = dict(factor(n))
        vp, vq = fs.get(p, 0), fs.get(q, 0)
        squareclass = {r for r, e in fs.items() if e % 2}
        for side in (n - 1, n + 1):
            if side < 1:
                continue
            for d in proper(side):
                assert 1 < d < n
                a, b, parity = c_data(d)
                vp -= a
                vq -= b
                squareclass.symmetric_difference_update(parity)
        return vp, vq, frozenset(squareclass)

    total_p = total_q = 0
    squareclass = set()
    for n in roots:
        vp, vq, parity = c_data(n)
        total_p += vp
        total_q += vq
        squareclass.symmetric_difference_update(parity)
    assert (total_p, total_q) == (0, 0)
    assert p not in squareclass and q not in squareclass
    characters = []
    for r, stated_unit, stated_root in ((p, 50027, 33218), (q, 1634, 668)):
        representative = 1
        for ell in sorted(squareclass):
            representative = representative * ell % r
        character = pow(representative, (r - 1)//2, r)
        assert character == 1
        assert stated_root**2 % r == stated_unit
        assert stated_unit not in (0, 1)
        characters.append({
            'prime': r, 'exact_valuation': 0,
            'independent_squareclass_residue': representative,
            'independent_quadratic_character': 1,
            'stated_normalized_unit': stated_unit,
            'stated_square_root_checked': stated_root,
            'scope': 'Character recomputed independently; full unit residue comes from the separately audited source-weight evaluator.',
        })
    return {
        'm': m, 'p': p, 'q': q, 'proper_children': roots,
        'dependency_indices': c_data.cache_info().currsize,
        'squareclass_primes': sorted(squareclass),
        'characters': characters,
        'scope': 'This proves local squareness at both own primes, not D(m)=1 or an original-conjecture counterexample.',
    }


@cache
def literal(n):
    if n <= 1:
        return Fraction(1)
    denominator = Fraction(1)
    for side in (n - 1, n + 1):
        for d in proper(side):
            denominator *= literal(d)
    return Fraction(n)/denominator


def localize(value, primes):
    numerator, denominator = value.numerator, value.denominator
    for p in primes:
        while numerator % p == 0:
            numerator //= p
        while denominator % p == 0:
            denominator //= p
    return Fraction(numerator, denominator)


def small_cases():
    primes = (7, 2399)
    assert all(prime(r) for r in primes)
    roots = (7, 49, 343)
    D = prod((literal(d) for d in roots), start=Fraction(1))
    assert D == Fraction(477420775, 926323347210346778591232)
    assert D.numerator % 7 and D.denominator % 7
    assert D.numerator % 2399 and D.denominator % 2399
    unit_7 = D.numerator % 7 * pow(D.denominator, -1, 7) % 7
    unit_2399 = D.numerator % 2399 * pow(D.denominator, -1, 2399) % 2399
    assert unit_7 == 4 and unit_2399 == 1349
    assert pow(unit_2399, 1199, 2399) == 2398
    localized = [localize(Fraction(d)/literal(d), primes) for d in roots]
    assert 1/prod(localized, start=Fraction(1)) == D
    assert prime(58907) and 58905 == 3**2*5*7*11*17 and 58905 == 99*595
    S99 = Fraction(99)/literal(99)
    assert S99 == Fraction(6125, 51)
    erased = localize(S99, (3, 5, 7, 11, 17, 58907))
    assert erased == 1
    return {
        'n2400': {'S_numerator': str(D.numerator), 'S_denominator': str(D.denominator),
                  'unit_mod7': unit_7, 'unit_mod2399': unit_2399,
                  'localized_correction_identity': True},
        'n58906': {'child': 99, 'S_child': str(S99), 'localized_child': str(erased),
                   'scope': 'No claim that this root has zero own-prime valuations.'},
    }


if __name__ == '__main__':
    result = {'status': 'Independent squareclass and literal-rational review passed.',
              'large_case': large_case(), 'small_cases': small_cases(), 'failures': []}
    Path(__file__).with_name('local_character_review.json').write_text(
        json.dumps(result, indent=2) + '\n')
    short = dict(result)
    short['large_case'] = {k: v for k, v in result['large_case'].items() if k != 'squareclass_primes'}
    short['large_case']['squareclass_support_size'] = len(result['large_case']['squareclass_primes'])
    print(json.dumps(short, indent=2))
