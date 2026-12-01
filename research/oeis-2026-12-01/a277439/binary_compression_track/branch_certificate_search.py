#!/usr/bin/env python3
"""Extract an exact binary branching certificate after valid rounding cuts."""

from pathlib import Path
from time import perf_counter
import argparse
import json

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

from rounded_capacity_proof import original_rows, rounded_row, integer_certificate


HERE = Path(__file__).resolve().parent


def compact_certificate(data):
    """Retain only cuts actually used by the two leaf certificates."""
    original_count = data["base_row_count"] - len(data["cuts"])
    used = set()

    def collect(node):
        if "certificate" in node:
            used.update(i for i, _ in node["certificate"]["weights"])
        else:
            collect(node["zero"])
            collect(node["one"])

    collect(data["tree"])
    todo = list(used)
    while todo:
        i = todo.pop()
        if original_count <= i < data["base_row_count"]:
            source = data["cuts"][i - original_count]["source"]
            if source not in used:
                used.add(source)
                todo.append(source)
    keep = sorted(i for i in used if original_count <= i < data["base_row_count"])
    mapping = {old: original_count + i for i, old in enumerate(keep)}
    # Row numbers beyond the base are branch constraints at their depth.
    def mapped(i):
        if i >= data["base_row_count"]:
            return i - len(data["cuts"]) + len(keep)
        return mapping.get(i, i)

    cuts = []
    for old in keep:
        cut = dict(data["cuts"][old - original_count])
        cut["source"] = mapped(cut["source"])
        cuts.append(cut)

    def remap(node):
        if "certificate" in node:
            certificate = dict(node["certificate"])
            certificate["weights"] = [[mapped(i), w] for i, w in certificate["weights"]]
            return {"certificate": certificate}
        return {"branch_variable": node["branch_variable"],
                "zero": remap(node["zero"]), "one": remap(node["one"])}

    return {"seed": data["seed"], "limit": data["limit"], "blocks": data["blocks"],
            "cuts": cuts, "tree": remap(data["tree"]),
            "base_row_count": original_count + len(cuts),
            "claim": "No disjoint collection from this declared block pool repairs seed 99 to an integer.",
            "range_extension": False,
            "scope_warning": "Not a proof for all odd binary subsets through 5001 or for the unrestricted A277439 target."}


def run(seconds, max_nodes):
    data = json.loads((HERE / "seed99_rounded_certificate.json").read_text())
    rows, _ = original_rows(data["blocks"], data["seed"])
    for desc in data["cuts"]:
        rows.append({"kind": "rounding", **rounded_row(rows[desc["source"]], desc["divisor"], desc["round_down"])})
    size = len(data["blocks"])
    base_rows = len(rows)
    start = perf_counter()
    stats = {"nodes": 0, "leaves": 0, "branches": 0, "max_depth": 0}

    def search(extra, fixed):
        if perf_counter() - start > seconds or stats["nodes"] >= max_nodes:
            raise TimeoutError("Bounded exact-certificate discovery budget reached")
        stats["nodes"] += 1
        stats["max_depth"] = max(stats["max_depth"], len(extra))
        current = rows + extra
        A = csr_matrix(np.asarray([r["a"] for r in current], dtype=float))
        b = np.asarray([r["b"] for r in current], dtype=float)
        result = linprog(np.zeros(size), A_ub=-A, b_ub=-b, bounds=(0, 1), method="highs")
        if result.status == 2:
            certificate = integer_certificate(current)
            if certificate is None:
                raise RuntimeError("No exact integer certificate was obtained at a numerical-infeasible leaf")
            stats["leaves"] += 1
            return {"certificate": certificate}
        if not result.success:
            raise RuntimeError(result.message)
        fractions = [(abs(float(x) - 0.5), j) for j, x in enumerate(result.x)
                     if j not in fixed and 1e-7 < x < 1 - 1e-7]
        if not fractions:
            binary = [int(round(float(x))) for x in result.x]
            assert all(sum(a * x for a, x in zip(row["a"], binary)) >= row["b"] for row in current)
            raise RuntimeError("Exact integral witness found: " + repr(binary))
        _, j = min(fractions)
        stats["branches"] += 1
        a = [0] * size
        a[j] = -1
        zero = search(extra + [{"a": a, "b": 0}], fixed | {j})
        a = [0] * size
        a[j] = 1
        one = search(extra + [{"a": a, "b": 1}], fixed | {j})
        return {"branch_variable": j, "zero": zero, "one": one}

    try:
        tree = search([], set())
        status = "complete exact certificate"
    except (TimeoutError, RuntimeError) as exc:
        tree = None
        status = str(exc)
    output = {"seed": data["seed"], "limit": data["limit"], "blocks": data["blocks"],
              "cuts": data["cuts"], "tree": tree, "statistics": stats,
              "base_row_count": base_rows, "status": status,
              "elapsed_seconds": perf_counter() - start,
              "warning": "Only a complete tree whose integer certificates replay exactly proves infeasibility."}
    (HERE / "seed99_branch_certificate.json").write_text(json.dumps(output, indent=2) + "\n")
    if tree is not None:
        (HERE / "seed99_capacity_certificate.json").write_text(
            json.dumps(compact_certificate(output), indent=2) + "\n")
    print(json.dumps({k: v for k, v in output.items() if k not in ("blocks", "cuts", "tree")}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=90.)
    parser.add_argument("--max-nodes", type=int, default=1000)
    args = parser.parse_args()
    run(args.seconds, args.max_nodes)
