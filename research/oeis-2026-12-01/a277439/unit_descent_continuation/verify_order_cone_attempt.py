"""Three fixed exact normal-form counterchecks; no finite cone search."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from pathlib import Path
import json

from verify_all_band import c, factor, proper


def add(target, vector, scale=1):
    for p, value in vector.items():
        target[p] = target.get(p, 0) + scale * value
        if not target[p]:
            del target[p]


@cache
def canonical_vector(n):
    result = factor(n)
    for d in proper(n - 1) + proper(n + 1):
        add(result, canonical_vector(d), -1)
    return result


def normal_form(vector):
    rest = dict(vector)
    beta = {}
    while any(p > 2 for p in rest):
        p = max(p for p in rest if p > 2)
        coefficient = rest[p]
        assert canonical_vector(p).get(p, 0) == 1
        beta[p] = coefficient
        add(rest, canonical_vector(p), -coefficient)
    return rest.get(2, 0), dict(sorted(beta.items()))


def main():
    cases = [
        ("S(28)", proper(27) + proper(29), -2, 3),
        ("S(25440)", proper(25439) + proper(25441), -137, -114),
        ("D(1455)", proper(1455), 0, -3),
    ]
    rows = []
    for name, children, expected_t, expected_beta3 in cases:
        value = Fraction(1)
        vector = {}
        for d in children:
            value *= c(d)
            add(vector, canonical_vector(d))
        t, beta = normal_form(vector)
        assert t == expected_t
        assert min(beta) == 3 and beta[3] == expected_beta3
        rebuilt = Fraction(2) ** t
        rebuilt_vector = {2: t} if t else {}
        for p, coefficient in beta.items():
            rebuilt *= c(p) ** coefficient
            add(rebuilt_vector, canonical_vector(p), coefficient)
        assert rebuilt == value
        assert rebuilt_vector == vector
        assert value != 1
        rows.append({
            "name": name, "children": sorted(children), "T": t, "beta": beta,
            "canonical_vector": dict(sorted(vector.items())),
            "fraction": f"{value.numerator}/{value.denominator}",
            "exact_fraction_reconstruction": True,
        })
    result = {
        "status": "Exact counterexample to the proposed smallest-prime-basis lexicographic sign rule",
        "original_conjecture_counterexample": False,
        "finite_divisor_monotone_certificate_refuted": False,
        "cases": rows,
        "failures": [],
    }
    Path(__file__).with_name("order_cone_attempt_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cases": [{"name": row["name"], "T": row["T"], "beta3": row["beta"][3]} for row in rows], "failures": []}, indent=2))


if __name__ == "__main__":
    main()
