#!/usr/bin/env python3
"""Independent exact audits of two principal-divisor obstruction examples.

Canonical computations use forward proper-divisor propagation.  There
is no recursive Fraction evaluation or import from either author's probe.
All source primality checks are exhaustive trial division.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent


def proper_divisors(n):
    out = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            out.update((d, n // d))
    return sorted(out)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def factor(n):
    out = {}
    for p in range(2, isqrt(n) + 1):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def scalar_forward(limit, p):
    """v_p(c(n)) and v_p(D(n)) via one independent integer array."""
    assert is_prime(p)
    divisor_product = [0] * (limit + 2)
    values = [0] * (limit + 1)
    for n in range(2, limit + 1):
        rest, source = n, 0
        while rest % p == 0:
            rest //= p
            source += 1
        values[n] = source - divisor_product[n - 1] - divisor_product[n + 1]
        for multiple in range(2 * n, limit + 2, n):
            divisor_product[multiple] += values[n]
    return values


def vector_forward(limit):
    divisor_product = [defaultdict(int) for _ in range(limit + 2)]
    values = {}
    for n in range(2, limit + 1):
        out = defaultdict(int, factor(n))
        for m in (n - 1, n + 1):
            for p, exponent in divisor_product[m].items():
                out[p] -= exponent
        out = {p: e for p, e in out.items() if e}
        values[n] = out
        for multiple in range(2 * n, limit + 2, n):
            for p, exponent in out.items():
                divisor_product[multiple][p] += exponent
    return values


def product_vector(indices, vectors):
    out = defaultdict(int)
    for n in indices:
        for p, exponent in vectors[n].items():
            out[p] += exponent
    return {p: e for p, e in out.items() if e}


def vector_fraction(vector):
    numerator = denominator = 1
    for p, exponent in vector.items():
        if exponent > 0:
            numerator *= p ** exponent
        else:
            denominator *= p ** (-exponent)
    return Fraction(numerator, denominator)


def subtract_vectors(left, right):
    out = defaultdict(int, left)
    for p, exponent in right.items():
        out[p] -= exponent
    return {p: e for p, e in out.items() if e}


def children(n):
    # Concatenation, not union: odd roots have the child 2 twice.
    return proper_divisors(n - 1) + proper_divisors(n + 1)


def kernel_polynomials(limit):
    result = [None] * (limit + 1)
    for a in range(1, limit + 1):
        out = defaultdict(int, {0: 1})
        for quotient in range(2, a + 1):
            if a % quotient:
                continue
            for offset, coefficient in result[a // quotient].items():
                out[quotient * offset - 1] -= coefficient
                out[quotient * offset + 1] -= coefficient
        result[a] = {t: e for t, e in out.items() if e}
    return result


def audit_squarefree(vectors):
    p, q, r = 73, 67, 61
    assert all(is_prime(t) for t in (p, q, r))
    m = p * q * r
    n = m - 1
    assert m == 298351 and n == 298350
    assert is_prime(m - 2)
    assert all(t * t < n + 1 for t in (p, q, r))
    ds = proper_divisors(m)
    assert ds == [61, 67, 73, 4087, 4453, 4891]
    scalar = {prime: scalar_forward(max(ds), prime) for prime in (p, q, r)}
    own = {prime: sum(scalar[prime][d] for d in ds) for prime in scalar}
    assert own == {73: -1, 67: 1, 61: 0}
    assert [scalar[73][d] for d in ds] == [0, 0, 1, -4, 1, 1]
    for prime, values in scalar.items():
        assert all(values[d] == vectors[d].get(prime, 0) for d in ds)
    total = product_vector(ds, vectors)
    fraction = vector_fraction(total)
    assert fraction.numerator.bit_length() == 306
    assert fraction.denominator.bit_length() == 853
    polynomials = kernel_polynomials(56)
    assert q * r == 56 * p - 1 == 4087
    assert polynomials[56].get(-1, 0) == -4
    # Exact strict-band endpoint calculation isolates the a=56 alias.
    alias_min = (q * r) // (p + 1) + 1
    alias_max = (q * r - 1) // (p - 1)
    assert alias_min == alias_max == 56 and q * r < p * p
    assert proper_divisors(n - 1) == []
    c_root = subtract_vectors(factor(n), total)
    assert c_root.get(73) == 1 and c_root.get(67) == -1
    return {"n": n, "m": m, "factorization_m": {61: 1, 67: 1, 73: 1},
            "opposite_neighbor": n - 1, "opposite_neighbor_prime": True,
            "trial_division_through": isqrt(n - 1), "H2_composite_neighbor_bound": True,
            "proper_divisors": ds, "own_prime_valuations": own,
            "p73_divisor_contributions": [scalar[73][d] for d in ds],
            "cofactor": q * r, "unique_alias": 56, "offset": -1,
            "C56_minus1": polynomials[56][-1],
            "D_numerator": str(fraction.numerator), "D_denominator": str(fraction.denominator),
            "D_numerator_bits": fraction.numerator.bit_length(),
            "D_denominator_bits": fraction.denominator.bit_length(),
            "D_prime_valuations": dict(sorted(total.items())),
            "c_n_p73_valuation": c_root[73], "c_n_p67_valuation": c_root[67],
            "canonical_scalar_and_vector_agree": True,
            "scope": "A negative largest-own-prime valuation at an actual H2 neighbor product; not a conjecture counterexample."}


def audit_replacement(vectors):
    n = 148
    original = children(n)
    retained = Counter([3, 7, 21])
    assert original == [3, 7, 21, 49]
    assert is_prime(149) and factor(147) == {3: 1, 7: 2}
    original_vector = product_vector(original, vectors)
    original_fraction = vector_fraction(original_vector)
    c49 = vector_fraction(vectors[49])
    assert c49 == Fraction(91, 307200)
    assert original_fraction == Fraction(120393, 360448000) != 1
    assert vectors[49][7] == 1
    # The exhaustive classification is proved in the accompanying note:
    # odd neighbor m divisible by21: m/3<49 => m=63 or105;
    # even neighbor m divisible by21: m/2<49 => m=42 or84.
    even_roots = sorted({m + sign for m in (63, 105) for sign in (-1, 1)})
    odd_roots = sorted({m + sign for m in (42, 84) for sign in (-1, 1)})
    expected = {62: Fraction(207360, 91), 64: Fraction(28800, 49),
                104: Fraction(400000, 4641), 106: Fraction(400000, 4641),
                41: Fraction(1342177280000, 273), 43: Fraction(1522532352, 91),
                83: Fraction(147783680, 117), 85: Fraction(4508876800000, 11583)}
    rows = []
    for k in even_roots + odd_roots:
        actual = children(k)
        multiset = Counter(actual)
        assert all(multiset[d] >= count for d, count in retained.items())
        assert max(actual) < 49
        added = list((multiset - retained).elements())
        v_added = product_vector(added, vectors)
        v_ratio = subtract_vectors(product_vector(actual, vectors), original_vector)
        ratio = vector_fraction(v_ratio)
        assert ratio == expected[k] and ratio.denominator > 1
        assert ratio == vector_fraction(v_added) / c49
        scalar7 = scalar_forward(max(actual + [49]), 7)
        assert sum(scalar7[d] for d in added) - scalar7[49] == v_ratio.get(7, 0)
        if k % 2:
            assert actual.count(2) == 2 and v_ratio[13] == -1
        rows.append({"k": k, "parity": "even" if k % 2 == 0 else "odd",
                     "child_multiset": sorted(actual), "added_multiset": sorted(added),
                     "added_p7_valuation": v_added.get(7, 0),
                     "ratio": str(ratio), "ratio_prime_valuations": dict(sorted(v_ratio.items())),
                     "ratio_integral": False})
    assert [row["added_p7_valuation"] for row in rows[:4]] == [0, -1, 0, 0]
    return {"n": n, "actual_child_set": original, "retained_set": list(retained),
            "S148": str(original_fraction), "c49": str(c49),
            "even_candidate_roots": even_roots, "odd_candidate_roots": odd_roots,
            "ratios": rows, "even_claim_verified": True,
            "all_parities_multiset_extension_verified": True,
            "scope": "No unconditionally integral replacement ratio while retaining these children and reducing the maximum; S148 is not1, so this does not refute a descent conditional on a unit original product."}


def audit_unconditional_replacement(vectors):
    original = product_vector(children(148), vectors)
    assert original[13] == 1 and original[7] == 3
    scalar13 = scalar_forward(48, 13)
    coordinate13 = {d: scalar13[d] for d in range(2, 49) if scalar13[d]}
    assert coordinate13 == {13: 1, 25: -1, 26: 1, 27: -1, 38: -1, 39: 1, 40: -1}
    # An odd neighbor 13*u with all proper divisors<49 permits u prime
    # and<49 or u=9.  An even neighbor permits only u=2,4,6.
    odd_cofactors = sorted([u for u in range(3, 49, 2) if is_prime(u)] + [9])
    assert odd_cofactors == [3, 5, 7, 9, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    assert [u for u in range(3, 49, 2) if max(proper_divisors(13 * u)) < 49] == odd_cofactors
    even_cofactors = [2, 4, 6]
    assert [u for u in range(2, 49, 2) if max(proper_divisors(13 * u)) < 49] == even_cofactors
    even_roots = sorted({13 * u + sign for u in odd_cofactors for sign in (-1, 1)
                         if max(children(13 * u + sign), default=0) < 49})
    odd_roots = sorted({13 * u + sign for u in even_cofactors for sign in (-1, 1)
                        if max(children(13 * u + sign), default=0) < 49})
    assert even_roots == [38, 40, 64, 66, 90, 92, 116, 118, 142, 144, 168, 222, 300, 378, 402, 480, 558, 612]
    assert odd_roots == [25, 27, 51, 53, 77, 79]
    scalar7 = scalar_forward(48, 7)
    records = []
    for k in even_roots + odd_roots:
        actual = children(k)
        assert 13 in actual and max(actual) < 49
        v13 = sum(scalar13[d] for d in actual)
        v7 = sum(scalar7[d] for d in actual)
        vector = product_vector(actual, vectors)
        assert v13 == vector.get(13, 0) >= 1
        assert v7 == vector.get(7, 0) <= 1
        records.append({"k": k, "parity": "even" if k % 2 == 0 else "odd",
                        "child_multiset": sorted(actual), "v13_S": v13, "v7_S": v7,
                        "v7_ratio_to_S148": v7 - original[7]})
    assert [row["v7_S"] for row in records[:18]] == [-1, -1, 1, -1, 0, 1, 0, 1, -1, -2, -1, -1, -2, -2, 0, -1, -3, -1]
    assert [(row["v13_S"], row["v7_S"]) for row in records[18:]] == [(1, -1), (1, 1), (1, 0), (1, -2), (2, 1), (2, 0)]
    return {"S148_prime_valuations": {13: 1, 7: 3},
            "v13_c_nonzero_below_49": coordinate13,
            "allowed_odd_neighbor_cofactors": odd_cofactors,
            "allowed_even_neighbor_cofactors": even_cofactors,
            "even_candidates": even_roots, "odd_candidates": odd_roots,
            "all_24_candidates": records, "maximum_candidate_v7": 1,
            "empty_child_multisets_excluded_by_v13": True,
            "exactly_verified": True,
            "claim": "For every k>2 whose actual denominator children are all<49, S(k)/S(148) is nonintegral, with no retention requirement and with both parities allowed.",
            "scope": "An unconditional replacement bridge fails; this is not a counterexample to a statement assuming S(148)=1, since that assumption is false."}


def audit_elementary_replacement(vectors):
    scalar3 = scalar_forward(9, 3)
    table = {d: scalar3[d] for d in range(2, 9)}
    assert table == {2: 0, 3: 1, 4: 0, 5: -1, 6: 1, 7: -1, 8: -1}
    assert children(28) == [3, 9]
    fraction = vector_fraction(product_vector(children(28), vectors))
    assert fraction == Fraction(81, 80)
    assert sum(scalar3[d] for d in children(28)) == 4
    assert is_prime(29) and factor(27) == {3: 3} and 3 ** 2 < 29
    return {"n": 28, "actual_children": [3, 9], "S28": str(fraction),
            "v3_S28": 4, "v3_c_below_9": table,
            "positive_indices": [3, 6], "maximum_replacement_v3": 2,
            "claim": "For every k>2 with all actual children<9, S(k)/S(28) is nonintegral:3 and6 each occur at most once, since gcd(k-1,k+1) divides2.",
            "exactly_verified": True,
            "scope": "Unconditional replacement bridge only; S28=81/80 is not1."}


def main():
    vectors = vector_forward(4891)
    result = {"squarefree_H2": audit_squarefree(vectors),
              "principal_replacement": audit_replacement(vectors),
              "unconditional_replacement": audit_unconditional_replacement(vectors),
              "elementary_replacement": audit_elementary_replacement(vectors),
              "original_conjecture_solved": False,
              "verification_method": "Independent forward canonical scalar/vector propagation and exhaustive trial primality checks."}
    (HERE / "principal_gap_audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
