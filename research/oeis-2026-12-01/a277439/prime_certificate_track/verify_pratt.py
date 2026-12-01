"""Verify compact Lucas/Pratt certificates with Python integer arithmetic.

Verification does not use a primality oracle or third-party package. Optional
--generate uses SymPy only to discover factorizations; the resulting data is
then checked by the same independent verifier. This is not a Lean proof.
"""

from argparse import ArgumentParser
from math import gcd, prod
from pathlib import Path
import json


ROOTS = (40572470558401, 277491455519, 1816716189251)
HERE = Path(__file__).resolve().parent


def generate():
    from sympy import factorint

    nodes = {}

    def visit(n):
        if n in nodes:
            return
        if n == 2:
            nodes[n] = {"n": n, "base": None, "factors": []}
            return
        factors = sorted((int(q), int(e)) for q, e in factorint(n - 1).items())
        base = next(
            a for a in range(2, n)
            if pow(a, n - 1, n) == 1
            and all(gcd(pow(a, (n - 1) // q, n) - 1, n) == 1 for q, _ in factors)
        )
        for q, _ in factors:
            visit(q)
        nodes[n] = {"n": n, "base": base, "factors": factors}

    for n in ROOTS:
        visit(n)
    return {"roots": list(ROOTS), "nodes": [nodes[n] for n in sorted(nodes)]}


def verify(certificate):
    nodes = certificate["nodes"]
    assert len({node["n"] for node in nodes}) == len(nodes), "duplicate node"
    proved = set()
    modular_checks = 0
    details = []
    for node in sorted(nodes, key=lambda x: x["n"]):
        n, base, factors = node["n"], node["base"], node["factors"]
        assert type(n) is int and n >= 2
        if n == 2:
            assert base is None and factors == []
            proved.add(n)
            continue
        assert type(base) is int and 1 < base < n
        assert factors and len({q for q, _ in factors}) == len(factors)
        for q, exponent in factors:
            assert type(q) is int and q in proved and q < n
            assert type(exponent) is int and exponent > 0
        assert prod(q ** exponent for q, exponent in factors) == n - 1
        assert pow(base, n - 1, n) == 1
        modular_checks += 1
        residues = []
        for q, _ in factors:
            residue = pow(base, (n - 1) // q, n)
            # Stronger than the non-equality required by the full Lucas test.
            assert gcd(residue - 1, n) == 1
            modular_checks += 1
            residues.append({"q": q, "power_residue": residue})
        proved.add(n)
        details.append({"n": n, "base": base, "residues": residues})
    assert all(type(n) is int and n in proved for n in certificate["roots"])
    assert tuple(certificate["roots"]) == ROOTS
    return {
        "status": "Exact Lucas/Pratt certificate checks passed; not a Lean certificate",
        "root_primes": list(ROOTS),
        "certificate_nodes": len(proved),
        "modular_checks": modular_checks,
        "root_details": [d for d in details if d["n"] in ROOTS],
        "failures": [],
    }


def main():
    parser = ArgumentParser()
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    path = HERE / "pratt_certificates.json"
    if args.generate:
        certificate = generate()
        result = verify(certificate)
        path.write_text(json.dumps(certificate, indent=2) + "\n")
    else:
        result = verify(json.loads(path.read_text()))
    (HERE / "pratt_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "root_details"}, indent=2))


if __name__ == "__main__":
    main()
