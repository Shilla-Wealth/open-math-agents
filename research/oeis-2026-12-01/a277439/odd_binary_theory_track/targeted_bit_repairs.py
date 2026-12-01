#!/usr/bin/env python3
"""Try compressing the saved odd unit relation with one exact companion block.

This is a fixed structured search inside the already explored <=5001 range,
not a larger consecutive or MILP-prefix verification.  Every candidate is
tested with exact integer valuation vectors.  Solver infeasibility is not
used.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from math import isqrt
from pathlib import Path
import json


BASE = Path(__file__).resolve().parent.parent
LIMIT = 5001


def add_vectors(*vectors):
    result = defaultdict(int)
    for vector in vectors:
        for p, e in vector.items():
            result[p] += e
    return {p: e for p, e in result.items() if e}


@cache
def proper_divisors(n):
    result = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            result.update((d, n // d))
    return tuple(sorted(result))


@cache
def rational_c(n):
    result = Fraction(n)
    for m in (n - 1, n + 1):
        for d in proper_divisors(m):
            result /= rational_c(d)
    return result


def is_prime(n):
    return n >= 2 and not any(n % d == 0 for d in range(2, isqrt(n) + 1))


def main():
    spec = spec_from_file_location("existing_odd_vectors", BASE / "integrality_track/odd_unit_milp.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    vectors = module.build_vectors(LIMIT)
    relation = json.loads((BASE / "independent-track/odd_unit_relation.json").read_text())
    coefficients = {row["n"]: row["multiplicity"] for row in relation["terms"]}
    full = defaultdict(int)
    for n, coefficient in coefficients.items():
        for p, e in vectors[n].items():
            full[p] += coefficient * e
    assert all(e == 0 for e in full.values())
    relation_primes = set(full)
    old_max = max(coefficients)

    seeds = set()
    for bit in range(max(coefficients.values()).bit_length()):
        seeds.add(tuple(sorted(n for n, a in coefficients.items() if (a >> bit) & 1)))
    for threshold in set(coefficients.values()):
        seeds.add(tuple(sorted(n for n, a in coefficients.items() if a >= threshold)))
    # Exact small seeds suggested by the mixed-parity relation
    # c(13)c(16)c(24)c(25)=1 and the forced-prime companion identities.
    mixed_relation_seeds = ((13, 25), (13, 23, 25, 47), (83, 165))
    seeds.update(mixed_relation_seeds)
    seeds.discard(())
    seed_vectors = [(seed, add_vectors(*(vectors[n] for n in seed))) for seed in sorted(seeds)]

    blocks = {(n,) for n in range(old_max + 2, LIMIT + 1, 2)}
    for p in range(3, (LIMIT + 1) // 2 + 1, 2):
        if not is_prime(p):
            continue
        for n in (2 * p - 1, 2 * p + 1):
            if old_max < n <= LIMIT:
                blocks.add(tuple(sorted((p, n))))
    candidates = []
    external_rejected = 0
    for block in sorted(blocks):
        vector = add_vectors(*(vectors[n] for n in block))
        if any(e < 0 and p not in relation_primes for p, e in vector.items()):
            external_rejected += 1
            continue
        candidates.append((block, vector))

    tested, overlap_rejected = 0, 0
    closest = []
    witness = None
    for seed, sv in seed_vectors:
        for block, bv in candidates:
            if set(seed) & set(block):
                overlap_rejected += 1
                continue
            tested += 1
            total = add_vectors(sv, bv)
            negative = {p: e for p, e in total.items() if e < 0}
            if not negative:
                chosen = tuple(sorted(seed + block))
                product = Fraction(1)
                for n in chosen:
                    product *= rational_c(n)
                assert product.denominator == 1
                witness = {"indices": chosen, "prime_exponents": total,
                           "integer_product": str(product.numerator)}
                break
            score = (len(negative), -sum(negative.values()), len(seed) + len(block))
            closest.append((score, seed, block, negative))
        if witness:
            break
    closest.sort(key=lambda row: row[0])

    # Coordinate formula check, using the existing exact vectors, with no
    # assumptions about integrality or the unproved binary conjecture.
    five_band_checks = 0
    for p in range(5, 101):
        if not is_prime(p):
            continue
        weights = {p: 1, 3 * p: 1, 2 * p - 1: -1, 2 * p + 1: -1,
                   4 * p - 1: -1, 4 * p + 1: -1,
                   4 * p - 3: 1, 4 * p + 3: 1}
        for n in range(3, 5 * p, 2):
            assert vectors[n].get(p, 0) == weights.get(n, 0)
            five_band_checks += 1
    companion = rational_c(83) * rational_c(165)
    expected = Fraction(2 * 3 ** 12 * 5 ** 2 * 7, 13 * 41 ** 2)
    assert companion == expected
    pair_13_25 = rational_c(13) * rational_c(25)
    d48 = Fraction(1)
    for d in proper_divisors(48):
        d48 *= rational_c(d)
    assert pair_13_25 == Fraction(25, 9216)
    assert 2 * d48 * pair_13_25 == 9216
    obstruction_set = (13, 23, 25, 47)
    obstruction = Fraction(1)
    for n in obstruction_set:
        obstruction *= rational_c(n)
    assert obstruction == Fraction(47 * 625, 9216 ** 3)
    for p in range(3, 48, 2):
        if is_prime(p) and 47 < 3 * p:
            assert int(p in obstruction_set) >= (
                int(2 * p - 1 in obstruction_set) + int(2 * p + 1 in obstruction_set))
    output = {
        "limit": LIMIT,
        "purpose": "one-block compression of bit/threshold seeds from the saved odd unit relation",
        "saved_relation_reverified": True,
        "relation_max_index": old_max,
        "relation_prime_coordinates": len(relation_primes),
        "distinct_nonempty_seeds": len(seed_vectors),
        "mixed_relation_seeds": mixed_relation_seeds,
        "raw_single_or_companion_blocks": len(blocks),
        "blocks_rejected_for_unrepairable_external_negative_prime": external_rejected,
        "retained_blocks": len(candidates),
        "overlap_rejected": overlap_rejected,
        "exact_seed_block_pairs_checked": tested,
        "witness": witness,
        "three_closest_failures": [
            {"score": score, "seed": seed, "block": block, "negative_coordinates": negative}
            for score, seed, block, negative in closest[:3]
        ],
        "five_band_coordinate_checks": five_band_checks,
        "companion_83_165_exact_product": str(companion),
        "companion_83_165_prime_exponents": add_vectors(vectors[83], vectors[165]),
        "completion_at_maximum_47": {
            "completion_set": [13, 25],
            "completion_product": str(pair_13_25),
            "D48": str(d48),
            "integer_completion_2D48_times_completion_product": 9216,
            "overlap_obstruction_set": obstruction_set,
            "overlap_obstruction_exact_product": str(obstruction),
            "all_upper_band_constraints_pass": True,
        },
        "range_extension": False,
        "scope_warning": "Failure to find a repair says nothing about all binary sets in this range or the unrestricted theorem.",
    }
    path = Path(__file__).with_name("targeted_bit_repairs_results.json")
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
