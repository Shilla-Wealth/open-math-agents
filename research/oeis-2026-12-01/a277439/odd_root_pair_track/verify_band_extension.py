"""Independent exact audit of the seven-band neutral-pair classification.

This checks three declared original roots, two specified divisor products,
all kernel polynomials with first argument at most seven, and the strict
coexistence inequalities at the limiting prime11. It performs no search.
"""

from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


@cache
def proper(n):
    ds = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            ds.update((d, n // d))
    return tuple(sorted(ds))


@cache
def c(n):
    out = Fraction(n)
    for neighbor in (n - 1, n + 1):
        for d in proper(neighbor):
            out /= c(d)
    return out


def D(n):
    return prod((c(d) for d in proper(n)), start=Fraction(1))


def vp(value, p):
    numerator, denominator = value.numerator, value.denominator
    result = 0
    while numerator % p == 0:
        numerator //= p
        result += 1
    while denominator % p == 0:
        denominator //= p
        result -= 1
    return result


def factor(n):
    out = []
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent:
            out.append((p, exponent))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def seven_positions(p):
    out = {p: 1, 3 * p: 1, 5 * p: 1}
    for sign in (-1, 1):
        out[2 * p + sign] = -1
        out[4 * p + sign] = -1
        out[4 * p + 3 * sign] = 1
        out[6 * p + sign] = -2
        out[6 * p + 3 * sign] = 1
    return out


def root_record(n, p):
    assert n > 2 and n % 2 == 0 and p >= 11
    support = sorted(set(proper(n - 1)) | set(proper(n + 1)))
    assert set(proper(n - 1)).isdisjoint(proper(n + 1))
    assert max(support) < 7 * p and n + 1 < p * p
    expected = seven_positions(p)
    coordinates = {d: vp(c(d), p) for d in support}
    assert all(value == expected.get(d, 0) for d, value in coordinates.items())
    product = D(n - 1) * D(n + 1)
    assert vp(product, p) == sum(coordinates.values())
    nonzero = {d: value for d, value in coordinates.items() if value}
    neutral_pair = any(nonzero == {2 * p + sign: -1, 6 * p + 3 * sign: 1}
                       for sign in (-1, 1))
    assert (vp(product, p) == 0) == (not nonzero or neutral_pair)
    h2 = all(len(factor(m)) == 1 and factor(m)[0] == (m, 1)
             or all(q * q < n + 1 for q, _ in factor(m))
             for m in (n - 1, n + 1))
    return {"n": n, "p": p, "H2": h2,
            "neighbor_factorizations": {str(m): factor(m) for m in (n - 1, n + 1)},
            "complete_support": support, "prime_coordinates": coordinates,
            "nonzero_support": nonzero, "S_prime_valuation": vp(product, p),
            "S_fraction": [str(product.numerator), str(product.denominator)]}


def main():
    # Polynomial construction, independent of a recursive coefficient oracle.
    polynomials = [{} for _ in range(8)]
    for a in range(1, 8):
        out = {0: 1}
        for q in range(2, a + 1):
            if a % q:
                continue
            for b, value in polynomials[a // q].items():
                for sign in (-1, 1):
                    target = q * b + sign
                    out[target] = out.get(target, 0) - value
        polynomials[a] = {b: v for b, v in out.items() if v}
    assert polynomials[6] == {0: 1, -1: -2, 1: -2,
                             -2: 1, 2: 1, -3: 1, 3: 1, -4: 1, 4: 1}
    assert polynomials[2] == {0: 1, -1: -1, 1: -1}
    assert polynomials[4] == {0: 1, -1: -1, 1: -1, -3: 1, 3: 1}
    for a in (3, 5, 7):
        assert polynomials[a] == {0: 1, -1: -1, 1: -1}

    p = 11
    bounds = [
        ("source_abs_offset1", Fraction(p * p, 2 * p - 1) + 2, p),
        ("source_abs_offset3", Fraction(3 * p * p, 4 * p - 3) + 2, p),
        ("coefficient2_vs4", Fraction(5 * p * p, 4 * p - 3) + 2, 2 * p - 1),
        ("coefficient4_vs6", Fraction(15 * p * p, 6 * p - 3) + 4, 4 * p - 3),
        ("coefficient2_vs6_nonresonant", Fraction(6 * p * p, 6 * p - 3) + 2, 4 * p - 2),
        ("within_one_coefficient_block", Fraction(6 * p * p, 2 * p - 1) + 2, 4 * p - 2),
    ]
    assert all(left < right for _, left, right in bounds)

    roots = [root_record(n, p) for n, p in ((64, 11), (350, 19), (568, 31))]
    last = roots[-1]
    assert last["H2"]
    assert last["complete_support"] == [3, 7, 9, 21, 27, 63, 81, 189]
    assert last["nonzero_support"] == {63: -1, 189: 1}
    assert last["S_fraction"] == ["223090659596439693513", "11032761073664000000"]
    family = []
    for sign in (-1, 1):
        p = 29
        m = 9 * (2 * p + sign)
        coordinates = {d: vp(c(d), p) for d in proper(m)}
        nonzero = {d: v for d, v in coordinates.items() if v}
        assert nonzero == {2 * p + sign: -1, 6 * p + 3 * sign: 1}
        assert vp(D(m), p) == 0
        family.append({"p": p, "sign": sign, "m": m,
                       "complete_support": proper(m), "nonzero_support": nonzero,
                       "D_prime_valuation": 0})

    result = {
        "status": "Exact audit of a written seven-band classification; original theorem remains open.",
        "declared_roots": [[64, 11], [350, 19], [568, 31]],
        "root_records": roots, "declared_divisor_family_checks": family,
        "kernel_polynomials_through_coefficient7": polynomials[1:],
        "strict_bounds_at_p11": [{"name": name, "left": str(left), "right": right}
                                 for name, left, right in bounds],
        "literal_c_states": c.cache_info().currsize,
        "scope": "No prefix or parameter search; no original counterexample; n568 independently refutes only the empty-support extension from five bands to seven.",
    }
    Path(__file__).with_name("band_extension_audit.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print(json.dumps({"root_supports": [{k: row[k] for k in
                       ("n", "p", "H2", "nonzero_support", "S_prime_valuation")}
                       for row in roots], "family": family,
                     "literal_c_states": result["literal_c_states"]}, indent=2))


if __name__ == "__main__":
    main()
