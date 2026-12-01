#!/usr/bin/env python3
"""Challenge proposed combined valuation budgets inside already searched lengths.

This is a lemma stress test, not a new counterexample-exclusion bound.
All arithmetic is exact; no surviving conjectural budget is called proved.
"""

import argparse
from collections import Counter
import hashlib
from itertools import product
import json
from math import prod
from pathlib import Path


def valuation(n, p):
    assert n > 0
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def describe(n):
    ds = tuple(map(int, str(n)))
    counts = Counter(ds)
    p, s = prod(ds), sum(ds)
    return {
        "N": str(n), "length": len(ds), "counts": {str(d): counts[d] for d in (3, 5, 7, 9)},
        "S": s, "P": str(p), "v3_N": valuation(n, 3), "v5_N": valuation(n, 5),
        "v7_N": valuation(n, 7), "v3_S": valuation(s, 3), "v5_S": valuation(s, 5),
        "v7_S": valuation(s, 7), "product_divides": n % p == 0,
        "canonical_counterexample": len(ds) % 2 == 1 and n % (p*s) == 0,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-length", type=int, default=11)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.max_length < 1 or args.max_length > 11:
        raise SystemExit("This diagnostic intentionally stays within the existing length-11 direct check.")
    variants = {
        "unconditional_actual_valuations": {"formula": "6*v3(N)+9*v7(N)<=S+6*b+3", "tested": 0},
        "required_sevens_and_count_budget": {"formula": "6*v3(N)+9*c<=S+6*b+3", "tested": 0},
        "full_product_five_and_seven_parts": {"formula": "6*v3(N)+9*c<=S+6*b+3", "tested": 0},
        "full_PS_five_and_seven_parts": {"formula": "6*v3(N)+9*c<=S+6*b+3", "tested": 0},
    }
    progress = []

    def record(name, n, gap):
        result = variants[name]
        result["tested"] += 1
        if "maximum_excess" not in result or gap > result["maximum_excess"]:
            result["maximum_excess"] = gap
            result["witness"] = describe(n)

    for length in range(1, args.max_length+1, 2):
        for ds in product((3, 5, 7, 9), repeat=length):
            n = 0
            for digit in ds:
                n = 10*n+digit
            b, c, s = ds.count(5), ds.count(7), sum(ds)
            v3, v5, v7 = valuation(n, 3), valuation(n, 5), valuation(n, 7)
            s5 = valuation(s, 5)
            record("unconditional_actual_valuations", n, 6*v3+9*v7-s-6*b-3)
            if v7 < c or b+s5 > 8 or ((3 in ds or 9 in ds) and s % 9):
                continue
            excess = 6*v3+9*c-s-6*b-3
            record("required_sevens_and_count_budget", n, excess)
            if v5 < b:
                continue
            record("full_product_five_and_seven_parts", n, excess)
            if v5 < b+s5 or v7 < c+valuation(s, 7):
                continue
            record("full_PS_five_and_seven_parts", n, excess)
        row = {"length": length,
               "maximum_excesses": {name: result.get("maximum_excess") for name, result in variants.items()}}
        progress.append(row)
        print(json.dumps(row), flush=True)
    for result in variants.values():
        result["status"] = ("rigorously_refuted_by_displayed_integer"
                            if result.get("maximum_excess", 0) > 0
                            else "finite_diagnostic_only_unproved")
    controls = [describe(n) for n in (3, 7, 9, 735, 739935, 33777, 93933,
                                      79333335333, 357937935933375)]
    report = {
        "purpose": "Challenge valuation lemmas; not extend the established length bound.",
        "maximum_odd_length_tested": args.max_length,
        "variants": variants, "progress": progress, "controls": controls,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "original_target_proved": False,
    }
    destination = args.output or Path(__file__).with_name("valuation-challenges.json")
    destination.write_text(json.dumps(report, indent=2)+"\n")


if __name__ == "__main__":
    main()
