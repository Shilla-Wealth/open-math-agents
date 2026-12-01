"""Exact finite audits of the weighted kernel theorem; no A277439 claim."""

from fractions import Fraction
from functools import cache
from pathlib import Path
import json
import random


def data(limit):
    divisors = [[] for _ in range(limit + 1)]
    for d in range(1, limit + 1):
        for n in range(d, limit + 1, d):
            divisors[n].append(d)
    omega = [0] * (limit + 1)
    squarefree = [True] * (limit + 1)
    for n in range(2, limit + 1):
        p = divisors[n][1]
        omega[n] = omega[n // p] + 1
        squarefree[n] = squarefree[n // p] and (n // p) % p != 0
    return divisors, omega, squarefree


def main():
    limit = 1000
    divisors, omega, squarefree = data(limit)
    polys = [{} for _ in range(limit + 1)]
    counts = [0] * (limit + 1)
    for a in range(1, limit + 1):
        out = {0: 1}
        for q in divisors[a][1:]:
            for b, value in polys[a // q].items():
                for target in (q * b - 1, q * b + 1):
                    out[target] = out.get(target, 0) - value
                    if not out[target]:
                        del out[target]
        polys[a] = out
        counts[a] = 1 if a == 1 else sum(
            counts[a // q] for q in divisors[a][1:] if squarefree[q]
        )
        assert counts[a] > 0
        assert sum(out.values()) == (-1) ** omega[a] * counts[a]
        assert all(abs(b) < a for b in out)
        assert all(out.get(-b, 0) == value for b, value in out.items())

    @cache
    def centered(a, b):
        if abs(b) >= a:
            return 0
        result = int(b == 0)
        for q in divisors[a][1:]:
            for eps in (-1, 1):
                if (b - eps) % q == 0:
                    result -= centered(a // q, (b - eps) // q)
        return result

    coefficient_checks = 0
    for a in range(1, 101):
        for b in range(-a, a + 1):
            assert centered(a, b) == polys[a].get(b, 0)
            coefficient_checks += 1

    evaluation_checks = 0
    for a in range(1, 151):
        for z in (Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)):
            value = sum((v * z**b for b, v in polys[a].items()), Fraction())
            assert (-1) ** omega[a] * value >= counts[a]
            evaluation_checks += 1

    rng = random.Random(277439)
    weighted_checks = inverse_entry_checks = rank_one_checks = 0
    for a in range(1, 301):
        ds = divisors[a]
        length = len(ds)
        for trial in range(4):
            weights = {d: 2 if trial == 0 else rng.randint(2, 12) for d in ds}

            def solve(ws):
                result = {}
                for d in reversed(ds):
                    result[d] = 1 - ws[d] * sum(
                        result[e] for e in ds if e > d and e % d == 0
                    )
                return result

            values = solve(weights)
            assert (-1) ** omega[a] * values[1] >= counts[a]
            weighted_checks += 1
            # Invert M by integer back-substitution, independently of the
            # squarefree-chain expansion used in the written proof.
            inverse = [[0] * length for _ in ds]
            for j in range(length):
                for i in range(length - 1, -1, -1):
                    inverse[i][j] = int(i == j) - weights[ds[i]] * sum(
                        inverse[k][j] for k in range(i + 1, length)
                        if ds[k] % ds[i] == 0
                    )
            assert sum(inverse[0]) == values[1]
            for i, d in enumerate(ds):
                for j, e in enumerate(ds):
                    if e % d == 0:
                        assert (-1) ** omega[e // d] * inverse[i][j] > 0
                    else:
                        assert inverse[i][j] == 0
                    inverse_entry_checks += 1
            for j, d in enumerate(ds):
                changed = dict(weights)
                changed[d] += 3
                new = solve(changed)
                bq = sum(values[e] for e in ds if e > d and e % d == 0)
                assert new[1] - values[1] == -3 * inverse[0][j] * bq
                assert (-1) ** omega[a] * (new[1] - values[1]) >= 0
                rank_one_checks += 1

    negative_example = sum(v * (-1 if b % 2 else 1) for b, v in polys[96].items())
    assert negative_example == -1
    result = {
        "status": "Finite exact checks of a written kernel theorem; original conjecture unsolved",
        "total_coefficient_sum_and_support_bound": limit,
        "centered_coefficient_comparisons": coefficient_checks,
        "positive_rational_polynomial_evaluations": evaluation_checks,
        "weighted_divisor_systems": weighted_checks,
        "inverse_entry_sign_checks": inverse_entry_checks,
        "exact_single_weight_updates": rank_one_checks,
        "negative_argument_example": {"a": 96, "z": -1, "value": negative_example},
        "failures": [],
    }
    Path(__file__).with_name("kernel_polynomial_checks.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
