"""Exact audits for the integer relation description of odd c-values.

No search or optimization is performed. Inputs are the fixed indices
9,45,99,723 and the already saved 31-term odd unit relation. Canonical
valuation recursion and literal Fraction recursion are implemented here
independently of the older discovery/checking scripts.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, lcm
from pathlib import Path
import json


@cache
def proper(n):
    result = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            result.update((d, n // d))
    return tuple(sorted(result))


def factor(n):
    result = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            result[d] = result.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def add(*weighted_vectors):
    result = defaultdict(int)
    for weight, vector in weighted_vectors:
        for key, value in vector.items():
            result[key] += weight * value
    return dict(sorted((key, value) for key, value in result.items() if value))


@cache
def canonical(n):
    if n < 2:
        return ()
    result = factor(n)
    for m in (n - 1, n + 1):
        for d in proper(m):
            assert d < n
            result = add((1, result), (-1, dict(canonical(d))))
    return tuple(result.items())


@cache
def literal(n):
    if n < 2:
        return Fraction(1)
    value = Fraction(n)
    for m in (n - 1, n + 1):
        for d in proper(m):
            value /= literal(d)
    return value


def literal_vector(n):
    value = literal(n)
    numerator, denominator = value.numerator, value.denominator
    result = {}
    for p in range(2, n + 1):
        if factor(p) != {p: 1}:
            continue
        exponent = 0
        while numerator % p == 0:
            numerator //= p
            exponent += 1
        while denominator % p == 0:
            denominator //= p
            exponent -= 1
        if exponent:
            result[p] = exponent
    assert numerator == denominator == 1
    return result


@cache
def normal_form(n):
    remainder = dict(canonical(n))
    beta = {}
    while any(p > 2 for p in remainder):
        p = max(p for p in remainder if p > 2)
        coefficient = remainder[p]
        beta[p] = coefficient
        remainder = add((1, remainder), (-coefficient, dict(canonical(p))))
    return remainder.get(2, 0), tuple(sorted(beta.items()))


def alpha(m):
    assert m % 2 and factor(m) != {m: 1}
    _, beta = normal_form(m)
    return add((1, {m: 1}), (-1, dict(beta)))


def valuation_of_relation(relation):
    return add(*((coefficient, dict(canonical(n)))
                 for n, coefficient in relation.items()))


def literal_product(relation):
    result = Fraction(1)
    for n, coefficient in relation.items():
        result *= literal(n) ** coefficient
    return result


def determinant_bareiss(matrix):
    a = [row[:] for row in matrix]
    size = len(a)
    assert size and all(len(row) == size for row in a)
    previous, sign = 1, 1
    for k in range(size - 1):
        if not a[k][k]:
            row = next((i for i in range(k + 1, size) if a[i][k]), None)
            if row is None:
                return 0
            a[k], a[row] = a[row], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def main():
    here = Path(__file__).resolve().parent
    saved = json.loads((here.parent / "independent-track/odd_unit_relation.json").read_text())
    relation = {row["n"]: row["multiplicity"] for row in saved["terms"]}
    assert len(relation) == len(saved["terms"]) == 31
    assert max(relation) == 723 and all(n % 2 and a > 0 for n, a in relation.items())

    for n in sorted(set(relation) | {9, 45, 99, 723}):
        assert literal_vector(n) == dict(canonical(n))
    assert valuation_of_relation(relation) == {}
    assert gcd(*relation.values()) == 1

    assert normal_form(9) == (-2, ((3, 2), (5, -1)))
    assert normal_form(45) == (-7, ((3, 2), (7, 1), (11, -2), (23, -1)))
    lam = add((3, alpha(9)), (-1, alpha(45)))
    w = add((7, alpha(9)), (-2, alpha(45)))
    assert valuation_of_relation(lam) == {2: 1}
    assert valuation_of_relation(w) == {}
    assert literal_product(lam) == 2 and literal_product(w) == 1

    def basis(m):
        assert m not in (9, 45)
        t, _ = normal_form(m)
        return add((1, alpha(m)), (-t, lam))

    b99 = basis(99)
    assert b99 == {3: 5, 5: -3, 9: -6, 11: 3, 17: -1,
                   23: 2, 45: 2, 99: 1}
    assert literal_product(b99) == 1

    composite_terms = {n: a for n, a in relation.items() if factor(n) != {n: 1}}
    reconstructed = add((relation.get(9, 0) + 3 * relation.get(45, 0), w),
                        *((a, basis(n)) for n, a in composite_terms.items()
                          if n not in (9, 45)))
    assert reconstructed == relation
    assert sum(a * normal_form(n)[0] for n, a in composite_terms.items()) == 0

    columns = {n: dict(canonical(n)) for n in relation}
    primes = sorted({p for column in columns.values() for p in column})
    minor_indices = sorted(n for n in relation if n != 99)
    minor = [[columns[n].get(p, 0) for n in minor_indices] for p in primes]
    assert len(primes) == len(minor_indices) == 30
    determinant = determinant_bareiss(minor)
    assert determinant == relation[99] == 8906678027

    # One specified embedding of the existing support, using the all-L
    # cubic identity. No factorization or c-value evaluation at this n is
    # needed or claimed; H2 follows from the displayed factor-size bounds.
    L = lcm(*relation)
    embedded_n = L * (2 * L - 3) ** 2 - 1
    assert L >= 3 and L % 2 == 1 and embedded_n % 2 == 0
    assert embedded_n - 1 == (L - 2) * (2 * L - 1) ** 2
    assert L <= 2 * L - 3 and L - 2 <= 2 * L - 1
    assert (2 * L - 3) ** 2 < embedded_n + 1
    assert (2 * L - 1) ** 2 <= embedded_n - 1 < embedded_n + 1
    assert all(1 < d < embedded_n + 1 and (embedded_n + 1) % d == 0
               for d in relation)

    result = {
        "status": "Exact odd unit-relation lattice description audited; A277439 remains open.",
        "declared_fixed_indices": [9, 45, 99, 723],
        "normal_forms": [
            {"n": n, "residual_2_exponent": normal_form(n)[0],
             "odd_prime_c_exponents": dict(normal_form(n)[1])}
            for n in (9, 45, 99, 723)
        ],
        "lambda_odd_c_exponents_product_2": lam,
        "w_odd_c_exponents_product_1": w,
        "signed_unit_relation_max99_coefficient1": b99,
        "saved_relation": {
            "support_size": len(relation), "maximum_index": max(relation),
            "prime_coordinates": len(primes), "coefficient_gcd": 1,
            "unique_primitive_integer_relation": relation,
            "deleted_minor_column": 99, "minor_determinant": determinant,
            "minor_row_primes": primes, "minor_column_indices": minor_indices,
            "minor_matrix": minor,
            "all_literal_fraction_columns_match": True,
            "all_prime_sums_exactly_zero": True,
            "explicit_integer_basis_reconstructs_saved_relation": True,
            "composite_parameter_count": len(composite_terms),
        },
        "H2_embedding_of_saved_support": {
            "L": str(L), "n": str(embedded_n),
            "n_decimal_digits": len(str(embedded_n)),
            "n_plus_one_factors": [str(L), str(2 * L - 3), str(2 * L - 3)],
            "n_minus_one_factors": [str(L - 2), str(2 * L - 1), str(2 * L - 1)],
            "both_neighbors_composite_and_H2_by_factor_bounds": True,
            "all_31_indices_are_proper_divisors_of_n_plus_one": True,
            "does_not_evaluate_the_full_denominator_product": True,
        },
        "limitations": [
            "The rank/minimum-coefficient theorem concerns exactly the saved 31-column support, not all odd indices through 723.",
            "The general integer basis does not classify its intersection with the nonnegative or Boolean coefficient constraints.",
            "A coefficient-one composite maximum occurs in a signed relation and therefore supplies no nonnegative binary unit product.",
            "No search, optimizer, prefix scan or original-counterexample claim is made.",
        ],
    }
    here.joinpath("integer_relation_audit.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {k: v for k, v in result.items() if k != "saved_relation"}
    summary["saved_relation"] = {k: v for k, v in result["saved_relation"].items()
                                 if k not in ("minor_matrix", "unique_primitive_integer_relation",
                                              "minor_row_primes", "minor_column_indices")}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
