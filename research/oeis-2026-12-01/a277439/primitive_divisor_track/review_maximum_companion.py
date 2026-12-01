"""Independent fixed-boundary audit of the actual-support obstruction.

Uses this reviewer's literal quotient-indexed canonical Fraction evaluator,
not the originating actual-support implementation. Only seven explicitly
listed inputs are evaluated; no prefix or parameter search is performed.
"""

from pathlib import Path
import json

from audit_primitive import c, D, prime, vp, vp_integer, fraction_data


POSITIVE_CASES = ((38, 7), (40, 7), (44, 7), (46, 7), (126, 13))
EXCLUDED_ENDPOINTS = ((26, 5), (34, 5))


def child_set(m):
    return {d for d in range(2, m) if m % d == 0}


def main():
    rows = []
    for n, ell in POSITIVE_CASES + EXCLUDED_ENDPOINTS:
        assert n > 2 and n % 2 == 0 and prime(ell)
        left, right = child_set(n - 1), child_set(n + 1)
        assert not left.intersection(right)
        support = left.union(right)
        M = max(support)
        assert M in (2 * ell - 1, 2 * ell + 1)
        branches = [m for m in (n - 1, n + 1) if M in child_set(m)]
        assert len(branches) == 1
        branch = branches[0]
        q = branch // M
        assert q >= 3 and q % 2 == 1
        S = D(n - 1) * D(n + 1)
        assert c(n) * S == n
        if (n, ell) in POSITIVE_CASES:
            assert q + 2 < ell
            assert ell not in support
            other_companion = 2 * ell + 1 if M == 2 * ell - 1 else 2 * ell - 1
            assert other_companion not in support
            assert vp(S, ell) == -1
            assert vp_integer(n, ell) == 0
            assert vp(c(n), ell) == 1
        else:
            assert ell == 5 and q == 3 and q + 2 == ell
            assert vp(S, ell) == vp(c(n), ell) == 0
        rows.append({'n': n, 'ell': ell, 'maximum_child': M,
                     'selected_branch': branch, 'branch_cofactor': q,
                     'full_actual_support': sorted(support),
                     'S': fraction_data(S), 'c': fraction_data(c(n)),
                     'S_valuation': vp(S, ell), 'c_valuation': vp(c(n), ell),
                     'criterion_satisfied': q + 2 < ell})
    result = {'method': 'independent literal quotient-indexed canonical Fractions',
              'declared_positive_cases': POSITIVE_CASES,
              'declared_excluded_endpoints': EXCLUDED_ENDPOINTS,
              'all_checks_passed': True,
              'checks': rows,
              'scope': 'Fixed boundary examples support the separate all-parameter proof; original A277439 remains open.'}
    Path(__file__).with_name('maximum_companion_review_results.json').write_text(
        json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items() if key != 'checks'}, indent=2))


if __name__ == '__main__':
    main()
