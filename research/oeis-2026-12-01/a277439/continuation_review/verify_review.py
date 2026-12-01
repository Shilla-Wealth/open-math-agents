#!/usr/bin/env python3
"""Coordinator's independent fixed checks for the current continuation.

The decisive band failure is rebuilt from literal canonical fractions,
with divisor enumeration separate from the reviewed kernel evaluator.
Five declared H2-pair heights are cross-checked using the coordinator's
pre-existing scalar implementation. No original-input interval is scanned.
"""

from fractions import Fraction
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json


@cache
def proper(m):
    return tuple(d for d in range(2, m) if m % d == 0)


@cache
def c(n):
    if n == 1:
        return Fraction(1)
    return Fraction(n) / (D(n - 1) * D(n + 1))


@cache
def D(m):
    result = Fraction(1)
    for d in proper(m):
        result *= c(d)
    return result


def valuation(x, p):
    def order(a):
        exponent = 0
        while a % p == 0:
            a //= p
            exponent += 1
        return exponent
    return order(x.numerator) - order(x.denominator)


def main():
    n, p = 568, 31
    children = sorted(proper(n - 1) + proper(n + 1))
    assert children == [3, 7, 9, 21, 27, 63, 81, 189]
    assert proper(569) == ()
    assert 567 == 3 ** 4 * 7 and 7 ** 2 < 569
    assert max(children) < 7 * p and n + 1 < p ** 2
    rows = [{"d": d, "c": str(c(d)), "valuation_31": valuation(c(d), p)}
            for d in children]
    assert [(r["d"], r["valuation_31"]) for r in rows if r["valuation_31"]] == [(63, -1), (189, 1)]
    product = D(n - 1) * D(n + 1)
    assert product == Fraction(223090659596439693513, 11032761073664000000)
    assert product != 1 and valuation(product, p) == 0

    path = Path(__file__).resolve().parents[1] / "prime_power_residual_track/probe.py"
    spec = spec_from_file_location("coordinator_scalar", path)
    scalar = module_from_spec(spec)
    spec.loader.exec_module(scalar)
    assert scalar.term_residual(3 ** 9) == 10
    assert scalar.product_residual(19682) == -234
    assert scalar.product_residual(19684) == 233
    h2_rows = []
    for k, left, right in [(27, 167, -131), (99, 986, -253),
                           (711, 13108, -8875), (723, 7784, -5068),
                           (19683, 1088356, -408370)]:
        root = 2 * k ** 2 - 1
        assert (k + 1) ** 2 < root + 1
        assert scalar.product_residual(root - 1) == left
        assert scalar.product_residual(root + 1) == right
        h2_rows.append({"k": k, "n": root, "U_lower": left,
                        "U_upper": right, "T_S": left + right})
    report = {"scope": "Fixed proof-boundary certificates, not a range scan",
              "n568": {"n": n, "p": p, "children": rows, "S": str(product)},
              "scalar_odd_sign_failure": {"n": 19683, "T_c": 10, "T_S": -1},
              "five_H2_crosschecks": h2_rows}
    Path(__file__).with_name("coordinating_checks.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
