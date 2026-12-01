"""Direct rational verification of the finite part of the 20p families.

This does not import a kernel evaluator or the originating family probe.
The infinite family statement needs the separate written argument.
"""

from fractions import Fraction
from math import prod
from pathlib import Path
import json


def main():
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    offsets = [-16, -14, 14, 16]
    bound = 20 * max(primes) + max(offsets)
    proper = [[] for _ in range(bound + 2)]
    for d in range(2, (bound + 1) // 2 + 1):
        for m in range(2 * d, bound + 2, d):
            proper[m].append(d)
    values = [Fraction(0), Fraction(1)]
    for n in range(2, bound + 1):
        denominator = prod(values[d] for d in proper[n - 1])
        denominator *= prod(values[d] for d in proper[n + 1])
        values.append(Fraction(n) / denominator)
    rows = []
    for p in primes:
        for offset in offsets:
            n = 20 * p + offset
            value = values[n]
            assert value.denominator > 1
            witness = next(q for q in range(2, n + 1) if value.denominator % q == 0)
            # The least nontrivial denominator divisor is automatically prime.
            denominator = value.denominator
            exponent = 0
            while denominator % witness == 0:
                exponent -= 1
                denominator //= witness
            assert value.numerator % witness != 0
            rows.append({
                "parameter_prime": p, "offset": offset, "n": n,
                "denominator_prime": witness, "valuation": exponent,
                "numerator": str(value.numerator),
                "denominator": str(value.denominator),
            })
    result = {
        "status": "Independent exact Fraction check of the finite small-prime cases only",
        "method": "canonical rational recurrence, without universal kernel imports",
        "largest_original_index": bound,
        "checked_cases": len(rows),
        "all_nonintegral": True,
        "rows": rows,
        "failures": [],
    }
    Path(__file__).with_name("family20_independent_checks.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps({k: v for k, v in result.items() if k != "rows"}, indent=2))


if __name__ == "__main__":
    main()
