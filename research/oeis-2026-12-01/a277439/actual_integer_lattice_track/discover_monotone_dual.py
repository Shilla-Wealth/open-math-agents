#!/usr/bin/env python3
"""Propose an exact dual for the fixed divisor-monotone unit cone."""

from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack


HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def main():
    limit = 5001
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
    edges = [(d, n) for d in ns for n in range(3 * d, limit + 1, 2 * d)]
    rr, cc, vv = [], [], []
    for i, (d, n) in enumerate(edges):
        rr.extend((i, i)); cc.extend((index[d], index[n])); vv.extend((1, -1))
    B = coo_matrix((vv, (rr, cc)), shape=(len(edges), len(ns))).tocsr()
    matrix = hstack((-M.T, M.T, B.T), format="csr")
    objective = np.r_[np.ones(2 * len(primes)), np.zeros(len(edges))]
    started = perf_counter()
    result = linprog(objective, A_ub=matrix, b_ub=-np.ones(len(ns)),
                     bounds=(0, None), method="highs", options={"time_limit": 60})
    print({"status": int(result.status), "message": result.message,
           "elapsed_seconds": perf_counter() - started}, flush=True)
    assert result.success
    proposed_prime = result.x[:len(primes)] - result.x[len(primes):2 * len(primes)]
    proposed_edge = result.x[2 * len(primes):]
    certificate = None
    for scale in (10**3, 10**4, 10**5, 10**6, 10**8):
        weights = {p: int(round(float(w) * scale)) for p, w in zip(primes, proposed_prime)}
        flow = {edge: max(0, int(round(float(w) * scale))) for edge, w in zip(edges, proposed_edge)}
        slack = {n: sum(weights[p] * e for p, e in vectors[n].items()) for n in ns}
        for (d, n), mu in flow.items():
            slack[d] -= mu
            slack[n] += mu
        if min(slack.values()) > 0:
            certificate = {"limit": limit, "prime_weights": {p: w for p, w in weights.items() if w},
                           "divisor_flows": [[d, n, mu] for (d, n), mu in flow.items() if mu],
                           "minimum_slack": min(slack.values()), "scale": scale,
                           "prime_weights_all_nonnegative": all(w >= 0 for w in weights.values()),
                           "prime_weights_all_nonpositive": all(w <= 0 for w in weights.values()),
                           "claim": "No nonzero nonnegative divisor-monotone odd exponent vector supported through5001 has unit product.",
                           "warning": "Finite exact dual only; no symbolic continuation beyond the declared columns is asserted."}
            break
    assert certificate is not None
    (HERE / "monotone_dual_certificate.json").write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps({k: v for k, v in certificate.items() if k not in ("prime_weights", "divisor_flows")}, indent=2))
    print("prime weight sample", list(certificate["prime_weights"].items())[:30])
    print("nonzero flow count", len(certificate["divisor_flows"]))


if __name__ == "__main__":
    main()
