"""Independent exact audit of the weighted divisor-kernel theorem.

This file imports neither kernel_polynomial.py nor its computed outputs.
It checks the direct resolvent proof and the explicit positive expansion
in increments w_d-2. Finite checks supplement the written argument.
"""
from functools import lru_cache
from math import comb, prod
from pathlib import Path
import json

from sympy import Matrix, Rational, divisors, factorint


@lru_cache(None)
def ds(n):
    return tuple(map(int, divisors(n)))


@lru_cache(None)
def liouville(n):
    return (-1) ** sum(map(int, factorint(n).values()))


@lru_cache(None)
def ordered_squarefree_count(n):
    # For k ordered squarefree factors, choose a binary incidence column
    # of weight alpha for every prime exponent alpha, then exclude empty
    # factor positions by inclusion-exclusion. This is independent of the
    # squarefree-divisor recurrence used in the originating implementation.
    exponents = tuple(map(int, factorint(n).values()))
    total = 0
    for k in range(sum(exponents) + 1):
        for j in range(k + 1):
            count = prod(comb(k - j, e) if e <= k - j else 0 for e in exponents)
            total += (-1) ** j * comb(k, j) * count
    return total


def add_term(poly, monomial, coefficient):
    value = poly.get(monomial, 0) + coefficient
    if value:
        poly[monomial] = value
    else:
        poly.pop(monomial, None)


def shifted_weight_polynomial(a):
    # Each monomial is a tuple of divisors: their variables are v_d=w_d-2.
    values = {}
    for d in reversed(ds(a)):
        out = {(): 1}
        for e in ds(a):
            if e > d and e % d == 0:
                for monomial, coefficient in values[e].items():
                    add_term(out, monomial, -2 * coefficient)
                    add_term(out, (d,) + monomial, -coefficient)
        values[d] = out
    return {m: liouville(a) * c for m, c in values[1].items()}


def all_chains(a):
    def extend(prefix):
        for d in ds(a):
            if not prefix or (d > prefix[-1] and d % prefix[-1] == 0):
                current = prefix + (d,)
                yield current
                yield from extend(current)
    yield from extend(())


def predicted_coefficient(a, chain):
    first = 2 * ordered_squarefree_count(chain[0]) - int(chain[0] == 1)
    middle = prod(ordered_squarefree_count(v // u) for u, v in zip(chain, chain[1:]))
    m = a // chain[-1]
    tail = (ordered_squarefree_count(m) - liouville(m)) // 2
    return first * middle * tail


@lru_cache(None)
def kernel(a, b):
    if abs(b) >= a:
        return 0
    value = int(b == 0)
    for q in ds(a)[1:]:
        for epsilon in (-1, 1):
            if (b - epsilon) % q == 0:
                value -= kernel(a // q, (b - epsilon) // q)
    return value


def main():
    count_checks = chain_checks = inverse_checks = resolvent_checks = 0
    for a in range(1, 301):
        r = ordered_squarefree_count(a)
        assert r > 0 and r % 2 == 1
        assert r == (1 if a == 1 else sum(
            ordered_squarefree_count(a // d) for d in ds(a)[1:]
            if all(e == 1 for e in factorint(d).values())
        ))
        poly = shifted_weight_polynomial(a)
        assert poly[()] == r
        assert all(c >= 0 for c in poly.values())
        assert all(all(v > u and v % u == 0 for u, v in zip(m, m[1:])) for m in poly)
        for chain in all_chains(a):
            assert poly.get(chain, 0) == predicted_coefficient(a, chain), (a, chain)
            chain_checks += 1
        count_checks += 1

    matrix_inputs = tuple(range(1, 101)) + (120, 144, 180, 210, 240, 360)
    for a in matrix_inputs:
        dd = ds(a)
        size = len(dd)
        identity = Matrix.eye(size)
        zeta = Matrix(size, size, lambda i, j: int(dd[j] % dd[i] == 0))
        bmat = zeta - identity
        ones = Matrix.ones(size, 1)
        m2 = identity + 2 * bmat
        q2 = m2.inv() * ones
        for i, d in enumerate(dd):
            assert q2[i] == liouville(a // d) * ordered_squarefree_count(a // d)
        # Include zero T entries and rational weights below 2 for the
        # inverse-entry sign statement; only >=2 weights get the Q bound.
        for mode in (0, 1, 2):
            weights = [Rational(1) if mode == 0 else
                       Rational(1) + Rational((a + 3*d) % 7, 5) if mode == 1 else
                       Rational(2) + Rational((a + 5*d) % 11, 7) for d in dd]
            wmat = Matrix.diag(*weights)
            m = identity + wmat * bmat
            inverse = m.inv()
            q = inverse * ones
            for i, d in enumerate(dd):
                for j, e in enumerate(dd):
                    if e % d:
                        assert inverse[i, j] == 0
                    else:
                        signed = liouville(e // d) * inverse[i, j]
                        assert signed >= 0
                        if mode == 2:
                            assert signed > 0
                    inverse_checks += 1
            if mode == 2:
                delta = wmat - 2 * identity
                assert q == q2 - inverse * delta * bmat * q2
                rhs = Rational(ordered_squarefree_count(a))
                for j, d in enumerate(dd):
                    tail = (ordered_squarefree_count(a // d) - liouville(a // d)) // 2
                    rhs += (weights[j] - 2) * liouville(d) * inverse[0, j] * tail
                assert liouville(a) * q[0] == rhs
                assert rhs >= ordered_squarefree_count(a)
                resolvent_checks += 1

    evaluations = moment_checks = 0
    for a in range(1, 101):
        coefficients = {b: kernel(a, b) for b in range(1 - a, a)}
        assert sum(coefficients.values()) == liouville(a) * ordered_squarefree_count(a)
        for z in (Rational(1, 3), Rational(2, 3), Rational(1), Rational(3, 2), Rational(2)):
            value = sum(v * z**b for b, v in coefficients.items())
            signed = liouville(a) * value
            assert signed >= ordered_squarefree_count(a)
            if a > 1 and z != 1:
                assert signed > ordered_squarefree_count(a)
            evaluations += 1
        for k in range(1, 5):
            moment = liouville(a) * sum(v * b**(2*k) for b, v in coefficients.items())
            assert moment == 0 if a == 1 else moment > 0
            moment_checks += 1

    result = {
        "status": "Independent exact checks passed; written weighted-kernel theorem accepted; original A277439 remains open.",
        "independent_ordered_factorization_counts": count_checks,
        "explicit_shifted_weight_chain_coefficients": chain_checks,
        "generic_exact_matrix_inverse_entries": inverse_checks,
        "direct_resolvent_identities": resolvent_checks,
        "positive_rational_evaluations": evaluations,
        "strict_even_moment_checks": moment_checks,
        "failures": [],
    }
    Path(__file__).with_name("independent_review_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
