#!/usr/bin/env python3
"""Bounded binary compression with fixed seed 99 and disjoint companions.

The normalized saved relation makes the LP relaxation feasible.  This
attempt therefore tests actual binary choices.  Numerical infeasibility
or a time limit is never promoted to an exact theorem.
"""

from collections import defaultdict
from pathlib import Path
from time import perf_counter
import argparse
import json

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, vstack

from support_boolean_proof import factor, valuation


HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def add_vectors(block):
    out = defaultdict(int)
    for n in block:
        for p, e in valuation(n).items():
            out[p] += e
    return {p: e for p, e in out.items() if e}


def run(seconds):
    limit = 5001
    relation = json.loads((BASE / "independent-track/odd_unit_relation.json").read_text())
    seed = (99,)
    blocks = {(term["n"],) for term in relation["terms"] if term["n"] != 99}
    for p in range(3, (limit + 1) // 2 + 1, 2):
        if factor(p) != {p: 1}:
            continue
        for n in (2 * p - 1, 2 * p + 1):
            if n <= limit and p not in seed and n not in seed:
                blocks.add((p, n))
    blocks = sorted(blocks)
    values = [add_vectors(b) for b in blocks]
    target = add_vectors(seed)
    primes = sorted(set(target) | {p for value in values for p in value})
    indices = sorted({n for block in blocks for n in block})
    pi = {p: i for i, p in enumerate(primes)}
    ni = {n: i for i, n in enumerate(indices)}
    rr, cc, vv = [], [], []
    for j, value in enumerate(values):
        for p, e in value.items():
            rr.append(pi[p]); cc.append(j); vv.append(e)
    M = coo_matrix((vv, (rr, cc)), shape=(len(primes), len(blocks))).tocsr()
    rr, cc, vv = [], [], []
    for j, block in enumerate(blocks):
        for n in block:
            rr.append(ni[n]); cc.append(j); vv.append(1)
    incidence = coo_matrix((vv, (rr, cc)), shape=(len(indices), len(blocks))).tocsr()
    matrix = vstack([M, incidence]).tocsc()
    lower = np.r_[[-target.get(p, 0) for p in primes], np.zeros(len(indices))]
    upper = np.r_[np.full(len(primes), np.inf), np.ones(len(indices))]
    started = perf_counter()
    result = milp(np.zeros(len(blocks)), integrality=np.ones(len(blocks)),
                  bounds=Bounds(np.zeros(len(blocks)), np.ones(len(blocks))),
                  constraints=LinearConstraint(matrix, lower, upper),
                  options={"time_limit": seconds, "mip_rel_gap": 0.0})
    output = {"seed": seed, "limit": limit, "block_count": len(blocks),
              "singleton_indices": [b[0] for b in blocks if len(b) == 1],
              "companion_count": sum(len(b) == 2 for b in blocks),
              "prime_rows": len(primes), "index_rows": len(indices),
              "status": int(result.status), "message": result.message,
              "time_limit_seconds": seconds, "elapsed_seconds": perf_counter() - started,
              "scope": "Fixed seed 99; arbitrary pairwise disjoint prime companion blocks through 5001 and other saved relation singletons.",
              "warning": "A numerical status is not an exact infeasibility theorem; the finite instance remains unresolved without an exact witness or certificate.",
              "range_extension": False}
    if result.x is not None:
        picked = [blocks[j] for j, x in enumerate(result.x) if int(round(x))]
        chosen = list(seed) + [n for block in picked for n in block]
        assert len(chosen) == len(set(chosen))
        total = add_vectors(tuple(chosen))
        assert all(e >= 0 for e in total.values())
        output.update({"candidate_indices": sorted(chosen), "candidate_prime_exponents": total,
                       "candidate_exactly_verified": True})
    path = HERE / "companion_compression_result.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=75.0)
    run(parser.parse_args().seconds)
