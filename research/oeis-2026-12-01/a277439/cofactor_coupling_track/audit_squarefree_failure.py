"""Stop a specified lemma test at its first counterexample, then audit it.

Candidate: e_p(q*r)>=-2 for distinct odd primes r<q<p.  The search is
capped at p<=200 and stops immediately at the first failure.  This is
not an interval scan of A277439.  Exact Fraction checks are separate
from the alias evaluator that locates the failure.
"""

from pathlib import Path
import json

from audit_cofactor import (
    alias_valuation, divisors_from_factorization, factor, is_prime,
    kernel, rational_D, rational_c, rational_valuation, scalar_valuation,
)


def locate_failure():
    visited = 0
    primes = [p for p in range(3, 201, 2) if is_prime(p)]
    for p in primes:
        for q in primes:
            if q >= p:
                break
            for r in primes:
                if r >= q:
                    break
                visited += 1
                value = alias_valuation(p, q * r)
                if value < -2:
                    return p, q, r, value, visited
    raise AssertionError("Specified lemma failure not reproduced within cap")


def main():
    p, q, r, value, visited = locate_failure()
    assert (p, q, r, value, visited) == (37, 29, 23, -3, 156)
    m, n = p * q * r, p * q * r - 1
    assert m == 24679 and n == 24678 and is_prime(n - 1)
    assert p * p < n + 1
    assert scalar_valuation(p, q * r) == rational_valuation(p, rational_c(q * r)) == value
    denominator = rational_D(m)
    c_n = rational_c(n)
    assert c_n * denominator == n and c_n != n
    dd = divisors_from_factorization(m)[1:-1]
    expected = {p: 0, q: 2, r: 3, 2: -118, 3: -63}
    rows = {}
    for prime in (p, q, r, 2, 3):
        terms = []
        for d in dd:
            v = scalar_valuation(prime, d)
            assert v == rational_valuation(prime, rational_c(d))
            if prime in (p, q, r):
                assert v == alias_valuation(prime, d)
            terms.append([d, v])
        assert sum(v for _, v in terms) == expected[prime]
        assert rational_valuation(prime, denominator) == expected[prime]
        rows[str(prime)] = {"terms": terms, "valuation_of_D": expected[prime]}
    result = {
        "status": "Candidate lower bound refuted exactly; original A277439 is not refuted.",
        "candidate": "e_p(q*r) >= -2 for distinct odd primes r<q<p",
        "requested_cap_p": 200,
        "stopped_at_first_failure": True,
        "visited_prime_triples": visited,
        "p": p, "q": q, "r": r,
        "cofactor": q * r,
        "cofactor_valuation": value,
        "nonzero_cofactor_aliases": [[1, 18, 1, kernel(18, 1)]],
        "n": n,
        "neighbor_factorizations": {str(n - 1): factor(n - 1), str(n + 1): factor(n + 1)},
        "h2": True,
        "proper_divisor_valuations": rows,
        "c_n_numerator": str(c_n.numerator),
        "c_n_denominator": str(c_n.denominator),
        "c_n_numerator_bits": c_n.numerator.bit_length(),
        "c_n_denominator_bits": c_n.denominator.bit_length(),
        "failures_of_audit": [],
    }
    Path(__file__).with_name("squarefree_failure_independent_audit.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
