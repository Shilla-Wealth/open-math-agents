"""Independent exact one-input audit of the r=43 exceptional square root.

No parameter scan.  This file imports neither the originating certificate
nor the kernel evaluator.  It checks factor products and primality,
recomputes the complete Lucas conditions for the witness prime, and
evaluates the tiny coefficient tree using divisor counts.
"""

from functools import cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import json


@cache
def trial_prime(n):
    if n in (2, 3):
        return {"n": n, "prime": True, "method": "small prime"}
    assert n > 3 and n % 2 and n % 3
    bound = isqrt(n)
    count = 0
    for d in range(5, bound + 1, 6):
        count += 1
        assert n % d != 0, (n, d)
        if d + 2 <= bound:
            count += 1
            assert n % (d + 2) != 0, (n, d + 2)
    return {"n": n, "prime": True, "method": "exhaustive 6k+-1 trial division",
            "square_root_bound": bound, "candidates_checked": count}


def main():
    r = 43
    p = 26388279066623
    n = 696341272097973628072624130
    ell = 17197934878705583
    upper = {3: 5, 491: 1, 883: 1, 470689: 1, 3691403: 1, 3804067: 1}
    lucas_factors = {2: 1, 229: 1, 37550076154379: 1}
    odd_cofactor_primes = (101, 181, 369143)
    assert p == 3 * 2**r - 1 and n == p * p + 1
    prime_checks = [trial_prime(x) for x in sorted(
        {p, *upper.keys(), *lucas_factors.keys(), *odd_cofactor_primes}
    )]
    assert prod(q**e for q, e in upper.items()) == n + 1
    assert p * p < n + 1 and max(upper)**2 < n + 1
    assert p * p > 1 and len(upper) > 1
    assert 1 + (-1)**r == 0

    assert prod(q**e for q, e in lucas_factors.items()) == ell - 1
    lucas_checks = []
    base = 5
    assert pow(base, ell - 1, ell) == 1
    for q in lucas_factors:
        residue = pow(base, (ell - 1) // q, ell)
        g = gcd(residue - 1, ell)
        assert g == 1
        lucas_checks.append({"prime_factor": q, "residue": residue, "gcd": g})

    u = prod(odd_cofactor_primes)
    A = 6 * u
    assert A == 40489819098
    assert n == A * ell - 4
    assert 0 < n < ell * ell and ell > A + 3 and A > 4
    assert n % ell != 0
    low, high = n // (ell + 1) + 1, (n - 1) // (ell - 1)
    assert low == high == A
    assert gcd(A, -4 - 1) == 1 and gcd(A, -4 + 1) == 3
    assert len(set(odd_cofactor_primes)) == 3
    divisors_u = {prod(q**e for q, e in zip(odd_cofactor_primes, exponents))
                  for exponents in product((0, 1), repeat=3)}
    divisors_2u = divisors_u | {2 * d for d in divisors_u}
    assert len(divisors_u) == 8 and len(divisors_2u) == 16
    # C(u,1): every nontrivial divisor contributes its central 1;
    # u is odd, so the offset-two branch is empty.
    C_u_one = -(len(divisors_u) - 1)
    # C(2u,1): the other branch has only quotient 2, giving C(u,1).
    C_2u_one = -(len(divisors_2u) - 1) - C_u_one
    # At (A,-4), only quotient 3 from offset -3 survives.
    C_A_minus_four = -C_2u_one
    assert (C_u_one, C_2u_one, C_A_minus_four) == (-7, -8, 8)

    result = {
        "status": "Independent exact one-input certificate accepted; unrestricted A277439 remains open.",
        "scope": "Only the supplied r=43 input; no parameter or interval extension.",
        "r": r, "p": p, "n": n,
        "certified_small_and_parameter_primes": prime_checks,
        "upper_neighbor_factorization": upper,
        "H2": True,
        "own_p_coordinate_vanishes_by_square_offset_theorem": True,
        "ell": ell,
        "ell_minus_one_complete_factorization": lucas_factors,
        "lucas_base": base,
        "base_to_ell_minus_one_mod_ell": 1,
        "lucas_checks": lucas_checks,
        "A": A,
        "b": -4,
        "strict_band": [low, high],
        "n_below_ell_squared": True,
        "independent_coefficients": {"C(u,1)": C_u_one, "C(2u,1)": C_2u_one,
                                     "C(A,-4)": C_A_minus_four},
        "e_ell_c_n": 8,
        "v_ell_n": 0,
        "conclusion": "c(n) != n by the reviewed unrestricted global valuation identity.",
        "limitations": ["No literal expansion of the full rational c(n).",
                        "No new Lean formalization.",
                        "This is not a counterexample to A277439."],
        "failures": [],
    }
    Path(__file__).with_name("large_exception_independent_audit.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps({key: value for key, value in result.items()
                      if key != "certified_small_and_parameter_primes"}, indent=2))


if __name__ == "__main__":
    main()
