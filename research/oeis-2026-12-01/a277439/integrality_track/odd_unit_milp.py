"""Targeted binary odd-index unit/integrality relation probe.

SciPy/HiGHS only proposes a witness. Every proposed witness is checked by
integer prime-exponent summation. Infeasibility is only a finite solver
result, not a global mathematical noncancellation theorem.
"""
from argparse import ArgumentParser
from collections import defaultdict
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, vstack


def build_vectors(limit):
    spf = list(range(limit + 2))
    for p in range(2, limit + 2):
        if spf[p] == p:
            for k in range(p * p, limit + 2, p):
                if spf[k] == k:
                    spf[k] = p
    denominator = [dict() for _ in range(limit + 2)]
    vectors = {}
    for n in range(2, limit + 1):
        x, c = n, {}
        while x > 1:
            p = spf[x]
            c[p] = c.get(p, 0) + 1
            x //= p
        for d in (denominator[n - 1], denominator[n + 1]):
            for p, e in d.items():
                c[p] = c.get(p, 0) - e
                if c[p] == 0:
                    del c[p]
        if n % 2:
            vectors[n] = c
        for m in range(2 * n, limit + 2, n):
            for p, e in c.items():
                denominator[m][p] = denominator[m].get(p, 0) + e
                if denominator[m][p] == 0:
                    del denominator[m][p]
    return vectors


def forced_zero_pruning(vectors, integral=False):
    active = set(vectors)
    rounds = []
    while True:
        rows = defaultdict(list)
        for n in active:
            for p, e in vectors[n].items():
                rows[p].append((n, e))
        forced = set()
        for row in rows.values():
            all_negative = all(e < 0 for _, e in row)
            all_positive = all(e > 0 for _, e in row)
            if all_negative or (all_positive and not integral):
                forced.update(n for n, _ in row)
        if not forced:
            return sorted(active), rounds
        active.difference_update(forced)
        rounds.append(len(forced))


def solve(limit, seconds, integral=False, closed=False, objective="min", bound=1, display=False):
    started = perf_counter()
    vectors = build_vectors(limit)
    indices, pruning = forced_zero_pruning(vectors, integral)
    primes = sorted({p for n in indices for p in vectors[n]})
    prime_row = {p: i for i, p in enumerate(primes)}
    column = {n: i for i, n in enumerate(indices)}
    row, col, val = [], [], []
    for j, n in enumerate(indices):
        for p, e in vectors[n].items():
            row.append(prime_row[p]); col.append(j); val.append(e)
    matrix = coo_matrix((val, (row, col)), shape=(len(primes), len(indices)), dtype=np.float64).tocsr()
    rows = [matrix, coo_matrix(np.ones((1, len(indices)))).tocsr()]
    lower = [np.zeros(len(primes)), np.array([1.0])]
    upper = [np.full(len(primes), np.inf if integral else 0.0), np.array([np.inf])]
    closed_count = 0
    if closed:
        cr, cc, cv = [], [], []
        for n in indices:
            for d in range(3, n, 2):
                if n % d == 0:
                    cr.append(closed_count); cc.append(column[n]); cv.append(1)
                    if d in column:
                        cr.append(closed_count); cc.append(column[d]); cv.append(-1)
                    closed_count += 1
        rows.append(coo_matrix((cv, (cr, cc)), shape=(closed_count, len(indices))).tocsr())
        lower.append(np.full(closed_count, -np.inf)); upper.append(np.zeros(closed_count))
    constraints = LinearConstraint(vstack(rows).tocsc(), np.concatenate(lower), np.concatenate(upper))
    objective_vector = np.full(len(indices), {"min": 1.0, "max": -1.0, "zero": 0.0}[objective])
    result = milp(
        objective_vector, integrality=np.ones(len(indices)),
        bounds=Bounds(np.zeros(len(indices)), np.full(len(indices), bound)),
        constraints=constraints,
        options={"time_limit": seconds, "mip_rel_gap": 0.0, "disp": display},
    )
    output = {
        "limit": limit, "kind": "nontrivial integral product" if integral else "unit product",
        "divisor_closed": closed, "initial_odd_variables": len(vectors),
        "objective": objective,
        "coefficient_bound": bound,
        "remaining_variables": len(indices), "prime_rows": len(primes),
        "forced_zero_rounds": pruning, "closure_rows": closed_count,
        "status": int(result.status), "message": result.message,
        "seconds": perf_counter() - started,
        "warning": "Finite solver result only; every candidate witness is checked by exact integer prime exponents.",
    }
    if result.x is not None:
        multiplicities = {indices[i]: int(round(x)) for i, x in enumerate(result.x) if x > 0.5}
        chosen = sorted(multiplicities)
        sums = defaultdict(int)
        for n in chosen:
            for p, e in vectors[n].items(): sums[p] += multiplicities[n] * e
        sums = {p: e for p, e in sums.items() if e}
        valid = bool(chosen) and (all(e >= 0 for e in sums.values()) if integral else not sums)
        if closed:
            valid &= all(multiplicities.get(d, 0) >= multiplicities[n] for n in chosen for d in range(3, n, 2) if n % d == 0)
        valid &= all(0 < k <= bound for k in multiplicities.values())
        output["candidate"] = chosen
        output["candidate_multiplicities"] = multiplicities
        output["candidate_prime_exponents"] = sums
        output["exactly_verified"] = valid
        output["candidate_terms"] = [{"n": n, "multiplicity": multiplicities[n], "prime_exponents": vectors[n]} for n in chosen]
        assert valid, "Floating-point solver proposed an invalid exact witness"
    return output


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--limit", type=int, default=2001)
    parser.add_argument("--seconds", type=float, default=45)
    parser.add_argument("--integral", action="store_true")
    parser.add_argument("--closed", action="store_true")
    parser.add_argument("--objective", choices=("min", "max", "zero"), default="min")
    parser.add_argument("--bound", type=int, default=1)
    parser.add_argument("--display", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    answer = solve(args.limit, args.seconds, args.integral, args.closed, args.objective, args.bound, args.display)
    if args.output: args.output.write_text(json.dumps(answer, indent=2) + "\n")
    print(json.dumps({k: v for k, v in answer.items() if k != "candidate_terms"}))
