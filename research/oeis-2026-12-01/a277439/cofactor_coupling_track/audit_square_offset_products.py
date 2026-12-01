"""Independent exact audit of divisor products close to a prime square.

Fixed scope: odd primes p<=43 and 1<=s<=p-2, at both p^2+s and p^2-s.
The predicted E-kernel sum is checked against the literal Fraction D
and a separate scalar proper-divisor valuation recurrence.
"""

from math import gcd
from pathlib import Path
import json

from audit_cofactor import (
    divisors_from_factorization, endpoint, is_prime, kernel,
    natural_valuation, rational_D, rational_c, rational_valuation,
    scalar_D, scalar_valuation,
)


def lower_E(a, t):
    return kernel(a, t - a)


def predicted_terms(p, s, sign):
    assert sign in (-1, 1) and 1 <= s <= p - 2
    if sign == -1 and s == 1:
        return []
    base = p + sign
    offset = s + sign
    common = gcd(base, offset)
    return [
        {"quotient": k, "a": base // k, "t": offset // k,
         "coefficient": lower_E(base // k, offset // k)}
        for k in divisors_from_factorization(common)[1:]
    ]


def main():
    records = []
    root_records = []
    old_square_identity_checks = 0
    primes = [p for p in range(3, 44, 2) if is_prime(p)]
    for p in primes:
        for s in range(1, p - 1):
            for sign in (-1, 1):
                m = p * p + sign * s
                terms = predicted_terms(p, s, sign)
                predicted = sum(term["coefficient"] for term in terms)
                direct = scalar_D(p, m)
                literal = rational_valuation(p, rational_D(m))
                assert predicted == direct == literal, (p, s, sign, predicted, direct, literal)
                scaled_band = list(range(m // (p + 1) + 1, (m - 1) // (p - 1) + 1))
                expected_band = [p] if sign == -1 and s == 1 else (
                    [p - 1, p] if sign == -1 else [p, p + 1]
                )
                assert scaled_band == expected_band
                for term in terms:
                    k, a, t = term["quotient"], term["a"], term["t"]
                    assert m % k == 0 and 1 < m // k < m
                    assert scalar_valuation(p, m // k) == term["coefficient"]
                    assert t >= 1
                    if sign == 1:
                        assert t < p and 2 * a <= p + t + 1
                        assert m // k == a * (p - 1) + t
                    else:
                        assert t <= p + 1 and 2 * a <= p + t - 1
                        assert m // k == a * (p + 1) - t
                records.append({
                    "p": p, "s": s, "sign": sign, "m": m,
                    "scaled_strict_band": scaled_band,
                    "formula_terms": terms, "valuation_of_D": direct,
                })

        # This is the previously established square-index identity,
        # included only as a consistency check of the new product formula.
        expected_old = 2 + endpoint(p + 1)
        assert scalar_valuation(p, p * p) == expected_old
        assert rational_valuation(p, rational_c(p * p)) == expected_old
        assert scalar_D(p, p * p - 1) == 0
        assert scalar_D(p, p * p + 1) == endpoint((p + 1) // 2)
        old_square_identity_checks += 1

        if p >= 5:
            n = p * p + 1
            expected_S = 1 + (endpoint((p + 1) // 3) if (p + 1) % 3 == 0 else 0)
            scalar_S = scalar_D(p, n - 1) + scalar_D(p, n + 1)
            literal_S = rational_valuation(p, rational_D(n - 1) * rational_D(n + 1))
            assert expected_S == scalar_S == literal_S
            assert rational_valuation(p, rational_c(n)) == natural_valuation(p, n) - expected_S
            x, power_two = p + 1, 0
            while x % 2 == 0:
                x //= 2
                power_two += 1
            predicted_zero = x == 3 and power_two % 2 == 1
            assert (expected_S == 0) == predicted_zero
            root_records.append({
                "p": p, "n": n, "v_p_denominator_product": scalar_S,
                "v_p_c_n": -scalar_S, "own_prime_cancels": scalar_S == 0,
            })

    assert len(records) == 506
    assert any(row["p"] == 3 and row["s"] == 1 and row["sign"] == 1
               and row["valuation_of_D"] == -1 for row in records)
    assert any(row["p"] == 5 and row["s"] == 2 and row["sign"] == 1
               and row["valuation_of_D"] == -1 for row in records)
    assert any(row["p"] == 5 and row["s"] == 3 and row["sign"] == -1
               and row["valuation_of_D"] == -1 for row in records)
    result = {
        "status": "Independent exact checks passed; the unrestricted A277439 theorem remains unproved.",
        "scope": "odd primes 3<=p<=43; both signs; every 1<=s<=p-2",
        "divisor_product_cases": len(records),
        "previous_prime_square_identity_consistency_checks": old_square_identity_checks,
        "root_p_squared_plus_one_cases": root_records,
        "records": records,
        "failures": [],
    }
    Path(__file__).with_name("square_offset_products_independent_audit.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps({key: value for key, value in result.items() if key != "records"}, indent=2))


if __name__ == "__main__":
    main()
