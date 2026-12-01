#!/usr/bin/env python3
"""Fixed exact checks for the reviewed squareclass operator/source claims."""

from fractions import Fraction
from pathlib import Path
import json

from verify_composite_reconstruction import proper, c_fraction, sum_vectors, factors


def product_sources(m):
    v = 1
    for d in proper(m):
        v *= d
    return v


def main():
    T = (3, 5, 7, 15)
    assert all(set(proper(d)).issubset(T) for d in T)
    product = Fraction(1)
    for d in T:
        product *= c_fraction(d)
    assert product == Fraction(225, 1024) == Fraction(15, 32) ** 2
    f = lambda m: int(m == 3)
    Pf = lambda m: sum(f(d) for d in proper(m)) % 2
    Lf = lambda m: (f(m - 1) + f(m + 1)) % 2
    PLf6 = sum(Lf(d) for d in proper(6)) % 2
    LPf6 = (Pf(5) + Pf(7)) % 2
    assert (PLf6, LPf6) == (1, 0)
    L = 5
    n = L * (2 * L - 3) ** 2 - 1
    assert n == 244 and n - 1 == (L - 2) * (2 * L - 1) ** 2
    assert product_sources(n - 1) == 3 ** 10
    assert product_sources(n + 1) == 245 ** 2
    vector = sum_vectors(proper(n - 1) + proper(n + 1))
    squareclass = sorted(p for p, e in vector.items() if e % 2)
    assert squareclass == [2, 3, 11, 13, 17, 41]
    source_classes = [[p for p, e in factors(m) if e % 2] for m in (n - 1, n, n + 1)]
    assert source_classes == [[3], [61], [5]]
    result = {"scope": "One divisor-closed square, one noncommutation witness, and the already saved L5 twin-square source example; no new parameters.",
              "T": T, "T_product": [str(product.numerator), str(product.denominator)],
              "PLf6_LPf6": [PLf6, LPf6],
              "twin_square_root": n,
              "ordinary_source_products": [str(product_sources(n - 1)), str(product_sources(n + 1))],
              "S_squareclass": squareclass, "source_squareclasses": source_classes}
    path = Path(__file__).with_name("squareclass_identities_review_checks.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
