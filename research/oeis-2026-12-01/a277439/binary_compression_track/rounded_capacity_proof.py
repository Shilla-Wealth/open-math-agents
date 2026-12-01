#!/usr/bin/env python3
"""Discover and exactly check binary rounding cuts for companion repairs.

LP solves only propose valid cuts and nonnegative certificate weights.
All saved cuts and the final contradiction are reconstructed with integers.
"""

from collections import defaultdict
from math import ceil
from pathlib import Path
from time import perf_counter
import argparse
import json

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack

from companion_compression_attempt import add_vectors
from support_boolean_proof import factor


HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def universe(seed=(99,)):
    relation = json.loads((BASE / "independent-track/odd_unit_relation.json").read_text())
    blocks = {(term["n"],) for term in relation["terms"] if term["n"] not in seed}
    for p in range(3, 2502, 2):
        if factor(p) == {p: 1}:
            for n in (2 * p - 1, 2 * p + 1):
                if n <= 5001 and not set((p, n)) & set(seed):
                    blocks.add((p, n))
    return sorted(blocks)


def original_rows(blocks, seed):
    values = [add_vectors(b) for b in blocks]
    target = add_vectors(seed)
    primes = sorted(set(target) | {p for value in values for p in value})
    indices = sorted({n for b in blocks for n in b})
    rows = []
    for p in primes:
        rows.append({"kind": "prime", "prime": p,
                     "a": [v.get(p, 0) for v in values], "b": -target.get(p, 0)})
    for n in indices:
        rows.append({"kind": "capacity", "index": n,
                     "a": [-int(n in block) for block in blocks], "b": -1})
    if not seed:
        rows.append({"kind": "nonempty", "a": [len(b) for b in blocks], "b": 1})
    return rows, len(primes)


def rounded_row(row, divisor, down):
    a, b = row["a"], row["b"]
    chosen = set(down)
    assert divisor >= 2 and len(chosen) == len(down)
    assert all(0 <= j < len(a) and a[j] % divisor for j in chosen)
    return {"a": [-((-v) // divisor) - int(j in chosen) for j, v in enumerate(a)],
            "b": -((-(b - sum(a[j] % divisor for j in chosen))) // divisor)}


def best_rounding(row, x, divisor):
    """Find a strongest cut in this rounding family by residue DP."""
    # For fixed residue of sum(a_j mod k), selecting j contributes
    # x_j-(a_j mod k)/k to the violation objective.
    k = divisor
    dp = [(0.0, ())] + [None] * (k - 1)
    for j, a in enumerate(row["a"]):
        r = a % k
        if not r or x[j] <= 1e-10:
            continue
        fresh = list(dp)
        score = float(x[j]) - r / k
        for old_r, state in enumerate(dp):
            if state is None:
                continue
            new_r = (old_r + r) % k
            value = state[0] + score
            if fresh[new_r] is None or value > fresh[new_r][0] + 1e-12:
                fresh[new_r] = (value, state[1] + (j,))
        dp = fresh
    best = None
    for state in dp:
        if state is None:
            continue
        cut = rounded_row(row, k, state[1])
        violation = cut["b"] - float(np.dot(cut["a"], x))
        if best is None or violation > best[0]:
            best = (violation, state[1], cut)
    return best


def integer_certificate(rows, scale_max=10**12):
    A = csr_matrix(np.asarray([row["a"] for row in rows], dtype=float))
    b = np.asarray([row["b"] for row in rows], dtype=float)
    # min t subject to A*x+t>=b, 0<=x<=1, t>=0.
    augmented = hstack([A, np.ones((len(rows), 1))], format="csr")
    result = linprog(np.r_[np.zeros(A.shape[1]), 1.0], A_ub=-augmented,
                     b_ub=-b, bounds=[(0.0, 1.0)] * A.shape[1] + [(0.0, None)],
                     method="highs")
    if not result.success or result.fun <= 1e-9:
        return None
    weights = -result.ineqlin.marginals
    for scale in (10**3, 10**4, 10**5, 10**6, 10**8, 10**10, scale_max):
        proposed = [max(0, int(round(float(w) * scale))) for w in weights]
        coefficient = [sum(w * row["a"][j] for w, row in zip(proposed, rows) if w)
                       for j in range(A.shape[1])]
        lower = sum(w * row["b"] for w, row in zip(proposed, rows))
        upper = sum(max(0, c) for c in coefficient)
        if lower > upper:
            return {"weights": [[i, w] for i, w in enumerate(proposed) if w],
                    "weighted_lower": lower, "binary_upper": upper,
                    "strict_margin": lower - upper, "scale": scale}
    return None


def verify(blocks, seed, cuts, certificate):
    rows, prime_count = original_rows(blocks, seed)
    initial_count = len(rows)
    for desc in cuts:
        assert 0 <= desc["source"] < len(rows)
        row = rounded_row(rows[desc["source"]], desc["divisor"], desc["round_down"])
        rows.append({"kind": "rounding", **row})
    coefficient = [0] * len(blocks)
    lower = 0
    for i, weight in certificate["weights"]:
        assert 0 <= i < len(rows) and isinstance(weight, int) and weight >= 0
        lower += weight * rows[i]["b"]
        for j, a in enumerate(rows[i]["a"]):
            coefficient[j] += weight * a
    upper = sum(max(0, c) for c in coefficient)
    assert lower == certificate["weighted_lower"]
    assert upper == certificate["binary_upper"]
    assert lower - upper == certificate["strict_margin"] > 0
    return {"block_count": len(blocks), "prime_count": prime_count,
            "original_row_count": initial_count, "rounding_cut_count": len(cuts),
            "nonzero_certificate_weights": len(certificate["weights"]),
            "weighted_lower": lower, "binary_upper": upper,
            "strict_margin": lower - upper, "exactly_verified": True}


def main(seconds, unseeded=False):
    seed = () if unseeded else (99,)
    blocks = universe(seed)
    rows, prime_count = original_rows(blocks, seed)
    start = perf_counter()
    cuts, seen, observations = [], set(), []
    certificate = None
    for iteration in range(40):
        A = np.asarray([row["a"] for row in rows], dtype=float)
        b = np.asarray([row["b"] for row in rows], dtype=float)
        result = linprog(np.zeros(len(blocks)), A_ub=-csr_matrix(A), b_ub=-b,
                         bounds=(0.0, 1.0), method="highs")
        observations.append({"iteration": iteration, "rows": len(rows),
                             "lp_status": int(result.status), "elapsed": perf_counter() - start})
        if result.status == 2:
            certificate = integer_certificate(rows)
            break
        if not result.success:
            break
        proposals = []
        source_count = len(rows) if iteration >= 2 else prime_count
        for i in range(source_count):
            if rows[i]["kind"] == "capacity":
                continue
            for divisor in range(2, 9):
                violation, down, cut = best_rounding(rows[i], result.x, divisor)
                key = (tuple(cut["a"]), cut["b"])
                if violation > 1e-6 and key not in seen:
                    proposals.append((violation, i, divisor, down, cut, key))
        proposals.sort(key=lambda t: t[0], reverse=True)
        for _, i, divisor, down, cut, key in proposals[:30]:
            if key in seen:
                continue
            seen.add(key)
            cuts.append({"source": i, "divisor": divisor, "round_down": down})
            rows.append({"kind": "rounding", **cut})
        observations[-1]["new_cuts"] = min(30, len(proposals))
        if not proposals or perf_counter() - start >= seconds:
            break
    output = {"seed": seed, "limit": 5001, "blocks": blocks, "cuts": cuts,
              "certificate": certificate, "observations": observations,
              "elapsed_seconds": perf_counter() - start,
              "range_extension": False}
    if certificate:
        output["verification"] = verify(blocks, seed, cuts, certificate)
    name = "unseeded" if unseeded else "seed99"
    (HERE / f"{name}_rounded_certificate.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({k: v for k, v in output.items() if k not in ("blocks", "cuts")}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=90.0)
    parser.add_argument("--unseeded", action="store_true")
    args = parser.parse_args()
    main(args.seconds, args.unseeded)
