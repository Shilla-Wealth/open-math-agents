"""Literal rational audit of fixed primitive-divisor failures and lemmas.

No research evaluator is imported. Saved probe rows provide only declared
parameters and expected values; every c-value is reconstructed from the
literal quotient-indexed canonical Lean definition.
Only the declared examples and 148 small coordinates in four fixed prime
bands are checked; there is no conjecture-prefix or parameter scan.
"""

from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


@cache
def children(n):
    out = []
    for m in (n - 1, n + 1):
        for q in range(2, n + 1):
            d, remainder = divmod(m, q)
            if remainder == 0 and d < n:
                assert d >= 1
                out.append(d)
    return tuple(out)


@cache
def c(n):
    if n == 1:
        return Fraction(1)
    assert n >= 2
    return Fraction(n) / prod((c(d) for d in children(n)), start=Fraction(1))


def D(m):
    return prod((c(d) for d in range(2, m) if m % d == 0), start=Fraction(1))


def vp_integer(m, ell):
    assert m > 0
    answer = 0
    while m % ell == 0:
        answer += 1
        m //= ell
    return answer


def vp(x, ell):
    return vp_integer(x.numerator, ell) - vp_integer(x.denominator, ell)


def prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


def fraction_data(x):
    return {"numerator": str(x.numerator), "denominator": str(x.denominator),
            "numerator_bits": x.numerator.bit_length(),
            "denominator_bits": x.denominator.bit_length()}


def order_residues(p, ell, j):
    values = [pow(p, i, ell) for i in range(1, j + 1)]
    assert all(v not in (1, ell - 1) for v in values[:-1])
    assert values[-1] in (1, ell - 1)
    return values


def band_formula(n, ell):
    result = vp_integer(n, ell)
    for sign in (-1, 1):
        result -= int(n == 2 * ell + sign)
        result -= int(n == 4 * ell + sign)
        result += int(n == 4 * ell + 3 * sign)
        result -= 2 * int(n == 6 * ell + sign)
        result += int(n == 6 * ell + 3 * sign)
    return result


def dependency_closure(seeds):
    seen = set()
    pending = list(seeds)
    while pending:
        n = pending.pop()
        if n in seen or n < 2:
            continue
        seen.add(n)
        pending.extend(children(n))
    return sorted(seen)


def main():
    # Validate every row from the already declared scalar probe, using
    # fresh rational values rather than its scalar recurrence.
    probe = json.loads(Path(__file__).with_name('primitive_probe_results.json').read_text())
    declared_coordinate_rows = 0
    for case in probe['cases']:
        p, j = case['base_prime'], case['top_power_exponent']
        for row in case['candidate_checks']:
            ell = row['ell']
            assert prime(p) and prime(ell)
            order_residues(p, ell, j)
            observed = [vp(c(p ** i), ell) for i in range(1, j + 1)]
            assert observed == row['term_valuations']
            assert sum(observed) == row['D_valuation']
            declared_coordinate_rows += 1
    # These are fixed failures, not an enumeration of parameter pairs.
    failures = []
    cases = ((3, 5, 11, [0, 0, 0, -1, -2]),
             (5, 3, 7, [0, 1, -3]),
             (11, 3, 7, [0, 0, 2]),
             (17, 3, 7, [0, 0, 0]),
             (19, 3, 7, [0, 1, 4]))
    for p, j, ell, expected in cases:
        assert prime(p) and prime(ell)
        terms = [c(p ** i) for i in range(1, j + 1)]
        observed = [vp(x, ell) for x in terms]
        assert observed == expected
        value = prod(terms, start=Fraction(1))
        assert value == D(p ** (j + 1))
        failures.append({"p": p, "j": j, "ell": ell,
                         "residues_through_first_signed_order": order_residues(p, ell, j),
                         "term_valuations": observed, "D_valuation": sum(observed),
                         "exact_D": fraction_data(value)})

    lower, upper = D(4912), D(4914)
    assert vp(lower, 7) == 7 and vp(upper, 7) == -7
    assert c(4913) == Fraction(4913) / (lower * upper)
    assert 17 ** 2 - 17 + 1 == 3 * 7 * 13
    assert 19 ** 2 - 19 + 1 == 7 ** 3

    # A deterministic limitation of the inheritance criterion, not a new
    # canonical c-value computation: both neighbors of 47^3 are smooth.
    uncovered_M = 47 ** 3
    uncovered_minus = {2: 1, 23: 1, 37: 1, 61: 1}
    uncovered_plus = {2: 4, 3: 2, 7: 1, 103: 1}
    for sign, factors in ((-1, uncovered_minus), (1, uncovered_plus)):
        assert all(prime(ell) for ell in factors)
        assert prod(ell ** exponent for ell, exponent in factors.items()) == uncovered_M + sign
        assert all(ell ** 2 < uncovered_M + 1 for ell in factors)

    bands = []
    for ell in (5, 7, 11, 19):
        count = 0
        for n in range(3, 8 * ell - 7, 2):
            assert vp(c(n), ell) == band_formula(n, ell)
            if n < 4 * ell - 3:
                short = vp_integer(n, ell) - int(n == 2 * ell - 1) - int(n == 2 * ell + 1)
                assert vp(c(n), ell) == short
            count += 1
        bands.append({"ell": ell, "strict_upper_index": 8 * ell - 7,
                      "odd_coordinate_checks": count})
    assert sum(row["odd_coordinate_checks"] for row in bands) == 148
    assert 25 == 4 * 7 - 3 and vp(c(25), 7) == 1
    assert 81 == 8 * 11 - 7 and vp(c(81), 11) == -1

    isolated = []
    for p, j, ell, expected, other in ((7, 3, 19, -3, 2399),
                                      (3, 8, 193, -2, 19681)):
        M = p ** j
        assert prime(p) and prime(ell) and prime(other)
        assert ell * ell >= M + 1
        assert (M - 1) % ell == 0 or (M + 1) % ell == 0
        seeds = [p ** i for i in range(1, j)]
        closure = dependency_closure(seeds)
        assert not any(d % ell == 0 for d in closure)
        assert vp(D(M), ell) == 0
        assert vp(c(M), ell) == expected
        value = D(p ** (j + 1))
        assert vp(value, ell) == expected
        assert other == p ** (j + 1) - 2
        original_root = p ** (j + 1) - 1
        assert p ** 2 < original_root + 1
        assert vp_integer(original_root, ell) == 0
        root_value = c(original_root)
        assert root_value * value == original_root
        assert vp(root_value, ell) == -expected
        isolated.append({"p": p, "j": j, "M": M, "ell": ell,
                         "proper_divisor_source_closure": closure,
                         "D_M_valuation": 0, "c_M_valuation": expected,
                         "D_next_power_valuation": expected,
                         "prime_other_neighbor": other,
                         "original_root": original_root,
                         "H2": True,
                         "only_composite_neighbor_prime_square": p ** 2,
                         "original_root_prime_valuation": -expected,
                         "original_index_prime_valuation": 0,
                         "exact_c_original_root": fraction_data(root_value),
                         "exact_D_next_power": fraction_data(value)})

    result = {
        "method": "literal quotient-indexed canonical Fraction recurrence, independently implemented",
        "all_declared_scalar_coordinate_rows_checked": declared_coordinate_rows,
        "fixed_primitive_failures": failures,
        "primitive_zero_branch_cancellation": {
            "M": 4913, "ell": 7, "D_M_minus_one": fraction_data(lower),
            "D_M_plus_one": fraction_data(upper),
            "branch_valuations": [7, -7]},
        "fixed_band_checks": bands,
        "sharp_boundary_fractions": {"c25": fraction_data(c(25)),
                                     "c81": fraction_data(c(81))},
        "support_exclusion_examples": isolated,
        "inheritance_criterion_uncovered_example": {
            "base_prime": 47, "j": 3, "M": uncovered_M,
            "M_minus_one_factorization": uncovered_minus,
            "M_plus_one_factorization": uncovered_plus,
            "largest_neighbor_prime_square": 103 ** 2,
            "threshold": uncovered_M + 1,
            "canonical_c_value_not_evaluated": True},
        "scope": "Exact checks of declared examples and finite band boundaries. The general theorems are proved in README.md; A277439 remains open.",
    }
    Path(__file__).with_name("primitive_independent_audit.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print(json.dumps({"fixed_failures_checked": len(failures),
                      "band_coordinates_checked": 148,
                      "support_exclusion_examples": [
                          {k: row[k] for k in ("p", "j", "ell", "original_root", "D_next_power_valuation")}
                          for row in isolated],
                      "c4913_7_valuation": vp(c(4913), 7),
                      "branch_valuations": [vp(lower, 7), vp(upper, 7)]}, indent=2))


if __name__ == "__main__":
    main()
