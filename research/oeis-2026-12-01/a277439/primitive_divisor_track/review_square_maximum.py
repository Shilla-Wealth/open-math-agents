"""Independent fixed audit of the square-bound largest-child criterion.

Two declared roots exercise its two-survivor case, and the already saved
H2 root 18230 checks its one-survivor case. A separate
factorization certificate checks the stated H2 limitation at 311468,
without evaluating any canonical value at that large root or its maximum.
No parameter or prefix scan is performed.
"""

from pathlib import Path
from math import prod
import json

from audit_primitive import c, D, prime, vp, vp_integer, fraction_data


def proper_divisors(m):
    return [d for d in range(2, m) if m % d == 0]


def main():
    rows = []
    for n, ell, M, secondary in ((926, 31, 309, 185),
                                  (934, 31, 311, 187),
                                  (18230, 1013, 6077, None)):
        assert prime(ell) and ell ** 2 >= n + 1
        branches = {R: proper_divisors(R) for R in (n - 1, n + 1)}
        support = branches[n - 1] + branches[n + 1]
        assert len(set(support)) == len(support)
        assert max(support) == M
        assert (M - 1) % ell == 0 or (M + 1) % ell == 0
        selected = next(R for R in branches if M in branches[R])
        opposite = next(R for R in branches if R != selected)
        q = selected // M
        assert q == 3
        if secondary is not None:
            assert opposite // secondary == q + 2 == 5
        else:
            assert prime(opposite)
        assert q + 2 < ell
        assert all(R <= ell ** 2 - 1 for R in branches)
        nonzero = sorted((d, vp(c(d), ell)) for d in support if vp(c(d), ell))
        expected_nonzero = [(M, -2)]
        if secondary is not None:
            expected_nonzero.append((secondary, -2))
        assert nonzero == sorted(expected_nonzero)
        for R, ds in branches.items():
            signed_residue = R % ell
            r = min(signed_residue, ell - signed_residue)
            assert r in (q, q + 2)
            for d in ds:
                k = R // d
                if k > r:
                    assert vp(c(d), ell) == 0
        S = D(n - 1) * D(n + 1)
        expected_total = -2 * len(expected_nonzero)
        assert vp(S, ell) == expected_total
        assert vp_integer(n, ell) == 0
        assert vp(c(n), ell) == -expected_total
        assert c(n) * S == n
        if n == 18230:
            assert n + 1 == 3 * 59 * 103
            assert prime(59) and prime(103) and prime(n - 1)
            assert 103 ** 2 < n + 1
        else:
            large_own_prime = 103 if n == 926 else 311
            assert prime(large_own_prime) and selected % large_own_prime == 0
            assert large_own_prime ** 2 >= n + 1
        rows.append({'n': n, 'ell': ell, 'maximum': M,
                     'selected_branch': selected, 'branch_cofactor': q,
                     'opposite_branch': opposite, 'secondary_child': secondary,
                     'complete_support': sorted(support),
                     'nonzero_child_coordinates_at_ell': nonzero,
                     'S_valuation': expected_total, 'c_valuation': -expected_total,
                     'H2': n == 18230,
                     'S': fraction_data(S), 'c': fraction_data(c(n))})

    # This portion is only an integer factorization/inequality certificate.
    limitation_M = 47 ** 3
    limitation_n = 3 * limitation_M - 1
    root_factors = {
        limitation_n - 1: {13: 2, 19: 1, 97: 1},
        limitation_n + 1: {3: 1, 47: 3},
    }
    maximum_factors = {
        limitation_M - 1: {2: 1, 23: 1, 37: 1, 61: 1},
        limitation_M + 1: {2: 4, 3: 2, 7: 1, 103: 1},
    }
    for collection in (root_factors, maximum_factors):
        for integer, factors in collection.items():
            assert all(prime(p) for p in factors)
            assert prod(p ** a for p, a in factors.items()) == integer
    assert limitation_M == 103823 and limitation_n == 311468
    assert limitation_n % 2 == 0
    assert (limitation_n + 1) // 3 == limitation_M
    assert (limitation_n - 1) // 13 == 23959 < limitation_M
    assert all(p ** 2 < limitation_n + 1
               for factors in root_factors.values() for p in factors)
    assert all(p ** 2 < limitation_n + 1
               for factors in maximum_factors.values() for p in factors)

    result = {
        'method': 'separate literal quotient-indexed canonical Fractions for three declared roots',
        'fixed_mechanism_checks': rows,
        'H2_limitation_certificate': {
            'n': limitation_n, 'global_maximum': limitation_M,
            'root_neighbor_factorizations': root_factors,
            'maximum_neighbor_factorizations': maximum_factors,
            'opposite_branch_largest_proper_divisor': 23959,
            'all_own_prime_squares_strictly_below_n_plus_one': True,
            'maximum_neighbor_primes_all_miss_square_threshold': True,
            'canonical_c_values_at_limitation_inputs_not_evaluated': True},
        'scope': 'Fixed proof-boundary and scope audits; no original counterexample or universal completion.'}
    Path(__file__).with_name('square_maximum_review_results.json').write_text(
        json.dumps(result, indent=2) + '\n')
    print(json.dumps({'declared_root_valuations': [(r['n'], r['S_valuation']) for r in rows],
                      'H2_limitation': limitation_n,
                      'limitation_maximum': limitation_M,
                      'all_checks_passed': True}, indent=2))


if __name__ == '__main__':
    main()
