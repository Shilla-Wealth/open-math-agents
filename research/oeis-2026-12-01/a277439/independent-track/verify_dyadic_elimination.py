"""Exact checks of the quotient-2 elimination; no conjecture is assumed."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json


def edges(n, modulus, offset=1):
    result = Counter()
    for epsilon in (-1, 1):
        numerator = n - epsilon * offset
        if numerator >= 2 * modulus and numerator % modulus == 0:
            result[numerator // modulus] += 1
    return result


def vp(n, p):
    assert n >= 1
    value = 0
    while n % p == 0:
        value += 1
        n //= p
    return value


def canonical(p, limit):
    e = [0] * (limit + 1)
    d = [0] * (limit + 2)
    for n in range(2, limit + 1):
        e[n] = vp(n, p) - d[n - 1] - d[n + 1]
        if e[n]:
            for m in range(2 * n, limit + 2, n):
                d[m] += e[n]
    return e


def terms(n, p, e):
    source = vp(n, p)
    b2_source = sum(mult * vp(d, p) for d, mult in edges(n, 2).items())
    odd_children = Counter()
    offset3_children = Counter()
    for q in range(3, (n + 1) // 2 + 1, 2):
        odd_children.update(edges(n, q))
    for q in range(2, (n + 3) // 4 + 1):
        offset3_children.update(edges(n, 2 * q, 3))
    odd = sum(mult * e[d] for d, mult in odd_children.items())
    offset3 = sum(mult * e[d] for d, mult in offset3_children.items())
    return {
        "n": n, "p": p, "original_source": source,
        "B2_source": b2_source, "new_source": source - b2_source,
        "odd_quotient_sum": odd, "offset3_sum": offset3,
        "reconstructed_e": source - b2_source - odd + offset3,
        "canonical_e": e[n],
        "offset3_children": [
            {"d": d, "multiplicity": mult, "valuation": e[d]}
            for d, mult in sorted(offset3_children.items())
        ],
    }


def main():
    operator_checks = 0
    for n in range(1, 201):
        for q in range(2, 101):
            left = Counter()
            for intermediate, mult in edges(n, 2).items():
                for terminal, mult2 in edges(intermediate, q).items():
                    left[terminal] += mult * mult2
            right = edges(n, 2 * q) + edges(n, 2 * q, 3)
            assert left == right, (n, q, left, right)
            operator_checks += 1

    limit = 500
    primes = [2, 3, 5, 7, 11]
    values = {p: canonical(p, limit) for p in primes}
    recurrence_checks = 0
    for p, e in values.items():
        for n in range(1, limit + 1):
            row = terms(n, p, e)
            assert row["reconstructed_e"] == row["canonical_e"], row
            if n >= 3 and n % 2:
                if p == 2:
                    assert row["new_source"] == 2 - vp(n * n - 1, 2) < 0
                if p == 3:
                    assert row["new_source"] == vp(n, 3) - vp(n * n - 1, 3)
            recurrence_checks += 1

    examples = [terms(n, p, values[p]) for n, p in [(17, 3), (35, 2), (99, 2), (99, 3)]]
    shared_child_checks = 0
    shared_child_boundary = None
    for n in range(3, limit + 1, 2):
        odd = Counter()
        auxiliary = Counter()
        for q in range(3, (n + 1) // 2 + 1, 2):
            odd.update(edges(n, q))
        for q in range(2, (n + 3) // 4 + 1):
            auxiliary.update(edges(n, 2 * q, 3))
        assert set(odd) & set(auxiliary) <= {2, 4}
        if n >= 13:
            assert odd[2] == auxiliary[2] == 1
            assert odd[4] == auxiliary[4] == int(n % 8 in (3, 5))
            shared_child_checks += 1
        if n == 11:
            assert odd[4] == 1 and auxiliary[4] == 0
            shared_child_boundary = {"n": n, "odd_child4_multiplicity": odd[4], "auxiliary_child4_multiplicity": auxiliary[4]}
    # The auxiliary offset-3 product at the H2 index 17 is c(2)c(5)=5/3.
    assert Fraction(2) * Fraction(5, 6) == Fraction(5, 3)
    assert Fraction(17, 8 * 9) * Fraction(5, 3) / (Fraction(6) * Fraction(2)) == Fraction(85, 2592)
    result = {
        "status": "An exact transformed recurrence and finite boundary checks, not a nonvanishing theorem",
        "operator_identity": "B2 Bq = B(2q,offset1) + B(2q,offset3)",
        "operator_checks": operator_checks,
        "operator_n_range": [1, 200], "operator_q_range": [2, 100],
        "recurrence_checks": recurrence_checks,
        "recurrence_n_range": [1, limit], "primes": primes,
        "shared_child_matching_checks_odd_n_ge_13": shared_child_checks,
        "shared_child_small_boundary": shared_child_boundary,
        "all_checks_passed": True,
        "examples": examples,
    }
    Path(__file__).with_name("dyadic_elimination_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
