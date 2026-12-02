#!/usr/bin/env python3
"""Exact fixed-case audits of B_p(D(p**4)) = 0 for p=269 or 367.

The contracted-coordinate evaluator and the canonical rational evaluator use
different divisor enumeration algorithms. The latter builds full ordinary
prime-exponent vectors, checks them against literal Fractions, and eliminates
the odd-prime c-columns. No search is run by this reproduction script.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import json
import sys


P = int(sys.argv[1]) if len(sys.argv) > 1 else 367
assert P in (269, 367), "Only the two declared fixed certificates are supported"


@cache
def factors(n):
    assert n >= 1
    result = []
    r = 2
    while r * r <= n:
        a = 0
        while n % r == 0:
            n //= r
            a += 1
        if a:
            result.append((r, a))
        r = 3 if r == 2 else r + 2
    if n > 1:
        result.append((n, 1))
    return tuple(result)


def prime(n):
    return n > 1 and factors(n) == ((n, 1),)


@cache
def factored_divisors(n):
    ds = [1]
    for q, a in factors(n):
        previous = ds[:]
        for j in range(1, a + 1):
            ds.extend(d * q**j for d in previous)
    return tuple(sorted(d for d in ds if 1 < d < n))


@cache
def contracted(n):
    if n <= 1:
        return 0
    if prime(n):
        return int(n == P)
    source = sum(a * ordinary_prime_weight(q) for q, a in factors(n))
    return source - sum(contracted(d) for m in (n - 1, n + 1)
                        for d in factored_divisors(m))


@cache
def ordinary_prime_weight(q):
    assert prime(q)
    if q == 2:
        return 0
    return int(q == P) + sum(contracted(d) for m in (q - 1, q + 1)
                            for d in factored_divisors(m))


# Independent proper-divisor enumeration: paired trial divisors, without
# using any prime factorization to generate the divisor list.
@cache
def paired_divisors(n):
    result = []
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            result.append(d)
            if d * d != n:
                result.append(n // d)
    return tuple(sorted(result))


@cache
def canonical_fraction(n):
    if n <= 1:
        return Fraction(1)
    result = Fraction(n)
    for m in (n - 1, n + 1):
        for d in paired_divisors(m):
            assert 1 < d < n
            result /= canonical_fraction(d)
    return result


def add(v, w, multiplier=1):
    for q, a in w.items():
        v[q] = v.get(q, 0) + multiplier * a
        if not v[q]:
            del v[q]


@cache
def canonical_vector(n):
    if n <= 1:
        return {}
    result = dict(factors(n))
    for m in (n - 1, n + 1):
        for d in paired_divisors(m):
            assert 1 < d < n
            add(result, canonical_vector(d), -1)
    return result


def as_fraction(v):
    numerator = prod(q**a for q, a in v.items() if a > 0)
    denominator = prod(q**(-a) for q, a in v.items() if a < 0)
    return Fraction(numerator, denominator)


audited_prime_columns = set()


def normal_form(v):
    remainder, beta = v.copy(), {}
    while any(q > 2 for q in remainder):
        q = max(q for q in remainder if q > 2)
        a = remainder[q]
        col = canonical_vector(q)
        assert prime(q) and col[q] == 1 and max(col) == q
        if q not in audited_prime_columns:
            assert as_fraction(col) == canonical_fraction(q)
            audited_prime_columns.add(q)
        beta[q] = a
        add(remainder, col, -a)
    assert set(remainder) <= {2}
    return remainder.get(2, 0), beta


def fraction_digest(value):
    def encode(n):
        return n.to_bytes((n.bit_length() + 7) // 8, "big")
    return {
        "numerator_bits": value.numerator.bit_length(),
        "denominator_bits": value.denominator.bit_length(),
        "numerator_big_endian_sha256": sha256(encode(value.numerator)).hexdigest(),
        "denominator_big_endian_sha256": sha256(encode(value.denominator)).hexdigest(),
    }


def main():
    assert prime(P)
    total_vector = {}
    total_fraction = Fraction(1)
    powers = []
    for j in range(1, 4):
        n = P**j
        v, f = canonical_vector(n), canonical_fraction(n)
        assert as_fraction(v) == f
        height, beta = normal_form(v)
        b = contracted(n)
        assert b == beta.get(P, 0)
        add(total_vector, v)
        total_fraction *= f
        powers.append({"exponent": j, "index": n, "B_p": b,
                       "T": height, "ordinary_p_valuation": v.get(P, 0),
                       "fraction": fraction_digest(f)})
    height, beta = normal_form(total_vector)
    assert as_fraction(total_vector) == total_fraction
    assert [row["B_p"] for row in powers] == [1, 2, -3]
    assert height == {269: -32173, 367: -98322}[P] and beta.get(P, 0) == 0

    cubic_sides = []
    for sign in (-1, 1):
        R = P**3 + sign
        assert factored_divisors(R) == paired_divisors(R)
        direct_terms = []
        for d in paired_divisors(R):
            got = contracted(d)
            _, b = normal_form(canonical_vector(d))
            assert got == b.get(P, 0)
            if got:
                direct_terms.append([d, got])
        cubic_sides.append({"sign": sign, "R": R, "factorization": factors(R),
                            "nonzero_direct_terms": direct_terms,
                            "coordinate_sum": sum(x[1] for x in direct_terms)})
    assert [row["coordinate_sum"] for row in cubic_sides] == {269: [17, -11], 367: [-9, 15]}[P]
    assert 3 - sum(row["coordinate_sum"] for row in cubic_sides) == -3

    M = P**4
    lower_other = M - 2
    expected_lower = {269: ((71, 1), (73748089, 1)),
                      367: ((18141126719, 1),)}[P]
    assert factors(lower_other) == expected_lower
    assert prod(q**a for q, a in factors(lower_other)) == lower_other
    assert all(prime(q) for q, _ in factors(lower_other))

    # At p=269 the two extra c-values are prime basis columns; at p=367
    # the opposite neighbor is prime, so its proper-divisor product is empty.
    lower_beta = beta.copy()
    extra_columns = (71, 73748089) if P == 269 else ()
    for q in extra_columns:
        lower_beta[q] = lower_beta.get(q, 0) + 1
    assert lower_beta.get(P, 0) == 0
    lucas_certificate = None
    if P == 269:
        # The largest other prime exceeds every index in D(P**4), so its
        # ordinary valuation in that product is zero; c(q) has valuation one.
        assert 73748089 > P**3 and 73748089**2 > M
        witness = {"prime": 73748089, "valuation_of_S": 1}
        classification = "H1: the semiprime neighbor has a prime exceeding sqrt(n+1)"
    else:
        assert total_vector[P] == -1 and P**2 < M
        witness = {"prime": P, "valuation_of_S": -1}
        classification = "H2: one neighbor is prime; the only factor of the composite neighbor is 367"
        # An additional compact, integer-only certificate of the opposite
        # neighbor's primality, independent of trial division of that number.
        N, a = lower_other, 7
        fs = factors(N - 1)
        assert fs == ((2, 1), (11, 1), (13, 1), (63430513, 1))
        assert all(prime(q) for q, _ in fs)
        assert prod(q**e for q, e in fs) == N - 1
        assert pow(a, N - 1, N) == 1
        reductions = []
        for q, _ in fs:
            residue = pow(a, (N - 1) // q, N)
            assert gcd(residue - 1, N) == 1
            reductions.append({"q": q, "residue": residue, "gcd": 1})
        lucas_certificate = {"N": N, "N_minus_one_factorization": fs,
                             "base": a, "full_power_residue": 1,
                             "reduced_power_checks": reductions}

    result = {
        "scope": f"One fixed p={P}; no search or general nonvanishing assertion.",
        "p": P,
        "M": M,
        "powers": powers,
        "cubic_neighbor_products": cubic_sides,
        "D_fourth": {
            "ordinary_valuation_vector": dict(sorted(total_vector.items())),
            "prime_c_basis_coordinates": dict(sorted(beta.items())),
            "B_p": beta.get(P, 0), "residual_T": height,
            "fraction": fraction_digest(total_fraction),
        },
        "lower_root": {
            "n": M - 1, "other_neighbor": lower_other,
            "other_factorization": factors(lower_other),
            "B_p_of_S": 0, "T_of_S": height,
            "ordinary_witness": witness,
            "H_class": classification,
            "opposite_primality_lucas_certificate": lucas_certificate,
        },
        "audit": {
            "canonical_fraction_states": canonical_fraction.cache_info().currsize,
            "canonical_vector_states": canonical_vector.cache_info().currsize,
            "literal_fraction_prime_columns_audited": len(audited_prime_columns),
            "contracted_coordinate_states": contracted.cache_info().currsize,
            "source_prime_weight_states": ordinary_prime_weight.cache_info().currsize,
        },
        "not_established": [
            "Any original A277439 counterexample",
            "A universal obstruction for all fourth-power branches",
            "An extension of the original consecutive verification range",
            "A Lean formalization of this fixed-case certificate",
        ],
    }
    destination = Path(__file__).with_name(f"fourth_power_failure_p{P}.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"saved": str(destination), "powers": powers,
                      "cubic_coordinates": [r["coordinate_sum"] for r in cubic_sides],
                      "B_p": beta.get(P, 0), "T": height,
                      "lower_root": result["lower_root"], "audit": result["audit"]}, indent=2))


if __name__ == "__main__":
    main()
