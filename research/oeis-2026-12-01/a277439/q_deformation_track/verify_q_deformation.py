"""Exact audits of the q-integer source deformation; no interval extension.

The saved examples test two proposed parameter-sign arguments.  Original
and deformed values are evaluated independently by the divisor recurrence.
Only n<=26 is needed, and all arithmetic is rational.
"""

from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
import json


def proper_divisors(n):
    out = set()
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.update((d, n // d))
    return sorted(d for d in out if 1 < d < n)


def q_integer(n, x):
    return sum((x**j for j in range(n)), Fraction(0))


def evaluate(limit, parameter, symmetric=False):
    c = [Fraction(1)] * (limit + 1)
    s = [Fraction(1)] * (limit + 1)
    for n in range(2, limit + 1):
        source = (q_integer(n, parameter**2) / parameter**(n - 1)
                  if symmetric else q_integer(n, parameter))
        s[n] = prod((c[d] for m in (n-1, n+1)
                     for d in proper_divisors(m)), start=Fraction(1))
        c[n] = source / s[n]
    return c, s


def encode(x):
    return {"numerator": x.numerator, "denominator": x.denominator}


def main():
    plain_records = []
    for x in (Fraction(1, 2), Fraction(1), Fraction(2)):
        _, s = evaluate(14, x)
        formula = q_integer(5, x) / q_integer(2, x)**2
        assert s[14] == formula
        plain_records.append({"x": str(x), "S_14": encode(s[14])})
    assert [r["S_14"] for r in plain_records] == [
        encode(Fraction(31, 36)), encode(Fraction(5, 4)),
        encode(Fraction(31, 9))]

    symmetric_records = []
    for t in (Fraction(1), Fraction(2)):
        _, s = evaluate(26, t, symmetric=True)
        x = t*t
        formula = q_integer(9, x)*q_integer(3, x) / (
            q_integer(2, x)**3 * q_integer(4, x) * t**4)
        assert s[26] == formula
        symmetric_records.append({"t": str(t), "S_26": encode(s[26])})
    assert symmetric_records[0]["S_26"] == encode(Fraction(27, 32))
    assert symmetric_records[1]["S_26"] == encode(Fraction(1835001, 170000))
    assert 5**2 == 25 < 27 and 3**2 < 27 and 3**3 == 27

    # A separate integer degree recurrence gives the exact normalization.
    degrees = [0]*27
    S_degrees = [0]*27
    for n in range(2, 27):
        S_degrees[n] = sum(degrees[d] for m in (n-1, n+1)
                           for d in proper_divisors(m))
        degrees[n] = n-1-S_degrees[n]
    assert S_degrees[14] == 2 and S_degrees[26] == 4

    result = {
        "status": "Two parameter-sign shortcuts refuted exactly; A277439 remains open.",
        "scope": "Only the recurrence values needed through26; no new original-conjecture scan.",
        "ordinary_q_source": plain_records,
        "symmetric_q_source_H2": symmetric_records,
        "S_degrees": {"14": 2, "26": 4},
        "n26_neighbors": {"25": {"5": 2}, "27": {"3": 3}},
        "n26_is_H2": True,
        "original_S26": encode(Fraction(27, 32)),
        "limitations": [
            "The symmetric deformation crosses1 between t=1 and t=2.",
            "The original value at t=1 is not1.",
            "No counterexample to A277439 or complete proof is claimed.",
        ],
        "failures": [],
    }
    Path(__file__).with_name("q_deformation_checks.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
