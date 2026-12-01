"""Independent standard-library audit of the finite monotone-unit dual.

No discovery evaluator, matrix builder, numerical solver, or author
verification routine is imported. All columns are reconstructed by
memoized trial-divisor canonical recursion.
"""

from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
CERTIFICATE = HERE.parent / "actual_integer_lattice_track" / "monotone_dual_certificate.json"


@cache
def proper(n):
    result = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            result.add(d)
            result.add(n // d)
    return tuple(sorted(result))


def factor(n):
    result = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            result[d] = result.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


@cache
def canonical(n):
    result = factor(n)
    for root_neighbor in (n - 1, n + 1):
        for child in proper(root_neighbor):
            assert child < n
            for p, e in canonical(child).items():
                result[p] = result.get(p, 0) - e
                if not result[p]:
                    del result[p]
    return result


@cache
def literal(n):
    result = Fraction(n)
    for root_neighbor in (n - 1, n + 1):
        for child in proper(root_neighbor):
            result /= literal(child)
    return result


def main():
    raw = CERTIFICATE.read_bytes()
    cert = json.loads(raw)
    limit = cert["limit"]
    assert type(limit) is int and limit == 5001
    indices = list(range(3, limit + 1, 2))
    assert len(indices) == 2500
    index_set = set(indices)
    weights = {}
    for p_text, weight in cert["prime_weights"].items():
        p = int(p_text)
        assert str(p) == p_text
        assert 2 <= p <= limit and factor(p) == {p: 1}
        assert type(weight) is int and weight != 0
        weights[p] = weight
    assert len(weights) == 144
    assert any(w < 0 for w in weights.values())
    assert any(w > 0 for w in weights.values())

    outflow = dict.fromkeys(indices, 0)
    inflow = dict.fromkeys(indices, 0)
    edges = set()
    total_flow = 0
    for row in cert["divisor_flows"]:
        assert isinstance(row, list) and len(row) == 3
        d, m, mu = row
        assert all(type(z) is int for z in row)
        assert d in index_set and m in index_set
        assert 1 < d < m and m % d == 0 and mu > 0
        assert (d, m) not in edges
        edges.add((d, m))
        outflow[d] += mu
        inflow[m] += mu
        total_flow += mu
    assert len(edges) == 441

    rows = []
    columns_for_hash = []
    prime_support = set()
    for n in indices:
        vector = canonical(n)
        prime_support.update(vector)
        value = sum(weights.get(p, 0) * e for p, e in vector.items())
        slack = value - outflow[n] + inflow[n]
        assert slack >= 974
        assert value == slack + outflow[n] - inflow[n]
        rows.append({"n": n, "lambda_column": value, "outflow": outflow[n], "inflow": inflow[n], "slack": slack})
        columns_for_hash.append([n, sorted(vector.items())])
    minimum = min(row["slack"] for row in rows)
    assert minimum == cert["minimum_slack"] == 974
    assert sum(outflow.values()) == sum(inflow.values()) == total_flow
    assert sum(row["lambda_column"] for row in rows) == sum(row["slack"] for row in rows)

    literal_checks = []
    for n in (9, 45, 99, 723, 1455, 5001):
        reconstructed = Fraction(1)
        for p, e in canonical(n).items():
            reconstructed *= Fraction(p) ** e
        assert reconstructed == literal(n)
        literal_checks.append({
            "n": n,
            "numerator_bits": reconstructed.numerator.bit_length(),
            "denominator_bits": reconstructed.denominator.bit_length(),
            "literal_fraction_agrees": True,
        })
    result = {
        "status": "Independent exact finite dual audit passed",
        "certificate": str(CERTIFICATE.relative_to(HERE.parent)),
        "certificate_sha256": sha256(raw).hexdigest(),
        "limit": limit,
        "odd_column_count": len(indices),
        "canonical_prime_row_count": len(prime_support),
        "nonzero_prime_weight_count": len(weights),
        "positive_divisor_flow_count": len(edges),
        "total_flow": total_flow,
        "minimum_slack": minimum,
        "minimum_slack_indices": [row["n"] for row in rows if row["slack"] == minimum],
        "maximum_slack": max(row["slack"] for row in rows),
        "canonical_columns_sha256": sha256(json.dumps(columns_for_hash, separators=(",", ":")).encode()).hexdigest(),
        "literal_checks": literal_checks,
        "all_column_checks": rows,
        "claim": "No nonzero nonnegative real divisor-monotone vector supported on odd indices 3 through 5001 lies in the canonical valuation-matrix kernel.",
        "unit_product_consequence": "No such nonzero vector with rational exponents has unit product; this includes integer exponents and divisor-closed binary sets.",
        "not_claimed": ["arbitrary real-exponent unit products", "nonintegrality", "a uniform extension beyond 5001", "a complete A277439 proof"],
        "failures": [],
    }
    (HERE / "monotone_dual_review.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("all_column_checks", "literal_checks")}, indent=2))


if __name__ == "__main__":
    main()
