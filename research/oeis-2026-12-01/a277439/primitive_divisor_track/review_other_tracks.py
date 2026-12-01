"""Independent exact audit of the integer-relation and six-step tracks.

No implementation from either reviewed track is imported. Saved matrix
orderings and relation coefficients are treated as certificates and checked
against fresh literal canonical Fractions. The determinant uses rational
Gaussian elimination rather than the originating Bareiss implementation.
Only the declared support and examples are evaluated.
"""

from fractions import Fraction
from functools import cache, reduce
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import json


BASE = Path(__file__).resolve().parents[1]


@cache
def c(n):
    if n == 1:
        return Fraction(1)
    value = Fraction(n)
    for i in range(1, n):
        q = i + 1
        for m in (n - 1, n + 1):
            if m % q == 0 and m // q < n:
                value /= c(m // q)
    return value


def D(m):
    return prod((c(d) for d in range(2, m) if m % d == 0), start=Fraction(1))


def prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


def factor_over(x, primes):
    numerator, denominator = x.numerator, x.denominator
    answer = {}
    for p in primes:
        value = 0
        while numerator % p == 0:
            numerator //= p
            value += 1
        while denominator % p == 0:
            denominator //= p
            value -= 1
        if value:
            answer[p] = value
    assert numerator == denominator == 1
    return answer


def rational_determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    answer = Fraction(1)
    for j in range(len(a)):
        pivot = next(i for i in range(j, len(a)) if a[i][j])
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            answer = -answer
        value = a[j][j]
        answer *= value
        for i in range(j + 1, len(a)):
            ratio = a[i][j] / value
            for k in range(j, len(a)):
                a[i][k] -= ratio * a[j][k]
    return answer


def ratio_data(x):
    return [str(x.numerator), str(x.denominator)]


def R(m):
    return c(m) * D(m) / m


def norm(a, b):
    return a * a + a * b + b * b


def main():
    saved = json.loads((BASE / 'integer_relation_track/integer_relation_audit.json').read_text())
    source = json.loads((BASE / 'independent-track/odd_unit_relation.json').read_text())
    certificate = saved['saved_relation']
    coefficients = {row['n']: row['multiplicity'] for row in source['terms']}
    support = sorted(coefficients)
    row_primes = certificate['minor_row_primes']
    assert all(prime(p) for p in row_primes)
    assert all(n % 2 and n >= 3 for n in support)
    columns = {n: factor_over(c(n), row_primes) for n in support}
    for row in source['terms']:
        assert columns[row['n']] == {int(p): e for p, e in row['prime_exponents'].items()}
    assert coefficients == {int(n): a for n, a in certificate['unique_primitive_integer_relation'].items()}
    assert reduce(gcd, coefficients.values()) == 1
    assert all(a > 0 for a in coefficients.values())
    for p in row_primes:
        assert sum(coefficients[n] * columns[n].get(p, 0) for n in support) == 0
    minor_columns = sorted(n for n in support if n != 99)
    assert minor_columns == certificate['minor_column_indices']
    matrix = [[columns[n].get(p, 0) for n in minor_columns] for p in row_primes]
    assert matrix == certificate['minor_matrix']
    determinant = rational_determinant(matrix)
    assert determinant == coefficients[99] == 8906678027

    for record in saved['normal_forms']:
        rhs = Fraction(2) ** record['residual_2_exponent']
        for p, exponent in record['odd_prime_c_exponents'].items():
            rhs *= c(int(p)) ** exponent
        assert c(record['n']) == rhs
    assert c(9) ** 3 * c(5) ** 3 * c(7) / (c(45) * c(3) ** 4 * c(11) ** 2 * c(23)) == 2
    assert (c(99) * c(3) ** 5 * c(11) ** 3 * c(23) ** 2 * c(45) ** 2
            == c(9) ** 6 * c(5) ** 3 * c(17))

    L = lcm(*support)
    embedding_n = L * (2 * L - 3) ** 2 - 1
    assert L % 2 and L >= 3 and embedding_n % 2 == 0
    assert embedding_n - 1 == (L - 2) * (2 * L - 1) ** 2
    assert (2 * L - 3) ** 2 < embedding_n + 1
    assert (2 * L - 1) ** 2 <= embedding_n - 1 < embedding_n + 1
    assert all((embedding_n + 1) % s == 0 and 1 < s < embedding_n + 1 for s in support)
    assert str(L) == saved['H2_embedding_of_saved_support']['L']
    assert str(embedding_n) == saved['H2_embedding_of_saved_support']['n']
    assert len(str(embedding_n)) == 134

    S74 = D(73) * D(75)
    S606 = D(605) * D(607)
    assert prime(73) and prime(607)
    assert S74 == Fraction(5625, 851968)
    assert S606 == Fraction(76704199, 10915931848637310566400)
    assert norm(Fraction(225, 3328), Fraction(75, 3328)) == S74
    q = Fraction(11 ** 2 * 13, 2 ** 19 * 3 ** 6 * 5 * 7)
    assert norm(49 * q / 61, -15 * q / 61) == S606
    correction = R(55) * R(121) / R(11)
    assert correction == S606 / 605
    norm_prime_support = [2, 3, 5, 7, 11, 13, 31, 61]
    correction_vector = factor_over(correction, norm_prime_support)
    assert correction_vector[5] == -3
    assert not [(a, b) for a in range(5) for b in range(5)
                if (a or b) and (a * a + a * b + b * b) % 5 == 0]
    assert 5 ** 2 < 75 and 3 ** 2 < 75
    assert 5 ** 2 < 607 and 11 ** 2 < 607

    generator_checks = []
    for p, rho in ((5, 9), (7, 39), (11, 63), (13, 75)):
        m = 6 * p - 3
        x = D(m) / rho
        primes = [r for r in range(2, m + 1) if prime(r)]
        vector = factor_over(x, primes)
        assert vector[p] == -1 and max(vector) == p
        generator_checks.append({'p': p, 'm': m, 'X': ratio_data(x), 'valuations': vector})
    for n in (0, 1, 2, 3, 7, 10):
        assert D(n) * D(n + 3) == 1 / (R(n + 1) * R(n + 2))
        assert D(n + 6) / D(n) == R(n + 1) * R(n + 2) / (R(n + 4) * R(n + 5))

    result = {
        'method': 'fresh literal canonical Fractions; rational Gaussian determinant; no imported originating evaluators',
        'integer_relation': {
            'support_size': len(support), 'complete_prime_rows': len(row_primes),
            'minor_determinant': int(determinant), 'coefficient_gcd': 1,
            'normal_form_indices_checked': [row['n'] for row in saved['normal_forms']],
            'H2_embedding_L': str(L), 'H2_embedding_n': str(embedding_n),
            'full_large_root_denominator_not_evaluated': True},
        'six_step': {'S74': ratio_data(S74), 'S606': ratio_data(S606),
                     'C606': ratio_data(correction), 'v5_C606': -3,
                     'norm_witnesses_checked': True,
                     'generator_checks': generator_checks,
                     'transfer_boundary_inputs': [0, 1, 2, 3, 7, 10]},
        'scope': 'Independent audit of fixed certificates and written algebra; no original-conjecture scan or complete proof.'}
    Path(__file__).with_name('other_tracks_review_results.json').write_text(
        json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
