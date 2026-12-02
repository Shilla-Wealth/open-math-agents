#!/usr/bin/env python3
"""Independent finite-state/rational-series audit; requires SymPy."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, isqrt
import json
import sympy as sp


@lru_cache(None)
def divisors(n):
    result = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            result.append(d)
            if d * d != n:
                result.append(n // d)
    return tuple(sorted(result))


@lru_cache(None)
def kernel(a, b):
    if abs(b) >= a:
        return 0
    return int(b == 0) - sum(
        kernel(a // q, (b - e) // q)
        for e in (-1, 1)
        for q in divisors(gcd(a, b - e)) if q > 1
    )


def states(a):
    return [(1, 0)] + [(u, z) for u in divisors(a) if u > 1
                       for z in range(1 - u, u) if gcd(z, u) == 1]


def transitions(a, state):
    u, z = state
    return [(r, (u * v, (z + e * u) // r))
            for e in (-1, 1)
            for r in divisors(abs(z + e * u))
            for v in divisors(a // u) if r * v >= 2
            and gcd((z + e * u) // r, u * v) == 1]


def state_value(a, b, state, y):
    u, z = state
    if (b * y - z) % u or gcd(y, u) != 1:
        return 0
    return kernel(a // u * y, (b * y - z) // u)


def coefficient_formula(d):
    exponents = dict(sp.factorint(d))
    if d == 1:
        return -1
    if set(exponents) == {3}:
        return 2 * (-1) ** (exponents[3] - 1)
    if set(exponents) <= {3, 5, 7} and exponents.get(7) == 1:
        i, j = exponents.get(3, 0), exponents.get(5, 0)
        return (-1) ** (i + j + 1) * comb(i + j + 1, j + 1)
    return 0


def h_direct(alpha, beta):
    return (-1) ** (alpha + 1) + sum(
        (-1) ** (i + j + 1) * comb(i + j + 1, j + 1)
        for i in range(alpha + 1) for j in range(beta + 1))


def h_paired(alpha, beta):
    r, s = alpha // 2, beta // 2
    if alpha % 2 == 0 and beta % 2 == 0:
        return -2 - r - sum(comb(2*k+2*l-1, 2*l)
                            for k in range(1, r+1) for l in range(1, s+1))
    if alpha % 2 == 0:
        return -1 + sum(comb(2*k+2*l, 2*l+1)
                        for k in range(1, r+1) for l in range(s+1))
    if beta % 2 == 0:
        return r + 2 + sum(comb(2*k+2*l, 2*l)
                           for k in range(r+1) for l in range(1, s+1))
    return 1 - sum(comb(2*k+2*l+1, 2*l+1)
                   for k in range(r+1) for l in range(s+1))


def paths(i, j):
    for east_positions in combinations(range(i+j), i):
        east = set(east_positions)
        yield ''.join('E' if k in east else 'N' for k in range(i+j))


def main():
    transition_checks = 0
    for a in (2, 4, 8):
        ss = states(a)
        assert len(ss) == 2 * a - 1
        for state in ss:
            for r, target in transitions(a, state):
                assert target in ss and r < 2 * state[0]
                assert r != 1 or target[0] > state[0]
        for b in range(1, a, 2):
            for state in ss:
                u, z = state
                for y in range(1, 46, 2):
                    source = int(b * y == z)
                    rhs = source - sum(
                        state_value(a, b, target, y // r)
                        for r, target in transitions(a, state) if y % r == 0)
                    assert rhs == state_value(a, b, state, y), (
                        a, b, state, y, rhs)
                    transition_checks += 1

    general_transition_checks = 0
    for a in range(2, 11):
        ss = states(a)
        assert len(ss) == 2 * a - 1
        for state in ss:
            for r, target in transitions(a, state):
                assert target in ss and r < 2 * state[0]
                assert r != 1 or target[0] > state[0]
        for b in range(1, a):
            if gcd(a, b) != 1:
                continue
            for state in ss:
                u, z = state
                for y in range(1, 36):
                    rhs = int(b*y == z) - sum(
                        state_value(a, b, target, y // r)
                        for r, target in transitions(a, state) if y % r == 0)
                    assert rhs == state_value(a, b, state, y), (a, b, state, y)
                    general_transition_checks += 1

    x3, x5, x7 = sp.symbols('x3 x5 x7')
    prime_symbols = {3: x3, 5: x5, 7: x7}
    def monomial(n):
        return sp.prod(prime_symbols[p] ** e for p, e in sp.factorint(n).items())
    ss = states(4)
    where = {state: i for i, state in enumerate(ss)}
    matrix = sp.eye(len(ss))
    source = sp.zeros(len(ss), 1)
    for state, i in where.items():
        u, z = state
        if z > 0:
            source[i] = monomial(z)
        for r, target in transitions(4, state):
            matrix[i, where[target]] += monomial(r)
    assert matrix.subs({x3: 0, x5: 0, x7: 0}).det() == 1
    solution = matrix.inv() * source
    initial = sp.factor(solution[where[(1, 0)]])
    expected = (x3 - 1) / (1 + x3) - x7 / ((1 + x3) * (1 + x3 + x5))
    assert sp.cancel(initial - expected) == 0
    d = (1+x5)**2-x3**2
    gp = -(1+x3+x5+x3*x7)/((1+x3)*d)
    gm = (1-x3)/(1+x3) + ((1+x5)*(1+x7)+x3)/((1+x3)*d)
    assert sp.cancel(solution[where[(2, -1)]] + solution[where[(4, -1)]] - gp) == 0
    assert sp.cancel(solution[where[(2, 1)]] + solution[where[(4, 1)]] - gm) == 0

    x2 = sp.symbols('x2')
    general_symbols = {2: x2, 3: x3, 5: x5}
    def monomial_general(n):
        return sp.prod(general_symbols[p]**e for p,e in sp.factorint(n).items())
    s3 = states(3)
    w3 = {state:i for i,state in enumerate(s3)}
    m3, source3 = sp.eye(len(s3)), sp.zeros(len(s3), 1)
    for state,i in w3.items():
        u,z = state
        if z > 0:
            source3[i] = monomial_general(z)
        for r,target in transitions(3,state):
            m3[i,w3[target]] += monomial_general(r)
    solution3 = m3.inv()*source3
    expected3 = (x2**2-1)/(1+x2+x2**2-x2*x5)
    assert sp.cancel(solution3[w3[(1,0)]]-expected3)==0

    coefficient_checks = 0
    for alpha in range(5):
        for beta in range(4):
            for gamma in range(3):
                for rough in (1, 11):
                    n = 3**alpha * 5**beta * 7**gamma * rough
                    assert coefficient_formula(n) == kernel(4*n, n), n
                    coefficient_checks += 1

    parity_checks = 0
    for alpha in range(17):
        for beta in range(17):
            h = h_direct(alpha, beta)
            assert h == h_paired(alpha, beta)
            assert (h == 0) == (alpha == beta == 1)
            if alpha >= 1 and beta >= 1:
                assert abs(h) < comb(alpha+beta+1, beta+1)
            parity_checks += 1

    cancellation_checks = 0
    for alpha in range(8):
        for beta in range(7):
            for gamma in range(4):
                for rough in (1, 11):
                    n = 3**alpha * 5**beta * 7**gamma * rough
                    if n == 1:
                        continue
                    h = (-1)**(alpha+1) if gamma == 0 else h_direct(alpha, beta)
                    predicted_zero = (n in (21, 63)
                                      or alpha == beta == 1 and gamma >= 1 and n != 105)
                    assert (h - coefficient_formula(n) == 0) == predicted_zero
                    cancellation_checks += 1

    injection_checks = 0
    for a in range(1, 7):
        for b in range(2, 8):
            image = set()
            count = 0
            for i in range(a):
                for j in range(b):
                    if (i-a+1) % 2 or (j-b+1) % 2:
                        continue
                    for prefix in paths(i, j):
                        target = prefix + 'EN' + 'E'*(a-i-1) + 'N'*(b-j-1)
                        assert target not in image
                        image.add(target)
                        count += 1
            assert len(image) == count <= comb(a+b, b)
            if b % 2:
                assert 'N'*b + 'E'*a not in image
                assert 'N' + 'E'*a + 'N'*(b-1) not in image
                if a % 2 == 0:
                    assert 'E'*(a-1) + 'N'*b + 'E' not in image
            injection_checks += 1

    print(json.dumps(dict(
        transition_checks=transition_checks,
        general_transition_checks=general_transition_checks,
        rational_initial=str(initial),
        rational_identity=True,
        rational_branch_identities=True,
        non_dyadic_rational_initial=str(expected3),
        non_dyadic_rational_identity=True,
        coefficient_checks=coefficient_checks,
        parity_and_h_zero_checks=parity_checks,
        odd_multiplier_cancellation_checks=cancellation_checks,
        finite_path_injection_checks=injection_checks,
        scope='Exact fixed diagnostics and symbolic identity; not a Lean proof or interval extension'
    ), indent=2))


if __name__ == '__main__':
    main()
