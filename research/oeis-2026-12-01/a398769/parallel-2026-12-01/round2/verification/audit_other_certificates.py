#!/usr/bin/env python3
"""Independently audit the other agents' certificates without importing them."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def power(base: int, exponent: int, modulus: int) -> int:
    assert exponent >= 0 and modulus > 0
    value = 1
    # Left-to-right binary powering, independently of the generation/lifting.
    for digit in bin(exponent)[2:]:
        value = value * value % modulus
        if digit == "1":
            value = value * base % modulus
    return value


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit_central(round_dir: Path) -> dict:
    path = round_dir / "central-nine-certificate.json"
    cert = json.loads(path.read_text())
    modulus, order, bound = 3**36, 3**34, 10**14
    root = cert["least_root"]
    assert cert["precision"] == 36
    assert cert["modulus"] == modulus and cert["order"] == order
    assert cert["analytic_bound_exclusive"] == bound
    assert bound < root < order
    assert power(10, order, modulus) == cert["order_residue"] == 1
    assert power(10, order // 3, modulus) == cert["proper_divisor_order_residue"] != 1
    x = power(10, root, modulus)
    assert (10*x*x + 18*x - 1) % modulus == cert["polynomial_at_root_residue"] == 0
    # Uniqueness follows from the algebraic identity in the human proof;
    # explicitly verify its unit condition for this root.
    assert x % 3 == 1
    assert (10*(1 + x) + 18) % 3 == 2
    assert [entry["j"] for entry in cert["small_checks"]] == list(range(1, 17))
    for entry in cert["small_checks"]:
        j = entry["j"]
        word = int("3" * j + "9" + "3" * j)
        product = 3 ** (2*j + 2)
        assert 3*word == 10**(2*j+1) + 18*10**j - 1
        assert str(word) == entry["N"] and str(product) == entry["P"]
        assert word % product == entry["N_mod_P"] != 0
    # The optional lifting trace is audited too, although completeness uses
    # only the final root and exact order, not this search trace.
    assert [step["precision"] for step in cert["lifts"]] == list(range(3, 37))
    previous_root, previous_period = 0, 1
    for step in cert["lifts"]:
        r = step["precision"]
        period, mod = 3**(r-2), 3**r
        e = step["least_root"]
        assert step["period"] == period and 0 <= e < period
        assert (e - previous_root) % previous_period == 0
        y = power(10, e, mod)
        assert (10*y*y+18*y-1) % mod == 0
        previous_root, previous_period = e, period
    assert previous_root == root
    return {"status": "independently_verified", "root": root,
            "small_words_checked": 16, "lift_trace_steps_checked": 34,
            "certificate_sha256": sha(path),
            "source_sha256": sha(round_dir / "central_nine.py"),
            "proof_sha256": sha(round_dir / "central_nine.md"),
            "analytic_boundary": "Chim Theorem 2.1 specialization reviewed; not Lean-formalized"}


def audit_edges(round_dir: Path) -> dict:
    path = round_dir / "theory/fixed_edge_single_nine.json"
    cert = json.loads(path.read_text())
    cap, precision = 1000, 60
    modulus, order = 3**precision, 3**(precision-2)
    bound = 10**15 * (cap+1)**2
    assert cert["max_offset_from_either_edge"] == cap
    assert cert["precision"] == precision
    assert cert["modulus"] == modulus and cert["period"] == order
    assert cert["analytic_length_cutoff_exclusive"] == bound
    assert power(10, order, modulus) == 1
    assert power(10, order//3, modulus) != 1
    minimum = order
    for label in ("trailing", "leading"):
        roots = cert[label + "_roots"]
        assert len(roots) == cap+1
        for offset, root in enumerate(roots):
            assert bound <= root < order
            value = power(10, root, modulus)
            if label == "trailing":
                assert (value + 18*power(10, offset, modulus) - 1) % modulus == 0
            else:
                coefficient = power(10, offset+1, modulus) + 18
                assert coefficient % 3 == 1
                assert (coefficient*value - 1) % modulus == 0
            minimum = min(minimum, root)
    count = 0
    for length in range(2, precision-2):
        for offset in range(length):
            digits = [3]*length
            digits[offset] = 9
            word = sum(digit*10**i for i, digit in enumerate(digits))
            product = 1
            for digit in digits:
                product *= digit
            assert product == 3**(length+1)
            assert 3*word == 10**length + 18*10**offset - 1
            assert word % product != 0
            count += 1
    assert count == cert["small_lengths"]["number_of_words"] == 1652
    edge = cert["two_edge_roots_at_precision_36"]
    assert edge["modulus"] == 3**36 and edge["period"] == 3**34
    assert 10**15 < edge["trailing"] < 3**34
    assert 10**15 < edge["leading"] < 3**34
    assert (power(10, edge["trailing"], 3**36) + 17) % (3**36) == 0
    assert (28*power(10, edge["leading"], 3**36) - 1) % (3**36) == 0
    return {"status": "independently_verified", "roots_checked": 2*(cap+1),
            "minimum_root": minimum, "small_words_checked": count,
            "certificate_sha256": sha(path),
            "source_sha256": sha(round_dir / "theory/fixed_edge_single_nine.py"),
            "proof_sha256": sha(round_dir / "theory/fixed_edge_single_nine.md"),
            "analytic_boundary": "Bugeaud Theorem 2.3 (Yu) specialization reviewed; not Lean-formalized"}


def audit_central_five(round_dir: Path) -> dict:
    path = round_dir / "central-five-certificate.json"
    cert = json.loads(path.read_text())
    modulus, order, bound = 7**23, 6*7**22, 10**16
    root = cert["least_root"]
    assert cert["precision"] == 23
    assert cert["modulus"] == modulus and cert["order"] == order
    assert cert["analytic_bound_exclusive"] == bound
    assert bound < root < order
    assert power(10, order, modulus) == cert["order_residue"] == 1
    for prime in (2, 3, 7):
        value = power(10, order//prime, modulus)
        assert value == cert["proper_divisor_order_residues"][str(prime)] != 1
    x = power(10, root, modulus)
    assert (70*x*x - 18*x - 25) % modulus == cert["polynomial_at_root_residue"] == 0
    assert x % 7 == 6
    assert [entry["j"] for entry in cert["small_checks"]] == list(range(1, 12))
    for entry in cert["small_checks"]:
        j = entry["j"]
        digits = [7]*(2*j+1)
        digits[0] = digits[j] = 5
        word = sum(digit*10**i for i, digit in enumerate(digits))
        product = 25*7**(2*j-1)
        assert 9*word == 70*10**(2*j)-18*10**j-25
        assert str(word) == entry["N"] and str(product) == entry["P"]
        assert word % product == entry["N_mod_P"] != 0
    assert [step["precision"] for step in cert["lifts"]] == list(range(1, 24))
    previous_root, previous_period = 3, 6
    for step in cert["lifts"]:
        r = step["precision"]
        period, mod = 6*7**(r-1), 7**r
        e = step["least_root"]
        assert step["period"] == period and 0 <= e < period
        assert (e - previous_root) % previous_period == 0
        y = power(10, e, mod)
        assert (70*y*y-18*y-25) % mod == 0
        previous_root, previous_period = e, period
    assert previous_root == root
    return {"status": "independently_verified", "root": root,
            "small_words_checked": 11, "lift_trace_steps_checked": 23,
            "certificate_sha256": sha(path),
            "source_sha256": sha(round_dir / "central_five.py"),
            "proof_sha256": sha(round_dir / "central_five.md"),
            "analytic_boundary": "Chim Theorem 2.1 specialization reviewed; not Lean-formalized"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("other-certificates-audit.json"))
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    result = {"central_nine": audit_central(here.parent),
              "edge_nine": audit_edges(here.parent),
              "central_five": audit_central_five(here.parent),
              "auditor_sha256": sha(Path(__file__)),
              "original_target_proved": False}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
