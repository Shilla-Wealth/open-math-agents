#!/usr/bin/env python3
"""Independent finite audit of the saved Hilbert probe; no scan extension.

Uses trial division, signed exponent dictionaries, a literal quotient-loop
Fraction recurrence, Jacobi's binary algorithm, and primitive conics mod 8.
The audited mask functions are extracted from the original source by AST;
the original one-million-index probe is not invoked.
"""

import ast
from collections import defaultdict
from fractions import Fraction
from functools import cache, lru_cache
from hashlib import sha256
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter

HERE = Path(__file__).resolve().parent
PLACES = (2,3,5,7,11,13,17,19,23,29,31)


@cache
def factor(n):
    answer = []
    q = 2
    while q*q <= n:
        e = 0
        while n % q == 0:
            n //= q
            e += 1
        if e:
            answer.append((q,e))
        q = 3 if q == 2 else q+2
    if n > 1:
        answer.append((n,1))
    return tuple(answer)


@cache
def proper_divisors(n):
    ds = set()
    for d in range(2,isqrt(n)+1):
        if n % d == 0:
            ds.add(d)
            ds.add(n//d)
    return tuple(sorted(ds))


@cache
def c_vector(n):
    if n <= 1:
        return ()
    exps = defaultdict(int, factor(n))
    for m in (n-1,n+1):
        for d in proper_divisors(m):
            for p,e in c_vector(d):
                exps[p] -= e
    return tuple(sorted((p,e) for p,e in exps.items() if e))


def s_vector(n):
    exps = defaultdict(int, factor(n))
    for p,e in c_vector(n):
        exps[p] -= e
    return {p:e for p,e in exps.items() if e}


@cache
def c_fraction(n):
    if n == 1:
        return Fraction(1)
    result = Fraction(n)
    # Literal canonical quotient range and decrease guard, rather than the
    # trial-divisor enumeration used by c_vector.
    for m in (n-1,n+1):
        for q in range(2,n+1):
            if m % q == 0 and m//q < n:
                result /= c_fraction(m//q)
    return result


def vector_fraction(exps):
    return Fraction(prod(p**e for p,e in exps if e>0),
                    prod(p**(-e) for p,e in exps if e<0))


def jacobi(a,n):
    assert n > 0 and n % 2
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5):
                sign = -sign
        a,n = n,a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


@cache
def conic_mod8(a,b):
    return any(((x|y|z) & 1) and
               (z*z-a*x*x-b*y*y) % 8 == 0
               for x,y,z in product(range(8), repeat=3))


def split_at_2(a,b):
    # Representatives are squarefree; valuations are 0 or 1. If both are
    # even, (a,b)=(a,-ab)=(a,-(a/2)(b/2)), leaving one odd coefficient.
    if a % 2 == b % 2 == 0:
        b = -(a//2)*(b//2)
    assert a % 2 or b % 2
    return conic_mod8(a % 8,b % 8)


def nonsplit(a_primes,b_primes):
    a,b = prod(a_primes),prod(b_primes)
    answer = []
    if not split_at_2(a,b):
        answer.append(2)
    for p in sorted((set(a_primes)|set(b_primes))-{2}):
        aa,bb = p in a_primes,p in b_primes
        if aa and bb:
            symbol = jacobi(-(a//p)*(b//p),p)
        elif aa:
            symbol = jacobi(b,p)
        else:
            symbol = jacobi(a,p)
        assert symbol in (-1,1)
        if symbol == -1:
            answer.append(p)
    assert len(answer) % 2 == 0
    return sorted(answer)


def fraction_mask(x):
    """Direct local coordinates by extracting rational p-adic units."""
    result = 0
    for i,p in enumerate(PLACES):
        num,den = x.numerator,x.denominator
        alpha = 0
        while num % p == 0:
            num //= p
            alpha += 1
        while den % p == 0:
            den //= p
            alpha -= 1
        if p == 2:
            u = num * pow(den,-1,8) % 8
            result |= (alpha % 2) | (((u-1)//2 % 2)<<1) | (((u*u-1)//8 % 2)<<2)
        else:
            u = num * pow(den,-1,p) % p
            residue = u in {j*j % p for j in range(1,p)}
            result |= ((alpha % 2) | (2*int(not residue))) << (3+2*(i-1))
    return result


def main():
    started = perf_counter()
    code_path = HERE/'fresh_arithmetic_probe.py'
    data_path = HERE/'fresh_arithmetic_probe_1000000.json'
    syntax = ast.parse(code_path.read_text())
    probe_ast = next(n for n in syntax.body if isinstance(n,ast.FunctionDef) and n.name=='probe')
    selected = [n for n in probe_ast.body if isinstance(n,ast.FunctionDef)
                and n.name in ('prime_mask','local_hilbert_mask')]
    namespace = dict(places=PLACES,lru_cache=lru_cache)
    exec(compile(ast.Module(body=selected,type_ignores=[]),str(code_path),'exec'),namespace)
    prime_mask,local = namespace['prime_mask'],namespace['local_hilbert_mask']

    def encoded_fraction(x):
        ans = 0
        for m in (x.numerator,x.denominator):
            for p,e in factor(m):
                if e % 2:
                    ans ^= prime_mask(p)
        return ans

    for a,b in product(range(1,61),repeat=2):
        x = Fraction(a,b)
        assert encoded_fraction(x) == fraction_mask(x),x

    reps2 = [2**a*5**b*7**c for a,b,c in product((0,1),repeat=3)]
    for a,b in product(reps2,repeat=2):
        actual = local(encoded_fraction(Fraction(a)),encoded_fraction(Fraction(b))) & 1
        assert actual == int(not split_at_2(a,b)),(a,b,actual)

    for i,p in enumerate(PLACES[1:],start=1):
        squares = {a*a % p for a in range(1,p)}
        u = next(a for a in range(1,p) if a not in squares)
        reps = [p**alpha*u**gamma for alpha,gamma in product((0,1),repeat=2)]
        for a,b in product(reps,repeat=2):
            aa,bb = a % p == 0,b % p == 0
            if aa and bb:
                split = (-(a//p)*(b//p)) % p in squares
            elif aa:
                split = b % p in squares
            elif bb:
                split = a % p in squares
            else:
                split = True
            actual = (local(encoded_fraction(Fraction(a)),encoded_fraction(Fraction(b))) >> i) & 1
            assert actual == int(not split),(p,a,b,actual)

    for n in range(2,2001):
        assert vector_fraction(c_vector(n)) == c_fraction(n),n

    saved = json.loads(data_path.read_text())
    assert tuple(saved['filter_places']) == PLACES
    assert saved['limit'] == 1000000
    assert saved['local_candidate_count'] == len(saved['local_candidates']) == 120
    assert [r['n'] for r in saved['full_checks']] == saved['local_candidates']
    assert len(set(saved['local_candidates'])) == 120
    for row in saved['full_checks']:
        n = row['n']
        s = frozenset(p for p,e in s_vector(n).items() if e % 2)
        assert s == frozenset(row['S_squareclass_primes']),n
        got = {}
        for b in (n-1,n,n+1):
            bs = frozenset(p for p,e in factor(b) if e % 2)
            got[str(b)] = nonsplit(s,bs)
            assert not(set(got[str(b)]) & set(PLACES)),(n,b)
        assert got == row['nonsplit_places'],(n,got,row['nonsplit_places'])
        assert any(got.values()),n
    assert saved['triple_split_counterexamples'] == []

    expected_s = {10:Fraction(3,2),17:Fraction(2592,5),56:Fraction(209,51840),
                  293:Fraction(503322864690240000,62449673)}
    for n,expected in expected_s.items():
        assert Fraction(n)/c_fraction(n) == expected
    assert Fraction(4)-10*Fraction(1,2)**2 == Fraction(3,2)
    assert prod(proper_divisors(16))*prod(proper_divisors(18)) == 144**2
    assert s_vector(293)[73] == 1
    for a,b,wanted in (({3},{2,5},[2,5]),({2,3},{2,5},[]),
                       ({2,3},{11},[3,11]),({2,5},{17},[5,17]),
                       ({73},{73},[]),({73},{293},[]),({73},{2,3},[])):
        assert nonsplit(a,b) == wanted
    tame_a = 23**11*47**23
    assert gcd(11,23) == 1 and isqrt(tame_a)**2 != tame_a
    for b,p in product((2,3,4),(2,3,23,47)):
        ua,ub,alpha,beta = tame_a,b,0,0
        while ua % p == 0:
            ua //= p
            alpha += 1
        while ub % p == 0:
            ub //= p
            beta += 1
        tame = pow(-1,alpha*beta,p)*pow(ub,alpha,p)*pow(ua,-beta,p) % p
        assert tame == 1,(b,p,tame)

    result = dict(
        audited_probe_sha256=sha256(code_path.read_bytes()).hexdigest(),
        audited_data_sha256=sha256(data_path.read_bytes()).hexdigest(),
        existing_probe_limit=1000000,
        additional_interval_scan=False,
        rational_source_encoding_checks=3600,
        dyadic_squareclass_pairs_checked_by_primitive_mod8_conics=64,
        odd_place_squareclass_pairs_checked_by_residue_cases=160,
        literal_Fraction_indices_checked=dict(first=2,last=2000,count=1999),
        full_survivor_squareclasses_independently_recomputed=120,
        full_Hilbert_pairs_independently_recomputed=360,
        worked_rational_S_certificates_checked=4,
        worked_Hilbert_symbol_certificates_checked=7,
        worked_tame_symbol_certificates_checked=12,
        signed_vector_recursion_states=c_vector.cache_info().currsize,
        failures=[],
        seconds=perf_counter()-started,
        scope='Code audit plus independent checks of the saved survivors; no universal theorem or Lean claim.')
    (HERE/'fresh_arithmetic_review_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
