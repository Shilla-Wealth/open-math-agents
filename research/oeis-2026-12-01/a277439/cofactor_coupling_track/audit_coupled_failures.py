"""Independent exact audit of specified cofactor-coupling counterexamples.

No interval is searched.  Each specified divisor product is evaluated by
the literal Fraction recurrence and separately by integer valuations.
The examples refute only proposed intermediate lemmas, not A277439.
"""

from pathlib import Path
import json

from audit_cofactor import (
    alias_valuation, divisors_from_factorization, factor, is_prime,
    kernel, rational_D, rational_c, rational_valuation,
    scalar_D, scalar_valuation,
)


def nonzero_aliases(prime, n):
    terms = []
    modulus, exponent = prime, 1
    while modulus <= n:
        for a in range(n // (modulus + 1) + 1, (n - 1) // (modulus - 1) + 1):
            b = n - a * modulus
            coefficient = kernel(a, b)
            if coefficient:
                terms.append([exponent, a, b, coefficient])
        modulus *= prime
        exponent += 1
    return terms


def audit(p, q, expected):
    assert is_prime(p) and is_prime(q) and p > q
    m = p * q * q
    dd = divisors_from_factorization(m)[1:-1]
    rational = rational_D(m)
    rows = {}
    for prime in (2, 3, p, q):
        terms = []
        for d in dd:
            scalar = scalar_valuation(prime, d)
            literal = rational_valuation(prime, rational_c(d))
            assert scalar == literal
            if prime in (p, q):
                assert scalar == alias_valuation(prime, d)
            terms.append([d, scalar])
        total = sum(v for _, v in terms)
        assert total == scalar_D(prime, m) == rational_valuation(prime, rational)
        if prime in expected:
            assert total == expected[prime]
        rows[str(prime)] = {"terms": terms, "valuation_of_D": total}
    return {
        "p": p,
        "q": q,
        "m": m,
        "neighbor_factorizations": {str(m - 2): factor(m - 2), str(m + 2): factor(m + 2)},
        "q_squared_equals_10p_minus_1": q * q == 10 * p - 1,
        "verified_prime_valuations": rows,
        "q_aliases_at_pq": nonzero_aliases(q, p * q),
        "p_aliases_at_q_squared": nonzero_aliases(p, q * q),
        "D_fraction_numerator": str(rational.numerator),
        "D_fraction_denominator": str(rational.denominator),
        "D_fraction_numerator_bits": rational.numerator.bit_length(),
        "D_fraction_denominator_bits": rational.denominator.bit_length(),
    }


def main():
    cases = [
        audit(127, 107, {127: -2, 107: 4}),
        audit(1613, 127, {1613: 0, 127: -1}),
        audit(2657, 163, {2657: 0, 163: 0, 2: -3757, 3: -1707}),
    ]
    result = {
        "status": "All specified exact checks passed; no counterexample to A277439.",
        "scope": "Three specified mixed prime-square divisor products; no broad scan.",
        "cases": cases,
        "failures": [],
    }
    Path(__file__).with_name("coupled_failures_independent_audit.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps({
        "status": result["status"],
        "cases": [{k: v for k, v in case.items() if not k.startswith("D_fraction_")}
                  for case in cases],
    }, indent=2))


if __name__ == "__main__":
    main()
