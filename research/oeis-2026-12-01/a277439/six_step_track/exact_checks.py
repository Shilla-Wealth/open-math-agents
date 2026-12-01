#!/usr/bin/env python3
"""Exact canonical checks for the Mobius/six-step reformulation.

No saved valuation or kernel data are imported.  Canonical c and D are
computed by recursive proper-divisor products of Fraction values.  The
checks concern declared identities and two fixed auxiliary failures;
they do not extend an original-conjecture search interval.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


def factor(n: int) -> dict[int, int]:
    assert n >= 1
    result: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


@cache
def divisors(n: int) -> tuple[int, ...]:
    assert n >= 1
    ds = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            ds.append(d)
            if d * d != n:
                ds.append(n // d)
    return tuple(sorted(ds))


def mu(n: int) -> int:
    f = factor(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)


def ell(n: int) -> int:
    """Multiplicative von Mangoldt atom: p at p^k; 1 otherwise."""
    f = factor(n)
    return next(iter(f)) if len(f) == 1 else 1


@cache
def D(n: int) -> Fraction:
    assert n >= 0
    if n < 2:
        return Fraction(1)
    return prod((c(d) for d in divisors(n) if 1 < d < n), start=Fraction(1))


@cache
def c(n: int) -> Fraction:
    assert n >= 1
    if n == 1:
        return Fraction(1)
    return Fraction(n, 1) / (D(n - 1) * D(n + 1))


def R(n: int) -> Fraction:
    assert n >= 1
    return c(n) * D(n) / n


def rho(n: int) -> int:
    assert n >= 1
    return n // ell(n)


def X(n: int) -> Fraction:
    return D(n) / rho(n)


def S(n: int) -> Fraction:
    return D(n - 1) * D(n + 1)


def G(n: int) -> int:
    return rho(n - 1) * rho(n + 1)


def correction(n: int) -> Fraction:
    return S(n) / G(n)


def root_weights(n: int) -> dict[int, int]:
    weights: dict[int, int] = {}
    for m in (n - 1, n + 1):
        for d in divisors(m):
            if 1 < d < m:
                weights[d] = weights.get(d, 0) + mu(m // d)
    return {d: w for d, w in sorted(weights.items()) if w}


def val(q: Fraction, p: int) -> int:
    def order(n: int) -> int:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        return e
    return order(q.numerator) - order(q.denominator)


def valuations(q: Fraction) -> dict[int, int]:
    result = factor(q.numerator)
    for p, e in factor(q.denominator).items():
        result[p] = result.get(p, 0) - e
    return {p: e for p, e in sorted(result.items()) if e}


def is_prime(n: int) -> bool:
    f = factor(n)
    return len(f) == 1 and next(iter(f.values())) == 1


def is_h2(n: int) -> bool:
    return all(is_prime(m) or all(p * p < n + 1 for p in factor(m))
               for m in (n - 1, n + 1))


def rational(q: Fraction) -> dict[str, int]:
    return {"numerator": q.numerator, "denominator": q.denominator}


def eisenstein_norm(a: Fraction, b: Fraction) -> Fraction:
    """N(a+b*zeta), where zeta^2-zeta+1=0."""
    return a * a + a * b + b * b


def green(k: int) -> int:
    assert k >= 0
    return (1, 1, 0, -1, -1, 0)[k % 6]


def check_identities(bound: int = 128) -> dict[str, int]:
    counts = {"mobius_atom": 0, "source_reduced_D": 0,
              "root_pair_and_charge": 0, "three_step": 0,
              "six_step": 0, "green_product": 0}
    for m in range(1, bound + 1):
        atom = prod((R(d) ** mu(m // d) for d in divisors(m)),
                    start=Fraction(1))
        assert atom == c(m) / ell(m)
        counts["mobius_atom"] += 1
        rhs = rho(m) * prod((R(d) ** -mu(m // d)
                             for d in divisors(m) if 1 < d < m),
                            start=Fraction(1))
        assert rhs == D(m)
        counts["source_reduced_D"] += 1
        green_value = prod((R(j) ** -green(m - 1 - j)
                            for j in range(1, m)), start=Fraction(1))
        assert green_value == D(m)
        counts["green_product"] += 1
    for n in range(3, bound + 1):
        w = root_weights(n)
        residual = prod((R(d) ** -k for d, k in w.items()),
                        start=Fraction(1))
        assert S(n) == G(n) * residual
        assert residual == X(n - 1) * X(n + 1)
        charge: dict[int, int] = {}
        for d, k in w.items():
            for t, coefficient in ((d - 1, k), (d, -k), (d + 1, k)):
                charge[t] = charge.get(t, 0) + coefficient
        charge_product = prod((D(t) ** k for t, k in charge.items()),
                              start=Fraction(1))
        assert charge_product == residual
        # Evaluate the integer charge polynomial at zeta in Z[zeta].
        # zeta^r is encoded by its coefficients in the basis (1,zeta).
        powers = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
        a = sum(k * powers[t % 6][0] for t, k in charge.items())
        b = sum(k * powers[t % 6][1] for t, k in charge.items())
        assert (a, b) == (0, 0)
        counts["root_pair_and_charge"] += 1
    for n in range(0, bound + 1):
        assert D(n) * D(n + 3) * R(n + 1) * R(n + 2) == 1
        counts["three_step"] += 1
        assert D(n + 6) / D(n) == R(n + 1) * R(n + 2) / (R(n + 4) * R(n + 5))
        counts["six_step"] += 1
    return counts


def triangular_checks() -> list[dict]:
    records = []
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        m = 6 * p - 3
        x = X(m)
        f = valuations(x)
        assert f[p] == -1 and all(r <= p for r in f)
        # Express odd X(m) using only actual EVEN-root corrections.
        product = Fraction(1)
        for j, n in enumerate(range(m - 1, 2, -2)):
            product *= correction(n) ** ((-1) ** j)
        assert product == x
        records.append({"p": p, "m": m, "root_parity": "even", "X": rational(x),
                        "valuations": f})
    return records


def fixed_failure(n: int, a: Fraction, b: Fraction) -> dict:
    s = S(n)
    assert is_h2(n) and not (is_prime(n - 1) and is_prime(n + 1))
    assert s != 1 and eisenstein_norm(a, b) == s
    w = root_weights(n)
    reconstructed = G(n) * prod((R(d) ** -k for d, k in w.items()),
                                start=Fraction(1))
    assert reconstructed == s
    return {
        "n": n, "H2": True,
        "neighbor_factors": {str(m): factor(m) for m in (n - 1, n + 1)},
        "S": rational(s), "S_valuations": valuations(s),
        "c": rational(c(n)), "G": G(n), "G_factors": factor(G(n)),
        "correction": rational(correction(n)),
        "correction_valuations": valuations(correction(n)),
        "root_weights": w,
        "R_values": {str(d): rational(R(d)) for d in w},
        "norm_witness": {"a": rational(a), "b": rational(b),
                         "formula": "a^2+a*b+b^2"},
    }


def main() -> None:
    n74 = fixed_failure(74, Fraction(225, 3328), Fraction(75, 3328))
    q = Fraction(11 ** 2 * 13, 2 ** 19 * 3 ** 6 * 5 * 7)
    n606 = fixed_failure(606, 49 * q / 61, -15 * q / 61)
    assert val(Fraction(G(606)), 5) == 1
    assert val(S(606), 5) == -2
    assert val(correction(606), 5) == -3
    energies = []
    for n in (3, 5):
        x, y, r = val(D(n), 2), val(D(n - 1), 2), val(R(n), 2)
        z = val(D(n + 1), 2)
        change = (z*z-z*x+x*x) - (x*x-x*y+y*y)
        assert change == r*r-r*(x-2*y)
        energies.append({"n": n, "d_n": x, "d_previous": y,
                         "r_n": r, "energy_change": change})
    assert [r["energy_change"] for r in energies] == [1, -1]
    h2_roots = {10: Fraction(1, 2), 26: Fraction(3, 160),
                28: Fraction(9, 80), 44: Fraction(81, 7168),
                74: Fraction(75, 851968)}
    h2_rows = []
    for n, expected in h2_roots.items():
        assert is_h2(n) and correction(n) == expected
        h2_rows.append({"n": n, "H2": True, "C": rational(expected),
                        "neighbors": {str(m): factor(m) for m in (n-1, n+1)}})
    recovered = {2: 1 / correction(10),
                 3: correction(28) / (2 * correction(26)),
                 5: 3 / (2 ** 5 * correction(26)),
                 7: 3 ** 4 / (2 ** 10 * correction(44)),
                 13: 3 * 5 ** 2 / (2 ** 16 * correction(74))}
    assert all(value == p for p, value in recovered.items())
    result = {
        "method": "independent literal Fraction canonical recurrence",
        "scope": "declared operator identities and fixed failures; no interval extension",
        "identity_checks": check_identities(),
        "triangular_correction_generators": triangular_checks(),
        "norm_failures": [n74, n606],
        "nonmonotone_eisenstein_energy": energies,
        "H2_correction_subgroup_explicit_primes": {
            "scope": "contains 2,3,5,7,13; no all-primes claim",
            "fixed_roots": h2_rows,
            "recovered_primes": list(recovered),
        },
        "all_checks_passed": True,
    }
    path = Path(__file__).with_name("exact_checks.json")
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"output": str(path), "identity_checks": result["identity_checks"],
                      "fixed_norm_failures": [74, 606],
                      "all_checks_passed": True}, indent=2))


if __name__ == "__main__":
    main()
