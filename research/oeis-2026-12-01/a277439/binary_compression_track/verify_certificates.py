#!/usr/bin/env python3
"""Independent standard-library verification of the two exact certificates.

No numerical solver and no discovery-code import is used.  Canonical
valuations are rebuilt by forward proper-divisor propagation, independently
of the trial-divisor recursion used to discover the certificates.
"""

from collections import defaultdict
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def canonical_vectors(limit):
    smallest = list(range(limit + 2))
    for p in range(2, limit + 2):
        if smallest[p] == p:
            for multiple in range(p * p, limit + 2, p):
                if smallest[multiple] == multiple:
                    smallest[multiple] = p
    divisor_sums = [defaultdict(int) for _ in range(limit + 2)]
    answer = {}
    for n in range(2, limit + 1):
        value = defaultdict(int)
        rest = n
        while rest > 1:
            p = smallest[rest]
            value[p] += 1
            rest //= p
        for m in (n - 1, n + 1):
            for p, exponent in divisor_sums[m].items():
                value[p] -= exponent
        value = {p: e for p, e in value.items() if e}
        answer[n] = value
        for m in range(2 * n, limit + 2, n):
            for p, exponent in value.items():
                divisor_sums[m][p] += exponent
    return answer, [p for p in range(2, limit + 2) if smallest[p] == p]


def check_support(vectors):
    cert = json.loads((HERE / "support_capacity_certificate.json").read_text())
    relation = json.loads((BASE / "independent-track/odd_unit_relation.json").read_text())
    indices = [term["n"] for term in relation["terms"]]
    assert indices == cert["indices"] and len(indices) == len(set(indices)) == 31
    sums = defaultdict(int)
    for term in relation["terms"]:
        for p, e in vectors[term["n"]].items():
            sums[p] += term["multiplicity"] * e
    assert all(e == 0 for e in sums.values())
    active = set(indices)
    for round_ in cert["capacity_rounds"]:
        removed = set()
        for claim in round_:
            n, p = claim["n"], claim["prime"]
            assert n in active
            demand = -vectors[n].get(p, 0)
            capacity = sum(max(0, vectors[d].get(p, 0)) for d in active)
            assert demand == claim["negative_size"]
            assert capacity == claim["positive_capacity"]
            assert demand > capacity
            removed.add(n)
        active -= removed
    assert sorted(active) == cert["remaining_indices"]
    weights = {int(p): w for p, w in cert["prime_weights"].items()}
    assert all(isinstance(w, int) and w >= 0 for w in weights.values())
    values = {n: sum(weights.get(p, 0) * e for p, e in vectors[n].items()) for n in active}
    assert values == {int(n): e for n, e in cert["column_weighted_values"].items()}
    assert max(values.values()) == cert["maximum_column_value"] < 0
    return {"support_size": len(indices), "binary_capacity_rounds": len(cert["capacity_rounds"]),
            "removed_indices": sorted(set(indices) - active), "remaining_indices": len(active),
            "prime_weights": len(weights), "maximum_remaining_column_value": max(values.values()),
            "saved_unit_relation_reverified": True, "exactly_verified": True}


def block_vector(block, vectors):
    total = defaultdict(int)
    for n in block:
        for p, e in vectors[n].items():
            total[p] += e
    return {p: e for p, e in total.items() if e}


def check_seed99(vectors, primes):
    cert = json.loads((HERE / "seed99_capacity_certificate.json").read_text())
    relation = json.loads((BASE / "independent-track/odd_unit_relation.json").read_text())
    assert cert["seed"] == [99] and cert["limit"] == 5001
    blocks = {(term["n"],) for term in relation["terms"] if term["n"] != 99}
    for p in primes:
        if p == 2 or p > 2501:
            continue
        for n in (2 * p - 1, 2 * p + 1):
            if n <= 5001 and 99 not in (p, n):
                blocks.add((p, n))
    blocks = sorted(blocks)
    assert blocks == [tuple(b) for b in cert["blocks"]]
    assert len(blocks) == 762 and sum(len(b) == 2 for b in blocks) == 732
    values = [block_vector(b, vectors) for b in blocks]
    target = block_vector((99,), vectors)
    coordinates = sorted(set(target) | {p for v in values for p in v})
    indices = sorted({n for block in blocks for n in block})
    rows = [([v.get(p, 0) for v in values], -target.get(p, 0)) for p in coordinates]
    rows += [([-int(n in block) for block in blocks], -1) for n in indices]
    original_rows = len(rows)
    cut_details = []
    for cut in cert["cuts"]:
        source, k = cut["source"], cut["divisor"]
        down = set(cut["round_down"])
        assert 0 <= source < len(rows) and isinstance(k, int) and k >= 2
        assert len(down) == len(cut["round_down"])
        a, b = rows[source]
        assert all(0 <= j < len(blocks) and a[j] % k for j in down)
        # a_j=k*q_j+r_j, 0<=r_j<k.  Round up outside `down`,
        # down inside it.  The latter loses at most r_j/k since x_j<=1.
        new_a = []
        loss = 0
        for j, coefficient in enumerate(a):
            quotient, remainder = divmod(coefficient, k)
            new_a.append(quotient + int(remainder > 0 and j not in down))
            if j in down:
                loss += remainder
        new_b = -((loss - b) // k)
        rows.append((new_a, new_b))
        cut_details.append({"source_row": source, "source_prime": coordinates[source] if source < len(coordinates) else None,
                            "divisor": k, "round_down_blocks": [blocks[j] for j in sorted(down)]})
    assert len(rows) == cert["base_row_count"]
    leaves = []
    branches = []

    def visit(node, additional, fixed):
        current = rows + additional
        if "certificate" in node:
            claimed = node["certificate"]
            combined = [0] * len(blocks)
            lower = 0
            for i, weight in claimed["weights"]:
                assert 0 <= i < len(current) and isinstance(weight, int) and weight >= 0
                a, b = current[i]
                lower += weight * b
                for j, coefficient in enumerate(a):
                    combined[j] += weight * coefficient
            upper = sum(max(0, a) for a in combined)
            assert lower == claimed["weighted_lower"]
            assert upper == claimed["binary_upper"]
            assert lower - upper == claimed["strict_margin"] > 0
            leaves.append({"fixed": {str(j): v for j, v in fixed.items()},
                           "weighted_lower": lower, "binary_upper": upper,
                           "strict_margin": lower - upper,
                           "nonzero_weights": len(claimed["weights"])})
            return
        j = node["branch_variable"]
        assert 0 <= j < len(blocks) and j not in fixed
        branches.append(blocks[j])
        negative, positive = [0] * len(blocks), [0] * len(blocks)
        negative[j], positive[j] = -1, 1
        visit(node["zero"], additional + [(negative, 0)], {**fixed, j: 0})
        visit(node["one"], additional + [(positive, 1)], {**fixed, j: 1})

    visit(cert["tree"], [], {})
    return {"seed": [99], "limit": 5001, "blocks": len(blocks), "companions": 732,
            "singletons": 30, "prime_rows": len(coordinates), "capacity_rows": len(indices),
            "original_rows": original_rows, "rounding_cuts": cut_details,
            "branch_blocks": branches, "leaves": leaves, "exactly_verified": True,
            "scope": "Declared disjoint block pool only; not every odd binary set through 5001."}


def main():
    vectors, primes = canonical_vectors(5001)
    out = {"support_certificate": check_support(vectors),
           "seed99_certificate": check_seed99(vectors, primes),
           "arithmetic": "Exact Python integers; forward canonical divisor propagation.",
           "original_conjecture_solved": False, "range_extension": False}
    (HERE / "certificate_checks.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
