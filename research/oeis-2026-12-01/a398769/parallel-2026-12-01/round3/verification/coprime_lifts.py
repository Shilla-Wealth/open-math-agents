#!/usr/bin/env python3
"""Exact high-valuation examples with coprime sparse exponents.

These intentionally fail the full 7^(L-2) condition. They challenge proposed
gcd-only valuation bounds and are not A398769 counterexamples.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path


def parameters(n: int) -> tuple[int, int]:
    return 84*n*n+1, 42*n*n+42*n+81


def residue(n: int, precision: int) -> int:
    length, position = parameters(n)
    modulus = 7**precision
    return (7*pow(10, length, modulus) - 18*pow(10, position, modulus)-25) % modulus


def crt(residues: list[int], moduli: list[int]) -> int:
    modulus = 1
    for m in moduli:
        modulus *= m
    return sum(r*(modulus//m)*pow(modulus//m, -1, m)
               for r, m in zip(residues, moduli)) % modulus


def build(max_precision: int) -> dict:
    assert max_precision >= 3
    assert all(743 % divisor for divisor in range(2, isqrt(743)+1))
    table = [(length, position) for length in (1, 3, 5)
             for position in range(42)
             if (7*pow(10, length, 49)-18*pow(10, position, 49)-25) % 49 == 0]
    assert table == [(1, 39), (3, 3), (5, 15)]
    assert (10**6-1)//7 % 7 == 1
    assert all(residue(n, 3)//49 == 4*n*(n+1) % 7 for n in range(7))
    # Diagnostic cross-check of the general lifting identity proved in the
    # accompanying note. This finite test is not its proof.
    lift_checks = 0
    for t in range(1, 7):
        modulus = 7**(t+3)
        for n in range(49):
            for digit in range(7):
                difference = residue(n+digit*7**t, t+3)-residue(n, t+3)
                assert (difference-4*(2*n+1)*digit*7**(t+2)) % modulus == 0
                lift_checks += 1
    root, period = 0, 7
    examples = []
    for precision in range(3, max_precision+1):
        assert root % 7 == 0 and 0 <= root < period
        assert period == 7**(precision-2)
        assert residue(root, precision) == 0
        bad_lifts = [digit for digit in range(7)
                     if residue(root+digit*period, precision+1) == 0]
        assert len(bad_lifts) == 1
        bad_seven = bad_lifts[0]
        bad_five = (1-root)*pow(period, -1, 5) % 5
        bad_743 = (60-root)*pow(period, -1, 743) % 743
        chosen = [1 if bad == 0 else 0 for bad in (bad_seven, bad_five, bad_743)]
        coefficient = crt(chosen, [7, 5, 743])
        n = root+period*coefficient
        while n < 17:
            n += period*7*5*743
        length, position = parameters(n)
        assert length % 2 == 1 and 0 < position < length
        assert position % 6 == 3 and position > 10000 and length-position > 10000
        assert gcd(length, position) == 1
        assert residue(n, precision) == 0 and residue(n, precision+1) != 0
        assert precision < length-2
        examples.append({"precision": precision, "root_mod_period": root,
                         "period": period, "n": n, "L": length, "j": position,
                         "gcd": 1, "actual_v7_F": precision,
                         "next_precision_residue": residue(n, precision+1),
                         "required_v7_F": length-2,
                         "canonical_counterexample": False})
        root += bad_seven*period
        period *= 7
    return {"status": "exact_diagnostic_examples; all fail original required precision",
            "unrestricted_mod49_classes": table,
            "lifting_identity_finite_cross_checks": lift_checks,
            "general_lifting_identity_proved_in": "coprime_lifts.md",
            "examples": examples,
            "original_target_proved": False,
            "counterexample_found": False}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-precision", type=int, default=40)
    parser.add_argument("--output", type=Path, default=Path("coprime-lifts.json"))
    args = parser.parse_args()
    result = build(args.max_precision)
    result["generator_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"examples": len(result["examples"]),
                      "maximum_certified_valuation": args.max_precision,
                      "last_example": result["examples"][-1],
                      "counterexample_found": False}, indent=2))


if __name__ == "__main__":
    main()
