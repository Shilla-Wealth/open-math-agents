#!/usr/bin/env python3
"""Exact modular certificates for two-5 sparse words with bounded edge offsets.

The analytic length cutoff is proved separately in sparse_effective_edges.md.
This program only verifies the finite arithmetic after that cutoff. All powers,
division, inverse calculations, and comparisons here use exact integers.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def valuation(n: int, p: int) -> int:
    assert n != 0
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def sparse_residue(length: int, position: int, precision: int) -> int:
    modulus = 7**precision
    return (7 * pow(10, length, modulus) - 18 * pow(10, position, modulus) - 25) % modulus


def discrete_log_10(target: int, precision: int) -> int:
    """Lift the unique exponent modulo ord_{7^precision}(10)."""
    assert target % 7 != 0
    roots = [e for e in range(6) if pow(10, e, 7) == target % 7]
    assert len(roots) == 1
    exponent = roots[0]
    period = 6
    modulus = 7
    for _ in range(1, precision):
        modulus *= 7
        roots = [exponent + digit * period for digit in range(7)
                 if pow(10, exponent + digit * period, modulus) == target % modulus]
        assert len(roots) == 1
        exponent = roots[0]
        period *= 7
    assert 0 <= exponent < period
    assert pow(10, exponent, modulus) == target % modulus
    return exponent


def first_failed_precision(length: int, position: int, start: int) -> dict:
    for precision in range(start, start + 50):
        residue = sparse_residue(length, position, precision)
        if residue:
            assert precision <= length - 2
            return {"failure_precision": precision, "residue": residue,
                    "valuation": precision - 1}
    raise RuntimeError("Unresolved unexpectedly high valuation; no exclusion certified")


def certify(max_offset: int) -> dict:
    assert max_offset >= 3
    # A uniform version of the proved bound L < 10^14 (offset+1)^2.
    bound = 10**14 * (max_offset + 1)**2
    precision = 1
    while 6 * 7 ** (precision - 1) <= bound:
        precision += 1
    modulus = 7**precision
    period = 6 * 7 ** (precision - 1)
    # These four checks certify the exact order, without needing to trust the
    # lifting implementation or an unverified primitive-root assertion.
    assert pow(10, period, modulus) == 1
    order_checks = {str(p): pow(10, period // p, modulus) for p in (2, 3, 7)}
    assert all(value != 1 for value in order_checks.values())

    records = []
    small_checks = 0
    for family, offsets in (("position", range(3, max_offset + 1, 6)),
                            ("gap", range(2, max_offset + 1, 2))):
        for offset in offsets:
            record = {"family": family, "offset": offset}
            # Enumerate only the tiny lengths at which the common modulus is
            # stronger than the necessary divisibility; never all L < bound.
            threshold = precision + (3 if family == "position" else 2)
            for length in range(3, threshold, 2):
                position = offset if family == "position" else length - offset
                if not (0 < position < length and position % 6 == 3):
                    continue
                assert sparse_residue(length, position, length - 2) != 0
                small_checks += 1

            if family == "position":
                extended_modulus = 7 * modulus
                c = (18 * pow(10, offset, extended_modulus) + 25) % extended_modulus
                assert c % 7 == 0
                if c % 49 == 0:
                    # v7(7*10^L-C)=1 whenever 49|C; L>=5 here.
                    record["exclusion"] = "constant_divisible_by_49"
                    records.append(record)
                    continue
                target = (c // 7) % modulus
            else:
                coefficient = (7 * pow(10, offset, modulus) - 18) % modulus
                target = 25 * pow(coefficient, -1, modulus) % modulus

            exponent = discrete_log_10(target, precision)
            length = exponent if family == "position" else exponent + offset
            position = offset if family == "position" else exponent
            record.update({"target": target, "least_exponent": exponent,
                           "candidate_length": length, "candidate_position": position})
            if length >= bound:
                record["exclusion"] = "candidate_at_or_above_analytic_bound"
            elif not (length >= threshold and length % 2 == 1 and 0 < position < length
                      and position % 6 == 3):
                record["exclusion"] = "candidate_outside_parameter_domain"
            else:
                record["exclusion"] = "fails_higher_required_precision"
                record.update(first_failed_precision(length, position, precision + 1))
            records.append(record)

    counts = {}
    for record in records:
        counts[record["exclusion"]] = counts.get(record["exclusion"], 0) + 1
    return {
        "status": "exact_finite_arithmetic_verified; analytic_cutoff_is_external_human_proof",
        "max_offset": max_offset,
        "analytic_length_bound_exclusive": bound,
        "precision": precision,
        "modulus": modulus,
        "order": period,
        "order_proper_divisor_checks": order_checks,
        "small_pair_checks": small_checks,
        "family_count": len(records),
        "exclusion_counts": counts,
        "records": records,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-offset", type=int, default=10000)
    parser.add_argument("--output", type=Path, default=Path("sparse-edge-certificates.json"))
    args = parser.parse_args()
    result = certify(args.max_offset)
    result["generator_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "records"}, indent=2))


if __name__ == "__main__":
    main()
