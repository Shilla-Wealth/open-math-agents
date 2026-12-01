"""Exact audits of actual-ideal structural lemmas; no A277439 solution."""

from fractions import Fraction
from functools import cache
from math import isqrt
from pathlib import Path
import json


@cache
def proper_divisors(m):
    result = []
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            result.append(d)
            if d * d != m:
                result.append(m // d)
    return tuple(sorted(result))


def factor(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def is_prime(n):
    return n >= 2 and factor(n) == {n: 1}


def children(n):
    result = proper_divisors(n - 1) + proper_divisors(n + 1)
    if n % 2 == 0:
        assert len(result) == len(set(result))
    return tuple(sorted(result))


@cache
def c_fraction(n):
    result = Fraction(n)
    for d in children(n):
        result /= c_fraction(d)
    return result


def S_fraction(n):
    result = Fraction(1)
    for d in children(n):
        result *= c_fraction(d)
    return result


@cache
def c_vector(n):
    result = factor(n)
    for d in children(n):
        for p, e in c_vector(d).items():
            result[p] = result.get(p, 0) - e
    return {p: e for p, e in result.items() if e}


def S_vector(n):
    result = {}
    for d in children(n):
        for p, e in c_vector(d).items():
            result[p] = result.get(p, 0) + e
    return {p: e for p, e in result.items() if e}


def fraction_vector(x):
    result = factor(x.numerator)
    for p, e in factor(x.denominator).items():
        result[p] = result.get(p, 0) - e
    return {p: e for p, e in result.items() if e}


def frac_text(x):
    return f"{x.numerator}/{x.denominator}"


def main():
    # A bounded implementation audit, not a bound extension for A277439.
    gap_cases = half_prime_cases = prime_max_cases = 0
    negative_quarter_cases = positive_quarter_cases = small_quarter_cases = 0
    for n in range(4, 2002, 2):
        a = children(n)
        if not a:
            continue
        M = max(a)
        owning = [m for m in (n - 1, n + 1) if m % M == 0 and m > M]
        assert len(owning) == 1
        m = owning[0]
        q = m // M
        assert is_prime(q)
        assert q == min(factor(m))
        assert q <= min(factor(M))
        for d in a:
            if d != M:
                assert (q + 2) * d <= q * M + 2
        gap_cases += 1
        if is_prime(M):
            assert S_vector(n).get(M, 0) == 1
            prime_max_cases += 1
            continue
        assert q * q <= M
        for p in ((M - 1) // 2, (M + 1) // 2):
            if not is_prime(p):
                continue
            if M == 9:
                assert n in (26, 28)
                assert S_fraction(n) != 1
            else:
                assert p > q + 2
                assert p not in a
                assert S_vector(n).get(p, 0) == -1
            half_prime_cases += 1
        if M >= 49:
            assert 2 * (M - 1) > 4 * (q + 2)
            for t in (-3, -1, 1, 3):
                if (M - t) % 4:
                    continue
                p = (M - t) // 4
                if not is_prime(p):
                    continue
                vp = S_vector(n).get(p, 0)
                if abs(t) == 1:
                    assert p >= 13 and p > q + 2
                    assert p not in a and 3 * p not in a
                    assert vp <= -1
                    negative_quarter_cases += 1
                elif 2 * p - 1 > 5 * q + 2:
                    assert 2 * p - 1 not in a and 2 * p + 1 not in a
                    assert vp >= 1
                    positive_quarter_cases += 1
                else:
                    assert p < 29 and M in (49, 55)
                    assert S_vector(n)
                    small_quarter_cases += 1

    assert S_fraction(26) == Fraction(27, 32)
    assert S_fraction(28) == Fraction(81, 80)
    elementary_v3 = {2: 0, 3: 1, 4: 0, 5: -1, 6: 1, 7: -1, 8: -1}
    for d, expected_v3 in elementary_v3.items():
        assert c_vector(d).get(3, 0) == expected_v3
        assert fraction_vector(c_fraction(d)).get(3, 0) == expected_v3
    assert S_vector(28).get(3, 0) == 4
    assert is_prime(29)
    assert 3 * 3 < 29
    assert children(148) == (3, 7, 21, 49)
    assert factor(147) == {3: 1, 7: 2}
    assert is_prime(149)
    assert all(p * p < 149 for p in factor(147))
    assert c_fraction(49) == Fraction(91, 307200)
    original = S_fraction(148)
    assert original == Fraction(120393, 360448000)
    R = {3, 7, 21}

    # Exhaustive arithmetic consequence of 21|u, u>21 and u/3<49.
    owning_replacements = [u for u in range(22, 147) if u % 2 and u % 21 == 0]
    assert owning_replacements == [63, 105]
    roots = sorted({k for u in owning_replacements for k in (u - 1, u + 1)})
    assert roots == [62, 64, 104, 106]
    expected = {
        62: ((9,), Fraction(207360, 91), -1),
        64: ((5, 9, 13), Fraction(28800, 49), -2),
        104: ((5, 15, 35), Fraction(400000, 4641), -1),
        106: ((5, 15, 35), Fraction(400000, 4641), -1),
    }
    replacement_rows = []
    for k in roots:
        a = set(children(k))
        assert R <= a
        assert max(a) < 49
        added, ratio, v7 = expected[k]
        assert tuple(sorted(a - R)) == added
        actual_ratio = S_fraction(k) / original
        assert actual_ratio == ratio
        assert ratio.denominator > 1
        assert fraction_vector(ratio).get(7, 0) == v7
        assert fraction_vector(S_fraction(k)) == S_vector(k)
        replacement_rows.append({
            "root": k,
            "children": sorted(a),
            "added": list(added),
            "S": frac_text(S_fraction(k)),
            "ratio": frac_text(ratio),
            "ratio_v7": v7,
        })

    # Stronger classification: no retained terms or parity assumption.
    expected_13 = {13: 1, 26: 1, 39: 1, 25: -1, 27: -1, 38: -1, 40: -1}
    for d in range(2, 49):
        assert c_vector(d).get(13, 0) == expected_13.get(d, 0)
        assert fraction_vector(c_fraction(d)).get(13, 0) == expected_13.get(d, 0)
    cofactors = sorted([2, 4, 6, 9] + [p for p in range(3, 49, 2) if is_prime(p)])
    assert cofactors == [2, 3, 4, 5, 6, 7, 9, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    # The inequalities in the proof independently produce this cofactor list.
    allowed_cofactors = [t for t in range(2, 49) if max(proper_divisors(13 * t)) < 49]
    assert allowed_cofactors == cofactors
    candidate_roots = sorted({k for t in cofactors for k in (13 * t - 1, 13 * t + 1)})
    admissible = [k for k in candidate_roots if max(children(k)) < 49]
    expected_groups = {
        1: [27, 64, 77, 92, 118],
        0: [51, 79, 90, 116, 402],
        -1: [25, 38, 40, 66, 142, 168, 222, 480, 612],
        -2: [53, 144, 300, 378],
        -3: [558],
    }
    assert admissible == sorted(k for group in expected_groups.values() for k in group)
    stronger_rows = []
    for e7, group in expected_groups.items():
        for k in group:
            assert 13 in children(k)
            v = S_vector(k)
            assert fraction_vector(S_fraction(k)) == v
            assert v.get(7, 0) == e7 < 3
            assert v.get(13, 0) >= 1
            assert (S_fraction(k) / original).denominator > 1
            stronger_rows.append({
                "root": k,
                "children_with_multiplicity": list(children(k)),
                "S_v13": v.get(13, 0),
                "S_v7": e7,
                "ratio": frac_text(S_fraction(k) / original),
            })
    assert (1 / original).denominator > 1

    small_quarter_classifications = {}
    expected_small_quarter = {
        49: {146: (13, 1), 148: (13, 1), 246: (13, 2), 342: (13, 1)},
        55: {164: (13, 1), 166: (13, 1), 276: (11, 2)},
    }
    for M, expected_roots in expected_small_quarter.items():
        qs = [q for q in range(3, min(factor(M)) + 1, 2) if is_prime(q)]
        candidates = sorted({k for q in qs for k in (q * M - 1, q * M + 1)})
        retained = [k for k in candidates if max(children(k)) == M]
        assert retained == sorted(expected_roots)
        rows = []
        for k in retained:
            p, e = expected_roots[k]
            assert S_vector(k).get(p, 0) == e
            assert fraction_vector(S_fraction(k)).get(p, 0) == e
            rows.append({"root": k, "prime": p, "valuation": e, "S": frac_text(S_fraction(k))})
        small_quarter_classifications[str(M)] = {
            "owning_primes": qs,
            "all_candidate_roots": candidates,
            "rejected_larger_child_roots": {str(k): max(children(k)) for k in candidates if k not in retained},
            "retained_coordinate_certificates": rows,
        }
    forms = [(2, -1), (2, 1), (4, -3), (4, -1), (4, 1), (4, 3)]
    admissible_small_maxima = [
        M for M in range(3, 100, 2)
        if not is_prime(M) and not any(
            (M - t) % a == 0 and is_prime((M - t) // a) for a, t in forms
        )
    ]
    assert admissible_small_maxima == [99]

    assert children(276) == (5, 11, 25, 55)
    assert factor(275) == {5: 2, 11: 1}
    assert is_prime(277)
    assert all(p * p < 277 for p in factor(275))
    assert c_vector(55).get(13, 0) == 1
    assert c_vector(25).get(13, 0) == -1
    assert c_vector(5).get(13, 0) == c_vector(11).get(13, 0) == 0
    assert S_vector(276).get(13, 0) == 0
    assert S_vector(276).get(11, 0) == 2
    for n in (5, 11, 25, 49, 55):
        assert fraction_vector(c_fraction(n)) == c_vector(n)
    for n in (26, 28, 148, 276):
        assert fraction_vector(S_fraction(n)) == S_vector(n)

    result = {
        "status": "Exact auxiliary theorems and bridge counterexamples; A277439 unsolved",
        "finite_implementation_audit": {
            "even_root_ceiling": 2000,
            "gap_cases": gap_cases,
            "prime_max_cases": prime_max_cases,
            "half_prime_cases": half_prime_cases,
            "negative_quarter_cases": negative_quarter_cases,
            "positive_quarter_cases": positive_quarter_cases,
            "small_quarter_cases": small_quarter_cases,
            "original_verification_bound_extended": False,
        },
        "small_half_prime_exceptions": {str(n): frac_text(S_fraction(n)) for n in (26, 28)},
        "quarter_band_small_exceptions": small_quarter_classifications,
        "first_structurally_admissible_composite_maximum": admissible_small_maxima[0],
        "elementary_replacement_counterexample": {
            "root": 28,
            "children": list(children(28)),
            "H2": True,
            "S": frac_text(S_fraction(28)),
            "S_v3": 4,
            "smaller_term_v3": elementary_v3,
            "smaller_actual_product_v3_upper_bound": 2,
            "reason_for_unit_capacities": "Neither 3 nor 6 can divide both neighbors because their gcd divides 2",
        },
        "replacement_counterexample": {
            "root": 148,
            "children": list(children(148)),
            "retained": sorted(R),
            "H2": True,
            "maximum_term": frac_text(c_fraction(49)),
            "S": frac_text(original),
            "S_valuations": S_vector(148),
            "exhaustive_replacements": replacement_rows,
            "stronger_scope": "All roots k>2 whose actual denominator children are below 49, with either parity and no retention requirement",
            "cofactor_classification": cofactors,
            "complete_positive_v13_candidates": sorted(stronger_rows, key=lambda row: row["root"]),
        },
        "next_band_cancellation": {
            "root": 276,
            "children": list(children(276)),
            "H2": True,
            "prime": 13,
            "term_valuations": {str(d): c_vector(d).get(13, 0) for d in children(276)},
            "S": frac_text(S_fraction(276)),
            "S_valuations": S_vector(276),
            "c25": frac_text(c_fraction(25)),
            "c55": frac_text(c_fraction(55)),
        },
        "failures": [],
    }
    destination = Path(__file__).with_name("neighbor_descent_checks.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
