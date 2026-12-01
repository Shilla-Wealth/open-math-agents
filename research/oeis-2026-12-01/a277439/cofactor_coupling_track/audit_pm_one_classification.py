"""Independent exact checks of the conditional t=ap+-1 classification.

This tests a proved coefficient classification and its stated cofactor
hypotheses. It searches neither a new interval nor arbitrary unit products.
Only Python's standard library is needed.
"""

from pathlib import Path
import json

from audit_cofactor import (
    alias_valuation, factor, is_prime, kernel, rational_D, rational_c,
    rational_valuation, scalar_D, scalar_valuation, whole_kernel_polynomials,
)


def two_part(a):
    exponent = 0
    while a % 2 == 0:
        a //= 2
        exponent += 1
    return exponent, a


def tau(a):
    out = 1
    for _, exponent in factor(a):
        out *= exponent + 1
    return out


def predicted_coefficient(a):
    r, u = two_part(a)
    return int(r % 2 == 0) - (r // 2 + 1) * tau(u)


def minus_two_form(a):
    r, u = two_part(a)
    return (r == 1 and is_prime(u)) or a in (8, 16)


def minus_three_form(a):
    r, u = two_part(a)
    ff = factor(u)
    prime_square = len(ff) == 1 and ff[0][1] == 2
    return (r == 1 and prime_square) or (r == 2 and is_prime(u)) or a in (32, 64)


def form_name(a):
    r, u = two_part(a)
    if r == 1:
        return "2*ell^2"
    if r == 2:
        return "4*ell"
    assert a in (32, 64)
    return str(a)


def main():
    coefficient_checks = 0
    for a in range(1, 1025):
        actual = kernel(a, 1)
        assert actual == predicted_coefficient(a)
        if a % 2 == 0:
            assert (actual == -2) == minus_two_form(a)
            assert (actual == -3) == minus_three_form(a)
        coefficient_checks += 1

    polynomials = whole_kernel_polynomials(256)
    for a in range(1, 257):
        assert polynomials[a].get(1, 0) == predicted_coefficient(a)

    primes = [p for p in range(3, 200, 2) if is_prime(p)]
    rows = []
    square_zeros = []
    distinct_zeros = []
    distinct_form_examples = {}
    for p in primes:
        lower = [q for q in primes if q < p]
        for i, q in enumerate(lower):
            for s in lower[:i + 1]:
                t = q * s
                residue = t % p
                if residue not in (1, p - 1):
                    continue
                epsilon = 1 if residue == 1 else -1
                a = (t - epsilon) // p
                assert a >= 2 and a % 2 == 0 and a + 1 < p
                assert t <= (p - 2) ** 2 < p * p
                # Check the literal strict alias interval, including endpoints.
                aliases = list(range(t // (p + 1) + 1, (t - 1) // (p - 1) + 1))
                assert aliases == [a]
                e = scalar_valuation(p, t)
                literal_e = rational_valuation(p, rational_c(t))
                assert e == literal_e == alias_valuation(p, t) == predicted_coefficient(a)
                D_e = scalar_D(p, p * t)
                literal_D = rational_valuation(p, rational_D(p * t))
                assert D_e == literal_D == tau(t) - 1 + e
                square = q == s
                if square:
                    assert epsilon == -1
                    predicted_zero = a % 2 == 0 and is_prime(a // 2) and (a // 2) % 2 == 1
                    assert (D_e == 0) == predicted_zero
                    if predicted_zero:
                        assert p % 4 == (a // 2) % 4 == 1
                        square_zeros.append([p, q, a, epsilon])
                else:
                    predicted_zero = minus_three_form(a)
                    assert (D_e == 0) == predicted_zero
                    if predicted_zero:
                        distinct_zeros.append([p, q, s, a, epsilon])
                        distinct_form_examples.setdefault(form_name(a), [p, q, s, a, epsilon])
                rows.append({
                    "p": p, "q": q, "s": s, "t": t, "a": a,
                    "epsilon": epsilon, "square": square,
                    "e_p_t": e, "e_p_D_pt": D_e,
                })

    assert any(row["p"] == 5 and row["q"] == row["s"] == 3 and row["e_p_D_pt"] == 1
               for row in rows)
    assert [17, 13, 10, -1] in square_zeros
    assert [37, 29, 23, 18, 1] in distinct_zeros
    result = {
        "status": "Conditional classification verified by independent exact checks; A277439 remains open.",
        "coefficient_range": [1, 1024],
        "recursive_coefficient_checks": coefficient_checks,
        "independent_whole_polynomial_checks": len(polynomials),
        "cofactor_scope": "odd primes 3<=s<=q<p<200 with q*s congruent to +1 or -1 modulo p",
        "cofactor_cases": len(rows),
        "square_cases": sum(row["square"] for row in rows),
        "distinct_prime_cases": sum(not row["square"] for row in rows),
        "square_zero_cases": square_zeros,
        "distinct_prime_zero_cases": distinct_zeros,
        "first_distinct_prime_example_by_form": distinct_form_examples,
        "records": rows,
        "failures": [],
    }
    Path(__file__).with_name("pm_one_classification_independent_audit.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps({key: value for key, value in result.items() if key != "records"}, indent=2))


if __name__ == "__main__":
    main()
