#!/usr/bin/env python3
"""Fixed exact checks for PRIME_BASIS_SQUARE.md; no interval scan."""

from fractions import Fraction
from pathlib import Path
import json

from verify_composite_reconstruction import (
    factors, proper, prime, c_vector, c_fraction, normal_form,
    sum_vectors, fraction_vector,
)
from prime_basis_own_coordinate import coordinate


def full_coordinate(indices, p):
    vector = sum_vectors(indices)
    exact = Fraction(1)
    for d in indices:
        exact *= c_fraction(d)
    assert fraction_vector(vector) == exact
    t, beta = normal_form(vector)
    reconstruction = Fraction(2) ** t
    for q, e in beta.items():
        reconstruction *= c_fraction(q) ** e
    assert reconstruction == exact
    return beta.get(p, 0), exact


def main():
    square_rows = []
    # Three first-step prime cuts, a later prime cut at 1009, and two
    # non-dyadic boundaries. All parameters are declared, not scanned.
    for p in (3, 5, 7, 11, 31, 127):
        b, source = coordinate(p)
        Q = (p + 1) // 2
        chain = []
        delta = 0
        if Q & (Q - 1) == 0:
            s = Q.bit_length() - 1
            chain = [2 ** j * (p - 1) + 1 for j in range(1, s + 1)]
            delta = int(all(not prime(x) for x in chain))
            upper_expected = delta * (-1) ** s
        else:
            upper_expected = 0
        side_rows = []
        for R in (p * p - 1, p * p + 1):
            children = proper(R)
            direct = sum(b(d) for d in children)
            exact, _ = full_coordinate(children, p)
            assert exact == direct
            expected = 0 if R == p * p - 1 else upper_expected
            assert direct == expected
            assert all(b(d) == 0 for d in children
                       if R == p * p - 1 or 2 * d != R)
            side_rows.append({"R": R, "proper_divisors": children,
                              "nonzero_children": {d: b(d) for d in children if b(d)},
                              "coordinate": direct})
        exact, rational = full_coordinate((p * p,), p)
        assert exact == b(p * p) == 2 - upper_expected
        assert exact in (1, 2)
        cube, _ = full_coordinate((p, p * p), p)
        assert cube == 1 + exact
        square_rows.append({"p": p, "candidate_chain": chain,
                            "chain_prime_nodes": [x for x in chain if prime(x)],
                            "sides": side_rows, "square_coefficient": exact,
                            "cube_D_coefficient": cube,
                            "square_fraction_bits": [rational.numerator.bit_length(),
                                                     rational.denominator.bit_length()]})
    original_rows = []
    cases = [(26, 3, "cube"), (124, 5, "cube"), (342, 7, "cube"),
             (1330, 11, "cube"), (1332, 11, "cube"),
             (74, 5, "repeated_largest"), (76, 5, "repeated_largest"),
             (146, 7, "repeated_largest"), (246, 7, "repeated_largest"),
             (362, 11, "repeated_largest"), (364, 11, "repeated_largest")]
    for n, p, kind in cases:
        if kind == "cube":
            selected = p ** 3
        else:
            selected = next(m for m in (n - 1, n + 1)
                            if m % (p * p) == 0 and prime(m // (p * p))
                            and m // (p * p) < p)
        assert selected in (n - 1, n + 1)
        other = 2 * n - selected
        assert sum(e for _, e in factors(other)) <= 2
        assert other % p != 0
        children = proper(n - 1) + proper(n + 1)
        b, source = coordinate(p)
        got = sum(b(d) for d in children)
        exact, rational = full_coordinate(children, p)
        assert got == exact > 0 and rational != 1
        opposite = sum(b(d) for d in proper(other))
        assert opposite == 0
        original_rows.append({"n": n, "p": p, "family": kind,
                              "selected_neighbor": selected,
                              "other_neighbor": other,
                              "other_factorization": factors(other),
                              "other_children": proper(other),
                              "basis_coordinate": exact,
                              "ordinary_p_valuation": sum_vectors(children).get(p, 0),
                              "S_fraction": [str(rational.numerator), str(rational.denominator)],
                              "H2": all(q * q < n + 1 for m in (n - 1, n + 1)
                                        if not prime(m) for q, _ in factors(m))})
    result = {"scope": "Six declared square boundaries and eleven declared original roots; exact rational reconstruction and complete integral-basis reduction; no interval scan.",
              "squares": square_rows, "original_roots": original_rows}
    output = Path(__file__).with_name("prime_basis_square_checks.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"squares": [(r["p"], r["square_coefficient"]) for r in square_rows],
                      "original_roots": [(r["n"], r["p"], r["basis_coordinate"], r["H2"])
                                         for r in original_rows]}, indent=2))


if __name__ == "__main__":
    main()
