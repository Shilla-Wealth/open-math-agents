"""Independent literal-rational audit of the odd-pair height failures.

Canonical c-values are Fractions. Their complete prime vectors are
obtained by dividing numerator and denominator by a finite prime table,
not by reusing the originating scalar recurrence or valuation sieve.
Only the listed roots/terms are evaluated; the prime table is an
arithmetic factoring aid, not a prefix scan of the conjecture.
"""

from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


ODD_ROOTS = (3, 35, 99, 165, 323, 723, 1421, 1423, 2909, 2911,
             329, 331, 4339, 4341, 19683)
FACTOR_BOUND = max(ODD_ROOTS) + 1
_is_prime = [True] * (FACTOR_BOUND + 1)
_is_prime[0] = _is_prime[1] = False
for _p in range(2, isqrt(FACTOR_BOUND) + 1):
    if _is_prime[_p]:
        for _multiple in range(_p * _p, FACTOR_BOUND + 1, _p):
            _is_prime[_multiple] = False
PRIMES = tuple(p for p in range(2, FACTOR_BOUND + 1) if _is_prime[p])


@cache
def proper(m):
    result = set()
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            result.update((d, m // d))
    return tuple(sorted(result))


@cache
def c(n):
    if n < 2:
        return Fraction(1)
    value = Fraction(n)
    for m in (n - 1, n + 1):
        for d in proper(m):
            value /= c(d)
    return value


@cache
def D(m):
    return prod((c(d) for d in proper(m)), start=Fraction(1))


def factor_fraction(value, bound=FACTOR_BOUND):
    numerator, denominator = value.numerator, value.denominator
    result = {}
    for p in PRIMES:
        if p > bound or numerator == denominator == 1:
            break
        exponent = 0
        while numerator % p == 0:
            numerator //= p
            exponent += 1
        while denominator % p == 0:
            denominator //= p
            exponent -= 1
        if exponent:
            result[p] = exponent
    assert numerator == denominator == 1, (numerator, denominator, bound)
    return result


@cache
def column(n):
    return tuple(factor_fraction(c(n), n).items())


@cache
def prime_height(p):
    if p == 2:
        return 1
    assert _is_prime[p]
    coordinates = dict(column(p))
    assert coordinates[p] == 1 and all(q <= p for q in coordinates)
    return -sum(exponent * prime_height(q)
                for q, exponent in coordinates.items() if q < p)


def height(value):
    return sum(exponent * prime_height(p)
               for p, exponent in factor_fraction(value).items())


def fraction_record(value):
    return [str(value.numerator), str(value.denominator)]


def E(m):
    odd_part = m
    next_power_of_two = 2
    while odd_part % 2 == 0:
        odd_part //= 2
        next_power_of_two *= 2
    divisors = (1,) + proper(odd_part) if odd_part > 1 else ()
    return prod((c(next_power_of_two * d) for d in divisors), start=Fraction(1))


def h2(n):
    return all(_is_prime[m] or all(p * p < n + 1
               for p in factor_fraction(Fraction(m), m))
               for m in (n - 1, n + 1))


def embedding(L, selected):
    assert L >= 4 and L % 2 == 0 and all(L % d == 0 for d in selected)
    n = L * (2 * L - 3) ** 2 - 1
    assert n % 2 == 1 and n - 1 == (L - 2) * (2 * L - 1) ** 2
    assert L <= 2 * L - 3 and L - 2 <= 2 * L - 1
    assert (2 * L - 3) ** 2 < n + 1 and (2 * L - 1) ** 2 < n - 1
    assert all(1 < d < n + 1 and (n + 1) % d == 0 for d in selected)
    selected_product = prod((c(d) for d in selected), start=Fraction(1))
    return {"L": L, "odd_H2_root": str(n), "selected_direct_children": selected,
            "height_of_selected_product": height(selected_product),
            "factor_identity_and_H2_bounds_verified": True,
            "complete_large_root_product_not_evaluated": True}


def main():
    rows = []
    for n in ODD_ROOTS:
        left, right = D(n - 1), D(n + 1)
        product = left * right
        assert c(n) * product == n
        left_height, right_height = height(left), height(right)
        source_height, term_height = height(Fraction(n)), height(c(n))
        product_height = height(product)
        assert product_height == left_height + right_height == source_height - term_height
        m = (n - 1) // 2
        assert D(2 * m) == c(m) * D(m) * E(m)
        assert D(2 * (m + 1)) == c(m + 1) * D(m + 1) * E(m + 1)
        assert product == Fraction(m * (m + 1)) * E(m) * E(m + 1) / (D(m - 1) * D(m + 2))
        rows.append({"n": n, "H2": h2(n), "T_D_pair": [left_height, right_height],
                     "T_S": product_height, "T_c": term_height,
                     "T_integer_source": source_height,
                     "S_fraction": fraction_record(product),
                     "S_prime_exponents": factor_fraction(product)})
    by_n = {row["n"]: row for row in rows}
    assert by_n[3]["T_S"] == 1
    assert (by_n[19683]["T_c"], by_n[19683]["T_integer_source"],
            by_n[19683]["T_S"]) == (10, 9, -1)
    assert not by_n[19683]["H2"]
    assert 19682 == 2 * 13 * 757 and _is_prime[757] and 757 ** 2 > 19684

    assert height(c(2170)) == -3
    assert height(Fraction(2170)) == 19
    assert (height(D(2169)), height(D(2171))) == (22, 0)
    assert 2169 == 3 ** 2 * 241 and 2171 == 13 * 167
    assert height(c(723)) == 24 and height(c(9)) == -2
    assert height(c(165)) == -23 and height(c(330)) == 10
    assert height(c(165) * c(330)) == -13
    assert D(164) * D(166) < 1  # Exact real-size comparison, not inferred from T.

    embeddings = [embedding(4340, [2170]), embedding(330, [165, 330])]
    # Include all recursively required prime weights, and audit their
    # defining odd-prime-column equalities. A closure set avoids causing
    # any new unrelated prime evaluations.
    required = needed_primes(rows)
    stack = list(required)
    while stack:
        p = stack.pop()
        if p == 2:
            continue
        for q, _ in column(p):
            if q < p and q not in required:
                required.add(q)
                stack.append(q)
    weights = {p: prime_height(p) for p in sorted(required)}
    for p in required - {2}:
        assert sum(e * weights[q] for q, e in column(p)) == 0

    result = {
        "status": "Global odd-pair height positivity and local dyadic positivity are false; H2-only full-pair positivity remains unproved.",
        "method": "literal canonical Fractions followed by complete prime factorization and triangular basis elimination",
        "declared_odd_roots": ODD_ROOTS, "odd_root_records": rows,
        "dyadic_pair_identity_checked_at_each_declared_root": True,
        "even_term_failure": {"n": 2170, "source_height": 19,
                              "neighbor_product_heights": [22, 0], "term_height": -3,
                              "c_fraction": fraction_record(c(2170))},
        "dyadic_pair_failure": {"indices": [165, 330], "term_heights": [-23, 10],
                                "product_height": -13,
                                "product_fraction": fraction_record(c(165) * c(330))},
        "odd_H2_parent_embeddings": embeddings,
        "prime_basis_weights": weights,
        "literal_c_states": c.cache_info().currsize,
        "scope": [
            "The negative full odd-pair height at19683 is H1, not an H2 counterexample to the restricted sign claim.",
            "The two large H2 embeddings certify the presence of negative-height children, not the height of the complete parent product.",
            "Every displayed S is nonunit; no original counterexample or verification interval is claimed.",
        ],
    }
    target = Path(__file__).with_name("height_failures_audit.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"odd_heights": [{k: row[k] for k in ("n", "H2", "T_D_pair", "T_S")}
                                      for row in rows],
                      "even_term_failure": result["even_term_failure"],
                      "dyadic_pair_failure": result["dyadic_pair_failure"],
                      "H2_embeddings": embeddings,
                      "literal_c_states": result["literal_c_states"],
                      "prime_basis_weights": len(weights)}, indent=2))


def needed_primes(rows):
    result = {2, 3, 5, 7, 11, 13, 17, 31, 241}
    for row in rows:
        result.update(row["S_prime_exponents"])
        result.update(factor_fraction(Fraction(row["n"])))
    for n in (165, 330, 723, 2170):
        result.update(p for p, _ in column(n))
    return result


if __name__ == "__main__":
    main()
