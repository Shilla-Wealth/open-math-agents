#!/usr/bin/env python3
"""One targeted falsification of an unguarded lower-source parity claim."""

from pathlib import Path
import importlib.util
import json


def main():
    here = Path(__file__).resolve().parent
    spec = importlib.util.spec_from_file_location("source_checks", here / "verify_sources.py")
    checks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checks)
    r = 15
    t = 2**r
    p = 3 * t - 1
    n = p * p + 1
    w = 3 * t // 2 - 1
    assert checks.factorization(p) == ((197, 1), (499, 1))
    assert checks.factorization(w) == ((23, 1), (2137, 1))
    top = checks.tau(w) - 1
    exact = checks.scalar_valuation(n)
    lower = exact - top
    assert exact == 785011 and lower == 785008 and lower % 2 == 0

    # An independent descending recurrence over F_2.  Every edge is
    # present in the closure, including both occurrences if the two
    # neighboring branches share a child.  This does not call the
    # scalar valuation function while propagating weights.
    nodes = {n}
    pending = [n]
    edge_count = 0
    while pending:
        k = pending.pop()
        ds = checks.children(k)
        edge_count += len(ds)
        assert all(d < k for d in ds)
        for d in ds:
            if d not in nodes:
                nodes.add(d)
                pending.append(d)
    weights = dict.fromkeys(nodes, 0)
    weights[n] = 1
    parity = 0
    for k in sorted(nodes, reverse=True):
        if weights[k]:
            parity ^= checks.ord2(k) & 1
            for d in checks.children(k):
                weights[d] ^= 1
    assert parity == exact % 2 == 1
    assert (parity - (top % 2)) % 2 == lower % 2 == 0
    result = {
        "scope": "Exactly r=15, a composite proposed p. This refutes an unguarded all-parameter parity claim, not the exceptional prime-family conjecture.",
        "r": r,
        "p": p,
        "p_factors": checks.factorization(p),
        "n": n,
        "w": w,
        "w_factors": checks.factorization(w),
        "top_source_from_proved_identity": top,
        "valuation_2": exact,
        "lower_aggregate": lower,
        "lower_aggregate_mod2": lower % 2,
        "source_DAG_mod2_audit": parity,
        "nodes": len(nodes),
        "edges_with_multiplicity": edge_count,
        "all_assertions_passed": True,
    }
    output = here / "parity_followup.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
