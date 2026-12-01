#!/usr/bin/env python3
"""Independent fixed-case audit of the odd-parent and seven-band notes."""

from fractions import Fraction
from pathlib import Path
import json

from verify_composite_reconstruction import (
    factors, proper, c_vector, c_fraction, normal_form,
    sum_vectors, fraction_vector,
)


def height(indices):
    vec = sum_vectors(indices)
    exact = Fraction(1)
    for d in indices:
        exact *= c_fraction(d)
    assert exact == fraction_vector(vec)
    t, beta = normal_form(vec)
    rebuilt = Fraction(2) ** t
    for p, e in beta.items():
        rebuilt *= c_fraction(p) ** e
    assert rebuilt == exact
    return t, exact


def main():
    terms = {}
    for n, expected in [(9, -2), (723, 24), (2170, -3), (165, -23), (330, 10)]:
        t, f = height((n,))
        assert t == expected
        terms[n] = {"height": t, "fraction": [str(f.numerator), str(f.denominator)]}
    source = normal_form(dict(factors(2170)))[0]
    U2169 = height(proper(2169))[0]
    U2171 = height(proper(2171))[0]
    assert (source, U2169, U2171) == (19, 22, 0)
    pair_height, pair_fraction = height((165, 330))
    assert pair_height == -13
    assert pair_fraction == Fraction(200301624539283456, 2079233)
    assert height(proper(330))[0] == -6
    embeddings = []
    for L, children in [(4340, (2170,)), (330, (165, 330))]:
        n = L * (2 * L - 3) ** 2 - 1
        assert n - 1 == (L - 2) * (2 * L - 1) ** 2
        assert all(L % d == 0 and 1 < d < n + 1 for d in children)
        assert (2 * L - 3) ** 2 < n + 1
        assert (2 * L - 1) ** 2 < n - 1
        pieces = {x: dict(factors(x)) for x in (L, 2 * L - 3, L - 2, 2 * L - 1)}
        assert all(p * p < n + 1 for f in pieces.values() for p in f)
        embeddings.append({"L": L, "n": n, "children": children,
                           "factor_pieces": pieces, "parent_c_values_computed": False})
    inequalities = [
        (Fraction(11**2, 2*11-1) + 2, 11),
        (Fraction(3*11**2, 4*11-3) + 2, 11),
        (Fraction(5*11**2, 4*11-3) + 2, 2*11-1),
        (Fraction(15*11**2, 6*11-3) + 4, 4*11-3),
        (Fraction(6*11**2, 6*11-3) + 2, 4*11-2),
        (Fraction(6*11**2, 2*11-1) + 2, 4*11-2),
    ]
    assert all(a < b for a, b in inequalities)
    band = []
    for n, p in [(64, 11), (350, 19), (568, 31)]:
        selected = proper(n - 1) + proper(n + 1)
        product = Fraction(1)
        by_child = {}
        for d in selected:
            product *= c_fraction(d)
            e = c_vector(d).get(p, 0)
            if e:
                by_child[d] = e
        assert product == fraction_vector(sum_vectors(selected))
        if (n, p) == (64, 11):
            assert by_child == {21: -1}
        elif (n, p) == (350, 19):
            assert by_child == {39: -1, 117: 1}
        else:
            assert by_child == {63: -1, 189: 1}
            assert product == Fraction(223090659596439693513, 11032761073664000000)
        band.append({"n": n, "p": p, "nonzero_children": by_child,
                     "coordinate": sum(by_child.values()),
                     "S_fraction": [str(product.numerator), str(product.denominator)]})
    result = {"scope": "Five prescribed local terms, two factorization-only parent embeddings, six exact endpoint inequalities, and three prescribed band roots; no scan.",
              "local_terms": terms,
              "source_and_neighbors_2170": [source, U2169, U2171],
              "pair_165_330": {"height": pair_height,
                                "fraction": [str(pair_fraction.numerator), str(pair_fraction.denominator)]},
              "embeddings": embeddings,
              "inequalities_at_11": [[str(a), b] for a, b in inequalities],
              "seven_band_cases": band}
    path = Path(__file__).with_name("adjacent_tracks_review_checks.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"local_heights": {n: r["height"] for n, r in terms.items()},
                      "embeddings": [(r["L"], r["n"]) for r in embeddings],
                      "band_coordinates": [(r["n"], r["coordinate"]) for r in band]}, indent=2))


if __name__ == "__main__":
    main()
