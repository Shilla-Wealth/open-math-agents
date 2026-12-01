"""Exact fixed-case certificates and all-band reindexing audits.

The canonical A277439 conjecture remains open. No prefix scan is made.
"""

from fractions import Fraction
from functools import cache
from math import gcd, isqrt
from pathlib import Path
import json


@cache
def divisors(n):
    result = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            result.append(d)
            if d * d != n:
                result.append(n // d)
    return tuple(sorted(result))


def proper(n):
    return tuple(d for d in divisors(n) if 1 < d < n)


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


def prime(n):
    return n >= 2 and factor(n) == {n: 1}


def vp_integer(n, p):
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def vp_fraction(value, p):
    return vp_integer(value.numerator, p) - vp_integer(value.denominator, p)


@cache
def c(n):
    if n == 1:
        return Fraction(1)
    result = Fraction(n)
    for d in proper(n - 1) + proper(n + 1):
        result /= c(d)
    return result


@cache
def scalar(n, p):
    if n == 1:
        return 0
    return vp_integer(n, p) - sum(
        scalar(d, p) for d in proper(n - 1) + proper(n + 1)
    )


@cache
def C(a, b):
    if abs(b) >= a:
        return 0
    result = int(b == 0)
    for t in (b - 1, b + 1):
        for k in divisors(gcd(a, t)):
            if k > 1:
                result -= C(a // k, t // k)
    return result


def components(a, b, p):
    result = []
    j = 0
    while True:
        result.append({"source_exponent": j + 1, "coefficient": a, "offset": b, "value": C(a, b)})
        if a % p:
            break
        a //= p
        j += 1
    return result


def K(a, b, p):
    return sum(row["value"] for row in components(a, b, p))


def source_interval(n, p):
    return range(n // (p + 1) + 1, (n - 1) // (p - 1) + 1)


def closed_offset(a, p):
    f = factor(a)
    v = f.pop(2)
    e = f.pop(p, 0)
    tau_w = 1
    for exponent in f.values():
        tau_w *= exponent + 1
    return (e + 1) * int(v % 2 == 0) - (v // 2 + 1) * tau_w * (e + 1) * (e + 2) // 2


def global_aliases(n, p):
    result = []
    power = p
    exponent = 1
    while power <= n + 1:
        rows = [
            {"coefficient": a, "offset": n - a * power, "value": C(a, n - a * power)}
            for a in source_interval(n, power)
        ]
        result.append({"source_exponent": exponent, "source": power, "eligible": rows})
        power *= p
        exponent += 1
    return result


def check_case(n, p):
    assert n % 2 == 0 and prime(p)
    children = sorted(proper(n - 1) + proper(n + 1))
    assert len(children) == len(set(children))
    M = max(children)
    owning = [m for m in (n - 1, n + 1) if m % M == 0 and m > M]
    assert len(owning) == 1
    m = owning[0]
    q = m // M
    epsilon = n - m
    assert prime(q) and q == min(factor(m))
    assert epsilon in (-1, 1) and p > q + 2
    s = 1 if M % p == 1 else -1
    assert M % p == s % p
    a = (M - s) // p
    assert a >= 2 and a % 2 == 0
    A0 = q * a
    product = Fraction(1)
    child_rows = []
    for d in children:
        value = c(d)
        coordinate = vp_fraction(value, p)
        assert coordinate == scalar(d, p)
        collapsed = sum(K(A, d - A * p, p) for A in source_interval(d, p))
        assert collapsed == coordinate
        child_rows.append({"d": d, "valuation": coordinate, "fraction": f"{value.numerator}/{value.denominator}"})
        product *= value
    assert Fraction(n) / product == c(n)
    assert vp_fraction(product, p) == sum(row["valuation"] for row in child_rows)

    grouped = []
    wrap_sums = {}
    for R in (m, m + 2 * epsilon):
        residue = R - A0 * p
        for L in source_interval(R, p):
            t = A0 - L
            for k in divisors(gcd(R, L)):
                if k <= 1:
                    continue
                assert k < R
                if R != m:
                    assert k >= q + 2
                aa = L // k
                bb = (residue + t * p) // k
                assert k * bb == residue + t * p
                value = K(aa, bb, p)
                if value:
                    grouped.append({
                        "branch": R, "wrap": t, "cofactor": k,
                        "child": R // k, "coefficient": aa, "offset": bb,
                        "value": value, "prime_power_components": components(aa, bb, p),
                    })
                wrap_sums[t] = wrap_sums.get(t, 0) + value
    wrap_sums = {t: value for t, value in sorted(wrap_sums.items()) if value}
    total = sum(wrap_sums.values())
    assert total == vp_fraction(product, p)

    zero_expected = K(a, s, p)
    assert zero_expected == closed_offset(a, p) < 0
    opposite_boundary = epsilon == s and a % (q + 2) == 0
    if opposite_boundary:
        aa = q * a // (q + 2)
        assert K(aa, s, p) == closed_offset(aa, p) < 0
        zero_expected += K(aa, s, p)
    assert wrap_sums.get(0, 0) == zero_expected

    aliases = global_aliases(n, p)
    root_coordinate = sum(row["value"] for band in aliases for row in band["eligible"])
    assert root_coordinate == scalar(n, p) == vp_fraction(c(n), p)
    assert vp_integer(n, p) == 0
    assert root_coordinate == -total

    h2 = all(r * r < n + 1 for R in (n - 1, n + 1) if proper(R) for r in factor(R))
    return {
        "n": n, "p": p, "M": M, "q": q, "a": a, "s": s, "epsilon": epsilon,
        "neighbors": {str(R): factor(R) for R in (n - 1, n + 1)},
        "H2": h2, "prime_opposite": prime(m + 2 * epsilon),
        "children": child_rows,
        "S": f"{product.numerator}/{product.denominator}",
        "S_numerator_bits": product.numerator.bit_length(),
        "S_denominator_bits": product.denominator.bit_length(),
        "S_vp": total, "S_v2": vp_fraction(product, 2), "S_v3": vp_fraction(product, 3),
        "zero_wrap": zero_expected, "baseline_B": -zero_expected,
        "wrapped_correction_W": total - zero_expected,
        "opposite_zero_wrap_present": opposite_boundary,
        "wrap_sums": wrap_sums,
        "nonzero_grouped_terms": grouped,
        "all_global_bands": aliases,
    }


def main():
    declared = [(18258, 37), (25440, 89), (934, 31), (728, 11), (1466, 7), (590, 7)]
    rows = [check_case(n, p) for n, p in declared]
    by_n = {row["n"]: row for row in rows}
    assert by_n[18258]["S_vp"] == 1
    assert by_n[18258]["H2"] and by_n[18258]["prime_opposite"]
    assert by_n[18258]["baseline_B"] == 2 and by_n[18258]["wrapped_correction_W"] == 3
    assert by_n[25440]["S_vp"] == 0
    assert by_n[25440]["H2"] and by_n[25440]["prime_opposite"]
    assert by_n[25440]["baseline_B"] == 2 and by_n[25440]["wrapped_correction_W"] == 2
    assert by_n[25440]["S_v2"] == -116
    assert by_n[18258]["S_v2"] == -166
    for n in (18258, 25440):
        row = by_n[n]
        assert row["M"] + 1 < row["p"] ** 2 < n + 1
        assert all(not band["eligible"] for band in row["all_global_bands"] if band["source_exponent"] > 1)
    assert 1339 == 3 * 446 + 1 and 446 == 5 * 89 + 1
    assert 1339 == 5 * 268 - 1 and 268 == 3 * 89 + 1
    assert 25441 == 285 * 89 + 76 and 76 == -13 + 89
    assert 18259 == 496 * 37 - 93 and -93 == -19 - 2 * 37
    for a, b, expected in [(15, 4, 2), (22, -1, -2), (26, -1, -2), (16, -3, 3)]:
        assert C(a, b) == expected
    result = {
        "status": "Exact all-band identity audits and auxiliary bridge counterexamples; A277439 remains unsolved",
        "original_conjecture_interval_extended": False,
        "declared_cases": rows,
        "failures": [],
    }
    destination = Path(__file__).with_name("all_band_checks.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "status": result["status"],
        "cases": [{k: row[k] for k in ("n", "p", "M", "baseline_B", "wrapped_correction_W", "S_vp", "H2")} for row in rows],
        "failures": [],
    }, indent=2))


if __name__ == "__main__":
    main()
