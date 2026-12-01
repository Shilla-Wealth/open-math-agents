"""Independent canonical-recurrence audit of the prime-opposite example.

Imports no kernel/probe implementation. Prime valuations are computed from
the original proper-divisor products, using exact prime-factor expansion
to enumerate each complete divisor list. There is no fixed-band identity
in this implementation. Local unit characters are a separate full-graph
calculation and do not use the valuation-support pruning.
"""

from functools import cache
from math import isqrt
from pathlib import Path
import json
import time


P = 1622617
Q = 6977
EXTERNAL = 13751
M = P*Q*Q
N = M-1
OPPOSITE = M-2
CHILDREN = (Q, P, Q*Q, P*Q)
COORDINATES = (P, Q, EXTERNAL)


def prime_trial(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n)+1, 2))


def sieve_primes(limit):
    flags = bytearray(b'\x01')*(limit+1)
    flags[:2] = b'\x00\x00'
    for n in range(2, isqrt(limit)+1):
        if flags[n]:
            flags[n*n::n] = b'\x00'*(((limit-n*n)//n)+1)
    return tuple(n for n in range(2, limit+1) if flags[n])


TRIAL_PRIMES = sieve_primes(isqrt(max(CHILDREN)+1))


@cache
def factor(n):
    result = []
    for p in TRIAL_PRIMES:
        if p*p > n:
            break
        if n % p == 0:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            result.append((p, exponent))
    if n > 1:
        result.append((n, 1))
    return tuple(result)


@cache
def proper_divisors(n):
    divisors = [1]
    for p, exponent in factor(n):
        old = divisors[:]
        power = 1
        for _ in range(exponent):
            power *= p
            divisors.extend(d*power for d in old)
    return tuple(d for d in divisors if 1 < d < n)


def ordinary_valuation(n, p):
    exponent = 0
    while n and n % p == 0:
        n //= p
        exponent += 1
    return exponent


@cache
def canonical_coordinates(n):
    source = tuple(ordinary_valuation(n, p) for p in COORDINATES)
    # A nonempty path to a multiple of any selected prime p begins at an
    # index >=2p-1. Every selected p is at least Q. Thus this exact pruning
    # retains all possible nonzero child terms; it is not a scan bound.
    if n < 2*Q-1:
        return source
    result = list(source)
    for neighbor in (n-1, n+1):
        for d in proper_divisors(neighbor):
            if d >= Q:
                for i, value in enumerate(canonical_coordinates(d)):
                    result[i] -= value
    return tuple(result)


def source_character(n, p):
    while n % p == 0:
        n //= p
    power = pow(n % p, (p-1)//2, p)
    assert power in (1, p-1)
    return 1 if power == 1 else -1


CHARACTER_PRIMES = (P, Q, OPPOSITE)


@cache
def canonical_characters(n):
    if n < 2:
        return (1, 1, 1)
    result = [source_character(n, p) for p in CHARACTER_PRIMES]
    for neighbor in (n-1, n+1):
        for d in proper_divisors(neighbor):
            # In the quadratic character group inversion equals identity.
            for i, character in enumerate(canonical_characters(d)):
                result[i] *= character
    return tuple(result)


def main():
    started = time.monotonic()
    primality = {str(p): prime_trial(p) for p in (*COORDINATES, OPPOSITE)}
    assert all(primality.values())
    assert Q*Q == 30*P+19
    assert P > Q and P*P < N+1
    terms = [canonical_coordinates(d) for d in CHILDREN]
    total = tuple(sum(t[i] for t in terms) for i in range(len(COORDINATES)))
    assert terms == [(0,1,0), (1,0,-2), (-2,2,-3), (1,-3,-44)]
    assert total == (0,0,-49)
    assert N % EXTERNAL == 10
    character_terms = [canonical_characters(d) for d in CHILDREN]
    characters = [1,1,1]
    for values in character_terms:
        for i, value in enumerate(values):
            characters[i] *= value
    result = dict(
        status='Exact auxiliary counterexample independently verified; A277439 remains unresolved.',
        p=P, q=Q, m=M, root=N, opposite_prime=OPPOSITE,
        own_prime_squares={str(p): p*p for p in (P,Q)},
        H2=True, direct_divisor_indices=CHILDREN,
        primality_trial_results=primality,
        coordinate_order=COORDINATES, canonical_coordinate_terms=terms,
        D_coordinates=total, root_residue_mod_external=N % EXTERNAL,
        root_c_external_valuation=49,
        coordinate_recursion_states=canonical_coordinates.cache_info().currsize,
        character_prime_order=CHARACTER_PRIMES,
        normalized_character_terms=character_terms, D_characters=characters,
        D_character_product=characters[0]*characters[1]*characters[2],
        full_character_recursion_states=canonical_characters.cache_info().currsize,
        root_neighbor_factorizations={str(M): ((P,1),(Q,2)), str(OPPOSITE): ((OPPOSITE,1),)},
        child_neighbor_factorizations={str(d): {str(s): factor(d+s) for s in (-1,1)} for d in CHILDREN},
        seconds=time.monotonic()-started,
        implementation_scope='No kernel import; complete canonical proper-divisor lists, exact integer valuations and local quadratic characters. No full large rational fraction is claimed.',
    )
    Path(__file__).with_name('actual_coupling_failure_audit.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
