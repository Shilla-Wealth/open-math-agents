#!/usr/bin/env python3
"""One declared LP test of odd divisor-monotone nonnegative unit vectors.

This tests a stronger continuous-cone proposal, not binary coefficients.
Any numerical candidate is reconstructed and verified with exact integers.
"""

from collections import defaultdict
from importlib.util import spec_from_file_location, module_from_spec
from math import gcd, lcm
from pathlib import Path
from time import perf_counter
import argparse
import json

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import sympy as sp


HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def run(limit, seconds):
    spec = spec_from_file_location("odd_vectors", BASE / "integrality_track/odd_unit_milp.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    vectors = module.build_vectors(limit)
    ns = sorted(vectors)
    index = {n: j for j, n in enumerate(ns)}
    primes = sorted({p for n in ns for p in vectors[n]})
    pi = {p: i for i, p in enumerate(primes)}
    rr, cc, vv = [], [], []
    for n, j in index.items():
        for p, e in vectors[n].items():
            rr.append(pi[p]); cc.append(j); vv.append(e)
    M = coo_matrix((vv, (rr, cc)), shape=(len(primes), len(ns))).tocsr()
    edges = [(index[d], index[n]) for d in ns for n in range(3 * d, limit + 1, 2 * d)]
    rr, cc, vv = [], [], []
    for i, (d, n) in enumerate(edges):
        rr.extend((i, i)); cc.extend((d, n)); vv.extend((-1, 1))
    B = coo_matrix((vv, (rr, cc)), shape=(len(edges), len(ns))).tocsr()
    from scipy.sparse import vstack
    equalities = vstack((M, np.ones((1, len(ns)))), format="csr")
    rhs = np.r_[np.zeros(len(primes)), 1.0]
    started = perf_counter()
    result = linprog(np.zeros(len(ns)), A_eq=equalities, b_eq=rhs,
                     A_ub=B, b_ub=np.zeros(len(edges)), bounds=(0, None),
                     method="highs", options={"time_limit": seconds})
    out = {"limit": limit, "variables": len(ns), "prime_rows": len(primes),
           "divisor_monotonicity_rows": len(edges), "status": int(result.status),
           "message": result.message, "seconds": perf_counter() - started,
           "warning": "Numerical infeasibility alone is not a certificate. A monotone witness need not be binary or an actual root product."}
    if result.success:
        active = [j for j, value in enumerate(result.x) if value > 1e-10]
        parent = {j: j for j in active}

        def find(j):
            while parent[j] != j:
                parent[j] = parent[parent[j]]
                j = parent[j]
            return j

        for d, n in edges:
            if d in parent and n in parent and abs(result.x[d] - result.x[n]) < 1e-8:
                parent[find(d)] = find(n)
        grouped = defaultdict(list)
        for j in active:
            grouped[find(j)].append(j)
        groups = list(grouped.values())
        columns = []
        for group in groups:
            total = defaultdict(int)
            for j in group:
                for p, e in vectors[ns[j]].items():
                    total[p] += e
            columns.append([total[p] for p in primes])
        matrix = sp.Matrix(len(primes), len(groups), lambda i, j: columns[j][i])
        kernel = matrix.nullspace()
        out["candidate_active_indices"] = len(active)
        out["candidate_tight_groups"] = len(groups)
        out["exact_group_kernel_dimension"] = len(kernel)
        if len(kernel) == 1:
            vector = list(kernel[0])
            denominator = lcm(*(int(value.q) for value in vector))
            integers = [int(value * denominator) for value in vector]
            if all(value < 0 for value in integers):
                integers = [-value for value in integers]
            common = gcd(*integers)
            integers = [value // common for value in integers]
            coefficients = {ns[j]: integers[g] for g, group in enumerate(groups) for j in group}
            assert all(value > 0 for value in coefficients.values())
            assert all(coefficients.get(ns[d], 0) >= coefficients.get(ns[n], 0) for d, n in edges)
            total = defaultdict(int)
            for n, a in coefficients.items():
                for p, e in vectors[n].items():
                    total[p] += a * e
            assert all(e == 0 for e in total.values())
            out.update({"exactly_verified": True, "coefficients": coefficients,
                        "maximum_coefficient": max(coefficients.values()),
                        "total_multiplicity": sum(coefficients.values()),
                        "nonbinary": max(coefficients.values()) > 1})
    target = HERE / f"monotone_cone_{limit}.json"
    target.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=2001)
    parser.add_argument("--seconds", type=float, default=60)
    args = parser.parse_args()
    run(args.limit, args.seconds)
