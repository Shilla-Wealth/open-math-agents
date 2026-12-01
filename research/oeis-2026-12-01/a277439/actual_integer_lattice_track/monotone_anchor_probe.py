#!/usr/bin/env python3
"""Try the existing5001 monotone cone plus one known actual H2 product.

The only added principal ideal is the already studied D(18231)=S(18230).
No new consecutive prefix is constructed. Numerical feasibility is only
a proposal; an integer relation must pass exact valuation and order checks.
"""

from collections import defaultdict
from importlib.util import spec_from_file_location, module_from_spec
from math import gcd, isqrt, lcm
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import sympy as sp


HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def proper_divisors(n):
    out = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            out.update((d, n // d))
    return sorted(out)


def main():
    limit, anchor = 5001, 18231
    spec = spec_from_file_location("odd_vectors", BASE / "integrality_track/odd_unit_milp.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    vectors = module.build_vectors(limit)
    # The new column is evaluated recursively from the canonical recurrence,
    # rather than by enlarging the consecutive vector table.
    from functools import cache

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
            for d in proper_divisors(m):
                for p, e in value(d).items():
                    result[p] -= e
        return {p: e for p, e in result.items() if e}

    anchor_indices = proper_divisors(anchor)
    assert anchor_indices == [3, 59, 103, 177, 309, 6077]
    target = defaultdict(int)
    for n in anchor_indices:
        for p, e in value(n).items():
            target[p] += e
    target = {p: e for p, e in target.items() if e}
    ns = sorted(vectors)
    index = {n: j for j, n in enumerate(ns)}
    primes = sorted(set(target) | {p for n in ns for p in vectors[n]})
    pi = {p: i for i, p in enumerate(primes)}
    rr, cc, vv = [], [], []
    for n, j in index.items():
        for p, e in vectors[n].items():
            rr.append(pi[p]); cc.append(j); vv.append(e)
    matrix = coo_matrix((vv, (rr, cc)), shape=(len(primes), len(ns))).tocsr()
    edges = [(index[d], index[n]) for d in ns for n in range(3 * d, limit + 1, 2 * d)]
    rr, cc, vv = [], [], []
    for i, (d, n) in enumerate(edges):
        rr.extend((i, i)); cc.extend((d, n)); vv.extend((-1, 1))
    closure = coo_matrix((vv, (rr, cc)), shape=(len(edges), len(ns))).tocsr()
    started = perf_counter()
    result = linprog(np.zeros(len(ns)), A_eq=matrix,
                     b_eq=np.array([-target.get(p, 0) for p in primes], dtype=float),
                     A_ub=closure, b_ub=np.zeros(len(edges)), bounds=(0, None),
                     method="highs", options={"time_limit": 60})
    out = {"old_cone_limit": limit, "anchor_root": anchor - 1, "anchor_neighbor": anchor,
           "anchor_indices": anchor_indices, "anchor_prime_exponents": target,
           "status": int(result.status), "message": result.message,
           "seconds": perf_counter() - started,
           "warning": "The anchored result concerns integer divisor-monotone coefficients after exact reconstruction, not binary coefficients or an original unit product."}
    if result.success:
        active = [j for j, x in enumerate(result.x) if x > 1e-9]
        parent = {j: j for j in active}

        def find(j):
            while parent[j] != j:
                parent[j] = parent[parent[j]]
                j = parent[j]
            return j

        for d, n in edges:
            if d in parent and n in parent and abs(result.x[d] - result.x[n]) <= 1e-8 * max(1, abs(result.x[d]), abs(result.x[n])):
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
        columns.append([target.get(p, 0) for p in primes])
        exact_matrix = sp.Matrix(len(primes), len(columns), lambda i, j: columns[j][i])
        kernel = exact_matrix.nullspace()
        out.update({"active_old_indices": len(active), "tight_groups": len(groups),
                    "exact_kernel_dimension": len(kernel)})
        if len(kernel) == 1:
            ray = list(kernel[0])
            scale = lcm(*(int(x.q) for x in ray))
            integers = [int(x * scale) for x in ray]
            if integers[-1] < 0:
                integers = [-x for x in integers]
            common = gcd(*integers)
            integers = [x // common for x in integers]
            assert all(x > 0 for x in integers)
            coefficients = defaultdict(int)
            for g, group in enumerate(groups):
                for j in group:
                    coefficients[ns[j]] += integers[g]
            for n in anchor_indices:
                coefficients[n] += integers[-1]
            total = defaultdict(int)
            for n, a in coefficients.items():
                assert a > 0
                assert all(coefficients.get(d, 0) >= a for d in proper_divisors(n))
                for p, e in value(n).items():
                    total[p] += a * e
            assert all(e == 0 for e in total.values())
            out.update({"coefficients": dict(sorted(coefficients.items())),
                        "anchor_multiplicity": integers[-1], "maximum_coefficient": max(coefficients.values()),
                        "total_multiplicity": sum(coefficients.values()), "exactly_verified": True,
                        "nonbinary": True})
    (HERE / "monotone_anchor_result.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
