#!/usr/bin/env python3
"""Exact diagnostics for the written multiplier and finite-state theorems.

The mathematical proofs, not these finite tests, justify the universal claims.
The standard-library tests use a gcd recursion, independent forward Laurent
polynomials, unsigned source-path counts, and canonical scalar valuations.
SymPy is required for the exact symbolic matrix computation in the main run.
"""
from collections import Counter
from functools import cache
from math import comb, gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


@cache
def divisors(n):
    assert n > 0
    return tuple(sorted({d for k in range(1, isqrt(n) + 1) if n % k == 0
                         for d in (k, n // k)}))


@cache
def kernel(a, b):
    assert a > 0
    if abs(b) >= a:
        return 0
    return int(b == 0) - sum(
        kernel(a // k, shift // k)
        for shift in (b - 1, b + 1)
        for k in divisors(gcd(a, shift)) if k > 1
    )


@cache
def source_paths(a, b):
    """Unsigned paths: zero certifies absence, not signed cancellation."""
    if abs(b) >= a:
        return 0
    return int(b == 0) + sum(
        source_paths(a // k, shift // k)
        for shift in (b - 1, b + 1)
        for k in divisors(gcd(a, shift)) if k > 1
    )


def polynomial_table(limit):
    # No gcd recurrence: expand P_a=1-(z+z^-1)sum_(k|a,k>1)P_(a/k)(z^k).
    table = {}
    for a in range(1, limit + 1):
        row = Counter({0: 1})
        for k in divisors(a):
            if k > 1:
                for b, value in table[a // k].items():
                    row[k * b - 1] -= value
                    row[k * b + 1] -= value
        table[a] = {b: value for b, value in row.items() if value}
    return table


def remove_power(n, p):
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent, n


def ray_formula(d):
    assert d > 0 and d % 2
    if d == 1:
        return -1
    i, rest = remove_power(d, 3)
    if rest == 1:
        return 2 * (-1) ** (i - 1)
    j, rest = remove_power(rest, 5)
    if rest == 7:
        return (-1) ** (i + j + 1) * comb(i + j + 1, j + 1)
    return 0


def height(alpha, beta, gamma):
    base = (-1) ** (alpha + 1)
    if gamma == 0:
        return base
    return base + sum((-1) ** (i + j + 1) * comb(i + j + 1, j + 1)
                      for i in range(alpha + 1) for j in range(beta + 1))


def paired_height(alpha, beta):
    r, s = alpha // 2, beta // 2
    if alpha % 2 == 0 and beta % 2 == 0:
        return -2-r-sum(comb(2*k+2*l-1, 2*l)
                        for k in range(1, r+1) for l in range(1, s+1))
    if alpha % 2 == 0:
        return -1+sum(comb(2*k+2*l, 2*l+1)
                      for k in range(1, r+1) for l in range(s+1))
    if beta % 2 == 0:
        return r+2+sum(comb(2*k+2*l, 2*l)
                       for k in range(r+1) for l in range(1, s+1))
    return 1-sum(comb(2*k+2*l+1, 2*l+1)
                 for k in range(r+1) for l in range(s+1))


def states(a):
    result = [(1, 0)]
    u = 2
    while u <= a:
        result.extend((u, z) for z in range(1-u, u, 2))
        u *= 2
    assert len(result) == 2*a-1
    return result


def transitions(a, u, z):
    result = []
    for sign in (-1, 1):
        shifted = z + sign*u
        for r in divisors(abs(shifted)):
            if r % 2 == 0:
                continue
            v = 1
            while v <= a // u:
                if r*v >= 2:
                    result.append(((u*v, shifted//r), r))
                v *= 2
    return result


def exact_symbolic_system():
    import sympy as sp
    x, y, z = sp.symbols('x y z')
    variables = {3: x, 5: y, 7: z}
    def monomial(n):
        ans = sp.Integer(1)
        for p, variable in variables.items():
            exponent, n = remove_power(n, p)
            ans *= variable**exponent
        assert n == 1
        return ans
    a, b = 4, 1
    ss = states(a)
    index = {value: i for i, value in enumerate(ss)}
    matrix = sp.eye(len(ss))
    source = sp.zeros(len(ss), 1)
    for i, (u, zz) in enumerate(ss):
        if zz > 0 and zz % b == 0 and (zz//b) % 2:
            source[i] = monomial(zz//b)
        for target, r in transitions(a, u, zz):
            matrix[i, index[target]] += monomial(r)
    solution = matrix.inv() * source
    formula = (x-1)/(1+x)-z/((1+x)*(1+x+y))
    assert sp.cancel(solution[0]-formula) == 0
    # Verify every equation separately on the exact simplified solution.
    assert all(sp.cancel(value) == 0 for value in matrix*solution-source)
    return {"states": ss, "initial_rational_function": str(sp.factor(solution[0])),
            "determinant": str(sp.factor(matrix.det()))}


@cache
def canonical_coordinate(n, p):
    if n <= 1:
        return 0
    exponent, rest = remove_power(n, p)
    return exponent - sum(canonical_coordinate(d, p)
                          for m in (n-1, n+1)
                          for d in divisors(m) if 1 < d < m)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def run():
    result = {"scope": "Fixed exact diagnostics; no original-conjecture interval extension."}
    table = polynomial_table(160)
    count = 0
    for a, row in table.items():
        for b in range(-a-1, a+2):
            assert kernel(a, b) == row.get(b, 0)
            count += 1
    result["independent_polynomial_comparisons"] = count

    count = 0
    for a in range(1, 13):
        q = next(n for n in range(2*a, 4*a+2) if is_prime(n))
        for b in range(1, a+1):
            for multiplier in (1, 2, 3, 5, 9, 15):
                d = q*multiplier
                for sign in (-1, 1):
                    assert source_paths(a*d, sign*b*d) == 0
                    assert kernel(a*d, sign*b*d) == 0
                    count += 1
    assert source_paths(28, 7) > 0 and kernel(28, 7) == -1
    result["unsigned_rough_path_checks"] = count

    count = 0
    for d in range(1, 5002, 2):
        assert kernel(4*d, d) == ray_formula(d)
        count += 1
    for i in range(8):
        for j in range(6):
            for multiplier in (1, 7, 49, 11, 77):
                d = multiplier*3**i*5**j
                assert kernel(4*d, d) == ray_formula(d)
                count += 1
    result["ray_formula_checks"] = count

    count = 0
    for alpha in range(21):
        for beta in range(21):
            value = height(alpha, beta, 1)
            assert value == paired_height(alpha, beta)
            assert (value == 0) == (alpha == beta == 1)
            count += 1
    result["height_pairing_checks"] = count

    count = 0
    for u in range(1, 1002, 2):
        alpha, rest = remove_power(u, 3)
        beta, rest = remove_power(rest, 5)
        gamma, rest = remove_power(rest, 7)
        value = sum(kernel(4*d, d) for d in divisors(u))
        assert value == height(alpha, beta, gamma)
        for eps in (-1, 1):
            if u > 1:
                assert -kernel(4*u, u+eps) == value-ray_formula(u)
                count += 1
    result["odd_multiplier_kernel_checks"] = count
    result["symbolic_system"] = exact_symbolic_system()

    originals = []
    # Declared rough-factor cases include a zero H, an odd-t zero, and both signs.
    for u, t, p in [(11, 0, 47), (11, 1, 89), (11, 2, 179),
                    (33, 0, 137), (1155, 0, 4621)]:
        L = (2**t)*u
        assert p > 4*L and is_prime(p)
        alpha, rest = remove_power(u, 3)
        beta, rest = remove_power(rest, 5)
        gamma, rest = remove_power(rest, 7)
        expected = height(alpha, beta, gamma) if t % 2 == 0 else 0
        for sig, eps in ((-1,-1),(-1,1),(1,-1),(1,1)):
            n = L*(4*p+sig)+eps
            got = -canonical_coordinate(n, p)
            assert n % p != 0 and got == expected
            originals.append({"u":u,"t":t,"p":p,"sigma":sig,"epsilon":eps,
                              "n":n,"denominator_coordinate":got})
    result["canonical_coordinate_checks"] = originals
    (HERE/'audit_results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key:value for key,value in result.items()
                      if key not in ('canonical_coordinate_checks', 'symbolic_system')}, indent=2))
    print('Canonical cases:',len(originals),'Symbolic initial function:',
          result['symbolic_system']['initial_rational_function'])


if __name__ == '__main__':
    run()
