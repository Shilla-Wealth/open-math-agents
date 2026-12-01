#!/usr/bin/env python3
"""Independent literal-rational audit of the six/eleven declared cases.

No imports from the implementation under review; no contracted-coordinate
recurrence is used. Prime coordinates are obtained by triangular rational
elimination against literal canonical c(q).
"""

from fractions import Fraction
from functools import cache
from math import isqrt
from pathlib import Path
import json


BOUND = 127 ** 2
SQUARE_PRIMES = (3, 5, 7, 11, 31, 127)
ROOTS = ((26, 3), (124, 5), (342, 7), (1330, 11), (1332, 11),
         (74, 5), (76, 5), (146, 7), (246, 7), (362, 11), (364, 11))


def primes_through(bound):
    flags = bytearray(b"\x01") * (bound + 1)
    flags[:2] = b"\x00\x00"
    for q in range(2, isqrt(bound) + 1):
        if flags[q]:
            for m in range(q * q, bound + 1, q):
                flags[m] = 0
    return tuple(q for q in range(2, bound + 1) if flags[q])


PRIMES = primes_through(BOUND)


@cache
def proper(m):
    ds = set()
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            ds.add(d)
            ds.add(m // d)
    return tuple(sorted(ds))


@cache
def literal_c(n):
    if n == 1:
        return Fraction(1)
    result = Fraction(n)
    for m in (n - 1, n + 1):
        for d in proper(m):
            assert 1 < d < n
            result /= literal_c(d)
    return result


def literal_D(m):
    result = Fraction(1)
    for d in proper(m):
        result *= literal_c(d)
    return result


def exponents(x):
    """All possible prime sources are <= BOUND in these declared inputs."""
    residual = (x.numerator, x.denominator)
    answer = {}
    for integer, sign in zip(residual, (1, -1)):
        for q in PRIMES:
            while integer % q == 0:
                answer[q] = answer.get(q, 0) + sign
                integer //= q
            if integer == 1:
                break
        assert integer == 1, "An uncertified factor remains"
    return {q: e for q, e in answer.items() if e}


def basis_coordinates(x):
    original = x
    coefficients = {}
    previous = BOUND + 1
    while True:
        fs = exponents(x)
        odd = [q for q in fs if q != 2]
        if not odd:
            t = fs.get(2, 0)
            break
        q = max(odd)
        assert q < previous
        previous = q
        e = fs[q]
        coefficients[q] = e
        x /= literal_c(q) ** e
    rebuilt = Fraction(2) ** t
    for q, e in coefficients.items():
        rebuilt *= literal_c(q) ** e
    assert rebuilt == original
    return t, coefficients


def coordinate(x, p):
    return basis_coordinates(x)[1].get(p, 0)


def main():
    squares = []
    for p in SQUARE_PRIMES:
        lower = literal_D(p * p - 1)
        upper = literal_D(p * p + 1)
        c_square = literal_c(p * p)
        cube_D = literal_c(p) * c_square
        squares.append({"p": p,
                        "lower_coordinate": coordinate(lower, p),
                        "upper_coordinate": coordinate(upper, p),
                        "square_coefficient": coordinate(c_square, p),
                        "cube_D_coefficient": coordinate(cube_D, p)})
    roots = []
    for n, p in ROOTS:
        S = literal_D(n - 1) * literal_D(n + 1)
        roots.append({"n": n, "p": p,
                      "basis_coordinate": coordinate(S, p),
                      "S_fraction": [str(S.numerator), str(S.denominator)]})
    reviewed = json.loads((Path(__file__).parents[1] / "unit_constraint_track" /
                           "prime_basis_square_checks.json").read_text())
    expected_squares = {row["p"]: row for row in reviewed["squares"]}
    for row in squares:
        ref = expected_squares[row["p"]]
        assert row["lower_coordinate"] == ref["sides"][0]["coordinate"]
        assert row["upper_coordinate"] == ref["sides"][1]["coordinate"]
        assert row["square_coefficient"] == ref["square_coefficient"]
        assert row["cube_D_coefficient"] == ref["cube_D_coefficient"]
    expected_roots = {row["n"]: row for row in reviewed["original_roots"]}
    for row in roots:
        ref = expected_roots[row["n"]]
        assert row["basis_coordinate"] == ref["basis_coordinate"]
        assert row["S_fraction"] == ref["S_fraction"]
    output = {"method": "literal Fraction recurrence and literal descending prime-column elimination",
              "scope": "Six fixed square boundaries and eleven fixed actual roots; no search",
              "all_match_reviewed_certificate": True,
              "squares": squares, "roots": roots}
    target = Path(__file__).with_name("prime_basis_square_independent_checks.json")
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"all_match_reviewed_certificate": True,
                      "square_count": len(squares), "root_count": len(roots)}))


if __name__ == "__main__":
    main()
