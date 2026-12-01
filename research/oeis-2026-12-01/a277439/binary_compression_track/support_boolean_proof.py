#!/usr/bin/env python3
"""Exact Boolean constraint proof on the 31-index saved unit support.

This does not claim anything about indices outside that explicitly listed
support.  Every propagation and contradiction uses integer inequalities.
The output is a replayable binary decision tree, not solver infeasibility.
"""

from collections import defaultdict
from functools import cache
from math import isqrt
from pathlib import Path
import json
import time


HERE = Path(__file__).resolve().parent
BASE = HERE.parent


@cache
def divisors(n):
    answer = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            answer.update((d, n // d))
    return tuple(sorted(answer))


def factor(n):
    answer = {}
    for p in range(2, isqrt(n) + 1):
        while n % p == 0:
            answer[p] = answer.get(p, 0) + 1
            n //= p
    if n > 1:
        answer[n] = answer.get(n, 0) + 1
    return answer


@cache
def valuation(n):
    out = defaultdict(int, factor(n))
    for m in (n - 1, n + 1):
        for d in divisors(m):
            for p, e in valuation(d).items():
                out[p] -= e
    return {p: e for p, e in out.items() if e}


def rows_for(indices):
    primes = sorted({p for n in indices for p in valuation(n)})
    rows = [{"label": f"prime_{p}", "coefficients": [valuation(n).get(p, 0) for n in indices], "lower": 0} for p in primes]
    rows.append({"label": "nonempty", "coefficients": [1] * len(indices), "lower": 1})
    return rows


def row_maximum(row, assigned):
    return sum(a * assigned[j] if j in assigned else max(a, 0)
               for j, a in enumerate(row["coefficients"]))


def make_proof(rows, size):
    stats = {"nodes": 0, "branches": 0, "propagations": 0, "leaves": 0}

    def search(given):
        stats["nodes"] += 1
        assigned = dict(given)
        node = {"propagations": []}
        while True:
            moved = False
            for i, row in enumerate(rows):
                maximum = row_maximum(row, assigned)
                if maximum < row["lower"]:
                    stats["leaves"] += 1
                    node["contradiction_row"] = i
                    return node
                for j, a in enumerate(row["coefficients"]):
                    if not a or j in assigned:
                        continue
                    if maximum - abs(a) < row["lower"]:
                        value = int(a > 0)
                        node["propagations"].append([j, value, i])
                        assigned[j] = value
                        stats["propagations"] += 1
                        moved = True
                        break
                if moved:
                    break
            if not moved:
                break
        if len(assigned) == size:
            raise AssertionError("A binary integral-product witness exists: " + repr(assigned))
        # Branch where a difficult row has the fewest unassigned entries.
        rank = []
        for row in rows:
            unknown = [j for j, a in enumerate(row["coefficients"]) if a and j not in assigned]
            if unknown:
                slack = row_maximum(row, assigned) - row["lower"]
                for j in unknown:
                    rank.append((len(unknown), slack / abs(row["coefficients"][j]), -abs(row["coefficients"][j]), j))
        branch = min(rank)[-1]
        stats["branches"] += 1
        node["branch_variable"] = branch
        node["zero"] = search({**assigned, branch: 0})
        node["one"] = search({**assigned, branch: 1})
        return node

    return search({}), stats


def verify_proof(rows, size, proof):
    stats = {"nodes": 0, "branches": 0, "propagations": 0, "leaves": 0}

    def visit(node, given):
        stats["nodes"] += 1
        assigned = dict(given)
        for j, value, i in node["propagations"]:
            assert 0 <= j < size and j not in assigned and value in (0, 1)
            row = rows[i]
            # If the opposite value were assigned, even the best values
            # of all other free variables could not meet this inequality.
            opposite_maximum = row_maximum(row, {**assigned, j: 1 - value})
            assert opposite_maximum < row["lower"]
            assigned[j] = value
            stats["propagations"] += 1
        if "contradiction_row" in node:
            row = rows[node["contradiction_row"]]
            assert row_maximum(row, assigned) < row["lower"]
            assert "branch_variable" not in node
            stats["leaves"] += 1
            return
        j = node["branch_variable"]
        assert 0 <= j < size and j not in assigned
        stats["branches"] += 1
        visit(node["zero"], {**assigned, j: 0})
        visit(node["one"], {**assigned, j: 1})

    visit(proof, {})
    return stats


def main():
    started = time.perf_counter()
    saved = json.loads((BASE / "independent-track/odd_unit_relation.json").read_text())
    indices = [term["n"] for term in saved["terms"]]
    assert len(indices) == len(set(indices)) == 31
    assert all(n >= 3 and n % 2 for n in indices)
    rows = rows_for(indices)
    for row in rows[:-1]:
        assert sum(term["multiplicity"] * a for term, a in zip(saved["terms"], row["coefficients"])) == 0
    proof, stats = make_proof(rows, len(indices))
    assert stats == verify_proof(rows, len(indices), proof)
    data = {"indices": indices, "rows": rows, "proof": proof, "statistics": stats,
            "claim": "No nonempty subset of precisely these 31 indices has integral c-product.",
            "range_extension": False, "elapsed_seconds": time.perf_counter() - started}
    (HERE / "support_boolean_certificate.json").write_text(json.dumps(data, indent=2) + "\n")
    summary = {k: v for k, v in data.items() if k not in ("proof", "rows")}
    (HERE / "support_boolean_check.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
