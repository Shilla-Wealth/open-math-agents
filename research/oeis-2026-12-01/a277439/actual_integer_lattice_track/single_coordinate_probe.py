#!/usr/bin/env python3
"""One prescribed extension: old odd domain through 5001, plus index 6077.

This does not build a larger consecutive domain. Feasibility is normalized
by a_6077=1; old-domain unit rays are already excluded by the saved exact
dual. A floating answer is a proposal only.
"""

from collections import defaultdict
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, isqrt, lcm
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import sympy as sp


HERE = Path(__file__).resolve().parent


def divisors(n):
    out = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            out.update((d, n // d))
    return sorted(out)


def main():
    spec = spec_from_file_location("old", HERE.parent / "integrality_track/odd_unit_milp.py")
    old = module_from_spec(spec)
    spec.loader.exec_module(old)
    vectors = old.build_vectors(5001)

    @cache
    def value(n):
        if n in vectors:
            return vectors[n]
        rest, result = n, defaultdict(int)
        for p in range(2, isqrt(n) + 1):
            while rest % p == 0:
                result[p] += 1
                rest //= p
        if rest > 1:
            result[rest] += 1
        for m in (n - 1, n + 1):
            for d in divisors(m):
                for p, e in value(d).items():
                    result[p] -= e
        return {p: e for p, e in result.items() if e}

    extra = 6077
    vectors[extra] = value(extra)
    ns = sorted(vectors)
    index = {n: j for j, n in enumerate(ns)}
    primes = sorted({p for n in ns for p in vectors[n]})
    pi = {p: i for i, p in enumerate(primes)}
    rr, cc, vv = [], [], []
    for n, j in index.items():
        for p, e in vectors[n].items():
            rr.append(pi[p]); cc.append(j); vv.append(e)
    matrix = coo_matrix((vv, (rr, cc)), shape=(len(primes), len(ns))).tocsr()
    edges = [(d, n) for n in ns for d in divisors(n)]
    assert all(d in index for d, n in edges)
    rr, cc, vv = [], [], []
    for i, (d, n) in enumerate(edges):
        rr.extend((i, i)); cc.extend((index[d], index[n])); vv.extend((-1, 1))
    closure = coo_matrix((vv, (rr, cc)), shape=(len(edges), len(ns))).tocsr()
    bounds = [(0, None)] * len(ns)
    bounds[index[extra]] = (1, 1)
    started = perf_counter()
    result = linprog(np.zeros(len(ns)), A_eq=matrix, b_eq=np.zeros(len(primes)),
                     A_ub=closure, b_ub=np.zeros(len(edges)), bounds=bounds,
                     method="highs", options={"time_limit": 60})
    out = {"old_limit": 5001, "additional_indices": [extra], "normalization": "a6077=1",
           "status": int(result.status), "message": result.message,
           "seconds": perf_counter() - started,
           "warning": "Numerical infeasibility alone is not an exact certificate."}
    if result.success:
        active = [j for j, x in enumerate(result.x) if x > 1e-9]
        parent = {j: j for j in active}

        def find(j):
            while parent[j] != j:
                parent[j] = parent[parent[j]]
                j = parent[j]
            return j

        for d, n in edges:
            i, j = index[d], index[n]
            if i in parent and j in parent and abs(result.x[i] - result.x[j]) <= 1e-8 * max(1, result.x[i], result.x[j]):
                parent[find(i)] = find(j)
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
        exact_matrix = sp.Matrix(len(primes), len(columns), lambda i, j: columns[j][i])
        kernel = exact_matrix.nullspace()
        out.update({"active_indices": len(active), "tight_groups": len(groups),
                    "kernel_dimension": len(kernel)})
        if len(kernel) == 1:
            ray = list(kernel[0])
            scale = lcm(*(int(x.q) for x in ray))
            integers = [int(x * scale) for x in ray]
            if integers[0] < 0:
                integers = [-x for x in integers]
            common = gcd(*integers)
            integers = [x // common for x in integers]
            assert all(x > 0 for x in integers)
            coefficients = {ns[j]: integers[g] for g, group in enumerate(groups) for j in group}
            total = defaultdict(int)
            for n, a in coefficients.items():
                assert all(coefficients.get(d, 0) >= a for d in divisors(n))
                for p, e in vectors[n].items():
                    total[p] += a * e
            assert all(e == 0 for e in total.values())
            out.update({"coefficients": dict(sorted(coefficients.items())),
                        "maximum_coefficient": max(coefficients.values()),
                        "total_multiplicity": sum(coefficients.values()),
                        "exactly_verified": True})
    (HERE / "single_coordinate_result.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "coefficients"}, indent=2))


if __name__ == "__main__":
    main()
