#!/usr/bin/env python3
"""Exact certificates for the fixed-edge, single-9 subcase of A398769.

This script supplies the finite arithmetic portion of fixed_edge_single_nine.md.
The unbounded length cutoff uses Yu's published theorem and is NOT inferred
from this computation.  No floating-point arithmetic is used here.

Generate and independently check the default certificate:
    python fixed_edge_single_nine.py --output fixed_edge_single_nine.json

Check an existing certificate without performing the lifting search:
    python fixed_edge_single_nine.py --verify fixed_edge_single_nine.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def binary_modpow(base: int, exponent: int, modulus: int) -> int:
    """Independent square-and-multiply checker; generation uses built-in pow."""
    assert exponent >= 0 and modulus > 0
    result = 1 % modulus
    base %= modulus
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent >>= 1
    return result


def lift_root(a: int, b: int, precision: int) -> int:
    """Find the unique e modulo 3^(precision-2) with a*10^e+b=0 mod 3^precision.

    The caller supplies a == 1 and b == -1 modulo 9.  Exact order of 10
    modulo 3^r is 3^(r-2), so each step has precisely one lift.  We check
    uniqueness rather than assume it during generation.
    """
    assert precision >= 2 and a % 9 == 1 and b % 9 == 8
    root, period = 0, 1
    for r in range(3, precision + 1):
        modulus = 3**r
        lifts = [
            root + t * period
            for t in range(3)
            if (a * pow(10, root + t * period, modulus) + b) % modulus == 0
        ]
        assert len(lifts) == 1, (a, b, r, lifts)
        root = lifts[0]
        period *= 3
    return root


def small_length_check(precision: int) -> dict[str, Any]:
    """Check every placement, not only the fixed-edge positions, at small length."""
    checked = 0
    last_length = precision - 3
    for length in range(2, last_length + 1):
        product = 3 ** (length + 1)
        required_power = 3 ** (length + 2)
        for position in range(length):
            # F = 3*N, where position is counted from the units digit.
            f = 10**length + 18 * 10**position - 1
            n = f // 3
            digits = "3" * (length - position - 1) + "9" + "3" * position
            assert f % 3 == 0 and n == int(digits)
            assert (f % required_power == 0) == (n % product == 0)
            assert f % required_power != 0, (length, position, n)
            checked += 1
    # The sole single-digit member is 9; its product divides it, but P*S does not.
    assert 9 % (9 * 9) != 0
    return {
        "first_length": 2,
        "last_length": last_length,
        "all_positions": True,
        "number_of_words": checked,
        "product_divisibility_hits": [],
        "single_digit_nine_fails_product_times_sum": True,
    }


def generate(max_offset: int, precision: int) -> dict[str, Any]:
    assert max_offset >= 0 and precision >= 4
    modulus = 3**precision
    period = 3 ** (precision - 2)
    cutoff = 10**15 * (max_offset + 1) ** 2
    trailing = [
        lift_root(1, 18 * pow(10, j, modulus) - 1, precision)
        for j in range(max_offset + 1)
    ]
    leading = [
        lift_root(pow(10, r + 1, modulus) + 18, -1, precision)
        for r in range(max_offset + 1)
    ]
    cert = {
        "status": "finite arithmetic certificate; Yu cutoff is proved separately",
        "max_offset_from_either_edge": max_offset,
        "precision": precision,
        "modulus": modulus,
        "period": period,
        "analytic_length_cutoff_exclusive": cutoff,
        "trailing_root_meaning": "entry j solves 10^e+18*10^j-1=0 mod modulus; e=m",
        "leading_root_meaning": "entry r solves (10^(r+1)+18)*10^e-1=0 mod modulus; e=m-r-1",
        "trailing_roots": trailing,
        "leading_roots": leading,
        "small_lengths": small_length_check(precision),
        "two_edge_roots_at_precision_36": {
            "modulus": 3**36,
            "period": 3**34,
            "trailing": lift_root(1, 17, 36),
            "leading": lift_root(28, -1, 36),
        },
    }
    verify(cert)
    return cert


def verify(cert: dict[str, Any]) -> dict[str, Any]:
    """Check roots and order using a separate modular exponentiation routine."""
    k = cert["max_offset_from_either_edge"]
    r = cert["precision"]
    modulus, period = 3**r, 3 ** (r - 2)
    cutoff = 10**15 * (k + 1) ** 2
    assert cert["modulus"] == modulus
    assert cert["period"] == period
    assert cert["analytic_length_cutoff_exclusive"] == cutoff
    assert 0 < cutoff < period
    # Since period is a power of 3, these two checks certify the exact order.
    assert binary_modpow(10, period, modulus) == 1
    assert binary_modpow(10, period // 3, modulus) != 1
    records = []
    for family in ("trailing", "leading"):
        roots = cert[family + "_roots"]
        assert len(roots) == k + 1
        for offset, root in enumerate(roots):
            assert cutoff <= root < period, (family, offset, root, cutoff)
            if family == "trailing":
                a, b = 1, 18 * binary_modpow(10, offset, modulus) - 1
            else:
                a, b = binary_modpow(10, offset + 1, modulus) + 18, -1
            assert (a * binary_modpow(10, root, modulus) + b) % modulus == 0
            records.append((root, family, offset))
    assert cert["small_lengths"] == small_length_check(r)
    edge = cert["two_edge_roots_at_precision_36"]
    assert edge["modulus"] == 3**36 and edge["period"] == 3**34
    assert binary_modpow(10, edge["period"], edge["modulus"]) == 1
    assert binary_modpow(10, edge["period"] // 3, edge["modulus"]) != 1
    assert 10**15 < edge["trailing"] < edge["period"]
    assert 10**15 < edge["leading"] < edge["period"]
    assert (binary_modpow(10, edge["trailing"], edge["modulus"]) + 17) % edge["modulus"] == 0
    assert (28 * binary_modpow(10, edge["leading"], edge["modulus"]) - 1) % edge["modulus"] == 0
    minimum, family, offset = min(records)
    return {
        "verified": True,
        "certificate_roots_checked": len(records),
        "minimum_root": minimum,
        "minimum_root_family": family,
        "minimum_root_offset_from_edge": offset,
        "analytic_length_cutoff_exclusive": cutoff,
        "modulus": modulus,
        "period": period,
        "small_lengths": cert["small_lengths"],
        "note": "This checks exact arithmetic only; see the accompanying proof for the external Yu theorem.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-offset", type=int, default=1000)
    parser.add_argument("--precision", type=int, default=60)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        cert = json.loads(args.verify.read_text())
    else:
        cert = generate(args.max_offset, args.precision)
        if args.output:
            args.output.write_text(json.dumps(cert, indent=2) + "\n")
    print(json.dumps(verify(cert), indent=2))


if __name__ == "__main__":
    main()
