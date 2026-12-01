#!/usr/bin/env python3
"""Independent exact checker for sparse_edge_certificates.py output.

No generator import, discrete logarithm routine, modular inverse, or Python
three-argument pow is used. The analytic cutoff remains the separately cited
human proof; this program verifies only its finite arithmetic consequence.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def mod_power(base: int, exponent: int, modulus: int) -> int:
    assert exponent >= 0 and modulus > 0
    result = 1
    base %= modulus
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent >>= 1
    return result % modulus


def residue(length: int, position: int, precision: int) -> int:
    modulus = 7**precision
    return (7 * mod_power(10, length, modulus)
            - 18 * mod_power(10, position, modulus) - 25) % modulus


def check(path: Path) -> dict:
    data = json.loads(path.read_text())
    cap = data["max_offset"]
    bound = 10**14 * (cap + 1)**2
    precision = data["precision"]
    modulus = 7**precision
    period = 6 * 7**(precision - 1)
    assert cap >= 3 and precision >= 2
    assert data["analytic_length_bound_exclusive"] == bound
    assert data["modulus"] == modulus and data["order"] == period
    assert period > bound
    assert mod_power(10, period, modulus) == 1
    for prime in (2, 3, 7):
        power = mod_power(10, period // prime, modulus)
        assert power != 1
        assert power == data["order_proper_divisor_checks"][str(prime)]

    expected = {("position", j) for j in range(3, cap + 1, 6)}
    expected |= {("gap", d) for d in range(2, cap + 1, 2)}
    actual = [(record["family"], record["offset"]) for record in data["records"]]
    assert len(actual) == len(set(actual))
    assert set(actual) == expected
    assert len(actual) == data["family_count"]

    counts = {}
    direct_checks = 0
    greatest_valuation = 0
    for record in data["records"]:
        family, offset = record["family"], record["offset"]
        threshold = precision + (3 if family == "position" else 2)
        # Independent enumeration of the lengths not covered by the common
        # congruence; parameter coverage is checked above, not assumed.
        for length in range(3, threshold, 2):
            position = offset if family == "position" else length - offset
            if 0 < position < length and position % 6 == 3:
                assert residue(length, position, length - 2) != 0
                direct_checks += 1

        reason = record["exclusion"]
        counts[reason] = counts.get(reason, 0) + 1
        if reason == "constant_divisible_by_49":
            assert family == "position"
            assert (18 * mod_power(10, offset, 49) + 25) % 49 == 0
            continue

        exponent = record["least_exponent"]
        assert 0 <= exponent < period
        length = exponent if family == "position" else exponent + offset
        position = offset if family == "position" else exponent
        assert length == record["candidate_length"]
        assert position == record["candidate_position"]
        assert record["target"] == mod_power(10, exponent, modulus)
        # Cross multiplication verifies the actual original equation. It does
        # not trust division/inversion used by the certificate generator.
        root_precision = precision + (1 if family == "position" else 0)
        assert residue(length, position, root_precision) == 0
        valid = (length >= threshold and length % 2 == 1 and
                 0 < position < length and position % 6 == 3)
        if reason == "candidate_at_or_above_analytic_bound":
            assert length >= bound
        elif reason == "candidate_outside_parameter_domain":
            assert length < bound and not valid
        elif reason == "fails_higher_required_precision":
            assert length < bound and valid
            failed = record["failure_precision"]
            assert precision < failed <= length - 2
            value = residue(length, position, failed)
            assert value == record["residue"] and value != 0
            assert residue(length, position, failed - 1) == 0
            assert record["valuation"] == failed - 1
            greatest_valuation = max(greatest_valuation, failed - 1)
        else:
            raise AssertionError(f"Unknown exclusion reason: {reason}")

    assert direct_checks == data["small_pair_checks"]
    assert counts == data["exclusion_counts"]
    return {
        "status": "independently_verified_exact_arithmetic",
        "certificate_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "max_offset": cap,
        "family_count": len(actual),
        "small_pair_checks": direct_checks,
        "greatest_candidate_valuation": greatest_valuation,
        "exclusion_counts": counts,
        "scope": "odd L; 0<j<L; sparse divisibility; j<=cap or L-j<=cap",
        "analytic_bound": "human derivation from Chim (2025), Theorem 2.1; not Lean-formalized",
        "complete_conjecture_proved": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = check(args.certificate)
    output = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
