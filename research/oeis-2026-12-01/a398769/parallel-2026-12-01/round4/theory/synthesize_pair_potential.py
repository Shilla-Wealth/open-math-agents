#!/usr/bin/env python3
"""Search for a rational adjacent-digit potential proving a 3-adic bound.

The LP is exploratory.  A floating-point feasible output is NOT a proof.
Exact Fraction checks distinguish a verified rational certificate from an
approximate solver result.  No statement of A398769 is modified.
"""

from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction
import json
from pathlib import Path



START = -1


class Model:
    def __init__(self):
        self.names = []
        self.index = {}
        self.rows = []
        self.bounds = []
        self.labels = []

    def var(self, name):
        if name not in self.index:
            self.index[name] = len(self.names)
            self.names.append(name)
        return self.index[name]

    def row(self, terms, bound, label):
        row = {}
        for name, coefficient in terms:
            i = self.var(name)
            row[i] = row.get(i, 0) + coefficient
        row = {i: c for i, c in row.items() if c}
        self.rows.append(row)
        self.bounds.append(bound)
        self.labels.append(label)

    def sparse(self):
        from scipy.sparse import coo_matrix
        ri, ci, values = [], [], []
        for j, row in enumerate(self.rows):
            for i, c in row.items():
                ri.append(j); ci.append(i); values.append(c)
        return coo_matrix((values, (ri, ci)), shape=(len(self.rows), len(self.names))).tocsr()


def edge(previous, digit):
    return f"edge:{previous}:{digit}"


def terminal(previous):
    return f"terminal:{previous}"


def build(domain):
    model = Model()
    delta = model.var("delta")

    def allowed(phase):
        if phase == 0:
            return (1, 3, 7, 9)
        if domain == "negative_mod20" and phase == 1:
            return (1, 3, 5, 7, 9)
        return range(10)

    def next_phase(phase):
        return min(phase + 1, 2)

    def accepting(phase, last):
        return last > 0 and phase >= (2 if domain == "negative_mod20" else 1)

    # State for the product transducer: phase, carry, previous input digit,
    # previous output digit.  Digits are read from units toward the front.
    initial = (0, 0, START, START)
    queue, seen = deque([initial]), {initial}
    states = []
    while queue:
        state = queue.popleft(); states.append(state)
        phase, carry, p, q = state
        hs = f"growth:{state}"
        for digit in allowed(phase):
            value = 3 * digit + carry
            out, nc = value % 10, value // 10
            ns = (next_phase(phase), nc, digit, out)
            hn = f"growth:{ns}"
            model.row([(edge(q, out), -1), (edge(p, digit), 1),
                       (hn, 1), (hs, -1)], 0,
                      f"growth edge {state} input {digit}")
            if ns not in seen:
                seen.add(ns); queue.append(ns)
        if accepting(phase, p):
            # The final carry is one extra output digit, if nonzero.
            terms = [("delta", 1), (hs, -1), (f"growth:{initial}", 1),
                     (terminal(p), 1)]
            if carry:
                terms += [(edge(q, carry), -1), (terminal(carry), -1)]
            else:
                terms += [(terminal(q), -1)]
            model.row(terms, 0, f"growth terminal {state}")

    # Lower bound Phi(n)>=1 on the same digit domain.
    low_initial = (0, START)
    queue, seen = deque([low_initial]), {low_initial}
    while queue:
        state = queue.popleft(); phase, p = state
        ls = f"lower:{state}"
        for digit in allowed(phase):
            ns = (next_phase(phase), digit)
            model.row([(edge(p, digit), -1), (f"lower:{ns}", 1), (ls, -1)],
                      0, f"lower edge {state} input {digit}")
            if ns not in seen:
                seen.add(ns); queue.append(ns)
        if accepting(phase, p):
            model.row([(terminal(p), -1), (ls, -1), (f"lower:{low_initial}", 1)],
                      -1, f"lower terminal {state}")

    # Upper bound Phi(A)<=sum_digits(A) for the {1,3} sublanguage.
    up_initial = (0, START)
    queue, seen = deque([up_initial]), {up_initial}
    while queue:
        state = queue.popleft(); phase, p = state
        us = f"upper:{state}"
        for digit in (1, 3):
            ns = (next_phase(phase), digit)
            model.row([(edge(p, digit), 1), (f"upper:{ns}", -1), (us, 1)],
                      digit, f"upper edge {state} input {digit}")
            if ns not in seen:
                seen.add(ns); queue.append(ns)
        if accepting(phase, p):
            model.row([(terminal(p), 1), (us, 1), (f"upper:{up_initial}", -1)],
                      0, f"upper terminal {state}")
    return model, delta, states


def rational_check(model, vector):
    rational = [Fraction(float(x)).limit_denominator(10**7) for x in vector]
    failures = []
    for j, (row, bound) in enumerate(zip(model.rows, model.bounds)):
        left = sum((coefficient * rational[i] for i, coefficient in row.items()), Fraction())
        if left > bound:
            failures.append({"index": j, "label": model.labels[j],
                             "excess": str(left - bound)})
    return rational, failures


def main():
    import numpy as np
    from scipy.optimize import linprog
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domain", choices=("coprime10", "negative_mod20"), default="coprime10")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    model, delta, states = build(args.domain)
    objective = np.zeros(len(model.names)); objective[delta] = -1
    result = linprog(objective, A_ub=model.sparse(), b_ub=np.array(model.bounds, dtype=float),
                     bounds=[(None, None)] * len(model.names), method="highs")
    output = {"domain": args.domain, "variables": len(model.names),
              "inequalities": len(model.rows), "growth_states": len(states),
              "solver_status": result.message, "success": bool(result.success)}
    if result.success:
        rational, failures = rational_check(model, result.x)
        output.update({"maximum_delta_float": float(result.x[delta]),
                       "rational_delta": str(rational[delta]),
                       "exact_primal_verified": not failures,
                       "exact_primal_failures": failures[:10],
                       "rational_solution": {n: str(v) for n, v in zip(model.names, rational) if v}})
        # scipy's minimization dual multipliers are nonpositive.  For a
        # certificate of delta<=U, take their negatives: y*A=e_delta.
        dual = [Fraction(float(-x)).limit_denominator(10**7) for x in result.ineqlin.marginals]
        totals = [Fraction() for _ in model.names]
        upper = Fraction()
        for y, row, bound in zip(dual, model.rows, model.bounds):
            upper += y * bound
            for i, c in row.items(): totals[i] += y * c
        valid = all(y >= 0 for y in dual) and all(
            v == (1 if i == delta else 0) for i, v in enumerate(totals))
        output.update({"exact_dual_verified": valid,
                       "exact_delta_upper_bound": str(upper),
                       "dual_certificate": [{"index": i, "weight": str(y), "label": model.labels[i]}
                                            for i, y in enumerate(dual) if y]})
    if args.output:
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({k: v for k, v in output.items()
                      if k not in ("rational_solution", "dual_certificate")}, indent=2))


if __name__ == "__main__":
    main()
