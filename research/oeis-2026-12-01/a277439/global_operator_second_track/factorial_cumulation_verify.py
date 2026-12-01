"""Independent exact one-input audit using the rounded Möbius recursion.

Imports no search/valuation implementation.  Möbius values are calculated
by ordinary trial division.  The complete auxiliary rational product is
reconstructed with Fraction and factorial, not only its 2-coordinate.
The operator proof in OPERATORS.md establishes that this is the canonical
product Q(n).  Separate source-modulus propagation checks the Phi_3 pole.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path
import json
import sys


def mobius_trial(n):
    sign, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
        p += 1
    return -sign if n > 1 else sign


def rounded(n, q):
    return (n - 1) // q + int((n + 1) % q == 0)


@cache
def coefficients(n):
    assert n >= 2
    out = Counter()
    for q in range(2, n + 2):
        t = rounded(n, q)
        assert 0 <= t < n
        if t >= 2:
            out[t] += mobius_trial(q)
    return {t: a for t, a in sorted(out.items()) if a}


@cache
def exact_Q(n):
    if n < 2:
        return Fraction(1)
    out = Fraction(factorial(n))
    for t, a in coefficients(n).items():
        out *= exact_Q(t) ** a
    return out


def valuation_integer(n, p):
    assert n > 0
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return a


@cache
def modulus_cumulation(r, n):
    if n < 2:
        return 0
    return n // r + sum(a * modulus_cumulation(r, t)
                       for t, a in coefficients(n).items())


def source_modulus_direct(r, n):
    # A direct sum over complete trial-divisor lists, not propagation to
    # multiples and not the rounded-Mobius recursion.
    values = [0] * (n + 1)
    for k in range(2, n + 1):
        value = int(k % r == 0)
        for m in (k - 1, k + 1):
            for d in range(2, isqrt(m) + 1):
                if m % d == 0:
                    value -= values[d]
                    if d * d != m:
                        value -= values[m // d]
        values[k] = value
    return sum((n // d) * values[d] for d in range(2, n + 1))


def main():
    sys.set_int_max_str_digits(0)
    target = 22575
    Q = exact_Q(target)
    numerator_v2 = valuation_integer(Q.numerator, 2)
    denominator_v2 = valuation_integer(Q.denominator, 2)
    assert numerator_v2 - denominator_v2 == -18
    assert Q.denominator == 2**18 * 19**2
    powers, r = [], 2
    while r <= target:
        val = modulus_cumulation(r, target)
        powers.append({"modulus": r, "coordinate": val})
        r *= 2
    assert sum(row["coordinate"] for row in powers) == -18

    thirds, r = [], 3
    while r <= 284:
        coordinate = modulus_cumulation(r, 284)
        direct = source_modulus_direct(r, 284)
        assert coordinate == direct
        thirds.append({"modulus": r, "coordinate": coordinate})
        r *= 3
    assert [row["coordinate"] for row in thirds] == [-3, 9, 7, 1, 1]
    assert sum(row["coordinate"] for row in thirds) == 15

    # The punctured-interval interpretation also handles n=1, where
    # t_2(1)=1 and strict descent is deliberately not asserted.
    assert rounded(1, 2) == 1
    for n in range(1, 101):
        A = [*range(1, n), n + 1]
        for q in range(2, 102):
            quotients = [a // q for a in A if a % q == 0]
            assert quotients == list(range(1, rounded(n, q) + 1))

    rational_file = Path(__file__).with_name("factorial_cumulation_exact_fraction.json")
    rational_file.write_text(json.dumps({
        "n": target, "numerator": str(Q.numerator),
        "denominator": str(Q.denominator),
    }, indent=2) + "\n")
    result = {
        "status": "Independent exact rational audit passed; the auxiliary integrality candidate is false.",
        "scope": "Only n=22575 and the supplied source-modulus case n=284; no search extension.",
        "n": target,
        "Q_n_numerator_bits": Q.numerator.bit_length(),
        "Q_n_denominator_bits": Q.denominator.bit_length(),
        "numerator_v2": numerator_v2,
        "denominator_v2": denominator_v2,
        "v2_Q_n": -18,
        "exact_reduced_denominator": Q.denominator,
        "denominator_factorization": {"2": 18, "19": 2},
        "exact_fraction_file": rational_file.name,
        "exact_fraction_file_sha256": sha256(rational_file.read_bytes()).hexdigest(),
        "root_Mobius_coefficients": coefficients(target),
        "two_power_components": powers,
        "three_power_components_at_284": thirds,
        "source_modulus_trial_divisor_checks_agree": True,
        "actual_v3_Q_284": 15,
        "punctured_interval_boundary_checks": 10000,
        "rational_recursion_states": exact_Q.cache_info().currsize,
        "failures": [],
        "limitations": [
            "The exact rational reconstruction uses the proved rounded-Mobius identity.",
            "This is not an original A277439 counterexample or a Lean certificate.",
        ],
    }
    Path(__file__).with_name("factorial_cumulation_independent_audit.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps({k: v for k, v in result.items()
                      if k != "root_Mobius_coefficients"}, indent=2))


if __name__ == "__main__":
    main()
