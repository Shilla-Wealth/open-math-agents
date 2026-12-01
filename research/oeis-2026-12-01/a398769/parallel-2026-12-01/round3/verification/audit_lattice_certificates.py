#!/usr/bin/env python3
"""Independent exact checker for fixed-profile lattice exclusions.

No LLL routine, SymPy import, or certificate-generator import is used.
Gram--Schmidt squared lengths are recomputed as successive principal Gram
determinant ratios, with exact fraction-free elimination.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
from itertools import product as cartesian_product
import json
from math import comb, gcd, isqrt
from pathlib import Path


def determinant(matrix: list[list[int]]) -> int:
    a = [row[:] for row in matrix]
    n = len(a)
    assert n and all(len(row) == n for row in a)
    denominator, sign = 1, 1
    for k in range(n-1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                value = pivot*a[i][j] - a[i][k]*a[k][j]
                quotient, remainder = divmod(value, denominator)
                assert remainder == 0
                a[i][j] = quotient
            a[i][k] = 0
        denominator = pivot
    return sign*a[-1][-1]


def orthogonal_norms(rows: list[list[int]]) -> list[Fraction]:
    """For an independent row basis, det(Gram_k)/det(Gram_(k-1))."""
    n = len(rows)
    a = [[sum(x*y for x, y in zip(u, v)) for v in rows] for u in rows]
    denominator = 1
    principal_determinants = []
    for k in range(n):
        pivot = a[k][k]
        assert pivot > 0
        principal_determinants.append(pivot)
        for i in range(k+1, n):
            for j in range(k+1, n):
                numerator = pivot*a[i][j] - a[i][k]*a[k][j]
                quotient, remainder = divmod(numerator, denominator)
                assert remainder == 0
                a[i][j] = quotient
            a[i][k] = 0
        denominator = pivot
    return [Fraction(value, principal_determinants[i-1] if i else 1)
            for i, value in enumerate(principal_determinants)]


def reconstruct(spec: dict) -> tuple[list[list[int]], dict]:
    length = spec["length"]
    fixed = {int(position): digit for position, digit in spec["fixed"].items()}
    assert length > 0 and length % 2 == 1
    assert len(fixed) == len(spec["fixed"])
    assert all(0 <= p < length and d in (3, 5, 7, 9) for p, d in fixed.items())
    assert sum(d == 5 for d in fixed.values()) == spec["fives"]
    assert sum(d == 9 for d in fixed.values()) == spec["nines"]
    free = [p for p in range(length) if p not in fixed]
    count = spec["sevens"] - sum(d == 7 for d in fixed.values())
    n = len(free)
    assert 0 <= count <= n
    threes = length - spec["fives"] - spec["nines"] - spec["sevens"]
    assert threes >= 0
    product = 3**(threes+2*spec["nines"]) * 5**spec["fives"] * 7**spec["sevens"]
    digit_sum = 3*threes + 5*spec["fives"] + 7*spec["sevens"] + 9*spec["nines"]
    assert spec["modulus_kind"] == "PS"
    original_modulus = product*digit_sum
    base = sum(fixed.get(p, 3)*10**p for p in range(length))
    full_weights = [4*10**p for p in free]
    common = original_modulus
    for weight in full_weights:
        common = gcd(common, weight)
    assert base % common == 0
    modulus = original_modulus//common
    weights = [(w//common) % modulus for w in full_weights]
    target = -(base//common) % modulus
    scale, height = 10*(n+1), isqrt(n)+1
    basis = []
    for i, weight in enumerate(weights):
        row = [0]*(n+3)
        row[i] = 2
        row[n] = 2*scale*weight
        row[n+1] = 2*scale
        basis.append(row)
    row = [0]*(n+3)
    row[n] = 2*scale*modulus
    basis.append(row)
    basis.append([1]*n + [2*scale*target, 2*scale*count, height])
    sum_fives, remainder = 0, digit_sum
    while remainder % 5 == 0:
        sum_fives += 1
        remainder //= 5
    five_precision = spec["fives"] + sum_fives
    five_modulus = 5**five_precision
    low_free = [position for position in free if position < five_precision]
    possible_low_assignments = 0
    five_adic_hits = 0
    for bits in cartesian_product((0, 1), repeat=len(low_free)):
        low_count = sum(bits)
        if not low_count <= count <= low_count + n-len(low_free):
            continue
        possible_low_assignments += 1
        residue = (base + sum(4*10**position*bit
                            for position, bit in zip(low_free, bits))) % five_modulus
        five_adic_hits += residue == 0
    return basis, {"free_positions": free, "free_sevens": count,
                   "number_of_profile_words": comb(n, count),
                   "product": str(product), "digit_sum": digit_sum,
                   "common_divisor_removed": str(common),
                   "scale": scale, "height": height, "target_norm": n+height**2,
                   "five_adic_projection": {"required_precision": five_precision,
                       "modulus": five_modulus,
                       "compatible_low_assignments_checked": possible_low_assignments,
                       "surviving_low_assignments": five_adic_hits,
                       "already_excluded_by_five_adic_suffix": five_adic_hits == 0}}


def audit(path: Path) -> dict:
    data = json.loads(path.read_text())
    assert data["kind"] == "fixed_profile_gram_schmidt_exclusion"
    original, info = reconstruct(data["profile"])
    reduced = data["reduced_basis"]
    transform = data["unimodular_transform"]
    r, c = len(original), len(original[0])
    assert len(reduced) == len(transform) == r
    assert all(len(row) == c for row in reduced)
    assert all(len(row) == r for row in transform)
    assert all(type(x) is int for rows in (reduced, transform) for row in rows for x in row)
    assert data["scale"] == info["scale"] and data["embedding_height"] == info["height"]
    assert data["target_squared_norm"] == info["target_norm"]
    for i in range(r):
        for j in range(c):
            assert sum(transform[i][k]*original[k][j] for k in range(r)) == reduced[i][j]
    det = determinant(transform)
    assert det in (-1, 1)
    norms = orthogonal_norms(reduced)
    minimum = min(norms)
    assert minimum > info["target_norm"]
    return {"certificate": path.name,
            "certificate_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "profile": data["profile"], "reconstruction": info,
            "basis_rows": r, "basis_columns": c,
            "transform_determinant": det,
            "integer_transform_identity_verified": True,
            "minimum_orthogonal_squared_norm": str(minimum),
            "minimum_orthogonal_squared_norm_floor": minimum.numerator//minimum.denominator,
            "all_orthogonal_squared_norms": list(map(str, norms)),
            "status": "fixed_profile_exclusion_independently_verified",
            "all_words_of_this_length_excluded": False,
            "original_target_proved": False}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path,
                        default=Path(__file__).resolve().parent.parent / "computation")
    parser.add_argument("--output", type=Path, default=Path("lattice-independent-audit.json"))
    args = parser.parse_args()
    files = sorted(args.directory.glob("certificate-*.json"))
    if not files:
        raise SystemExit("No certificates found")
    records = []
    for path in files:
        record = audit(path)
        records.append(record)
        print(json.dumps({"file": path.name, "verified": True,
                          "minimum_squared_norm_floor": record["minimum_orthogonal_squared_norm_floor"],
                          "candidate_squared_norm": record["reconstruction"]["target_norm"],
                          "profile_words": record["reconstruction"]["number_of_profile_words"]}), flush=True)
    result = {"status": "all_listed_fixed_profile_certificates_verified",
              "auditor_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "certificates": records, "original_target_proved": False}
    args.output.write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
