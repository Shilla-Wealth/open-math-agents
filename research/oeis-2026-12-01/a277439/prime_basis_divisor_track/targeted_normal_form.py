"""One fixed falsification test of divisor-product residual inequalities.

No extension of the original-conjecture scan.  The declared cap is 2001.
All arithmetic is integral; no optimizer or floating-point decisions.
"""

from collections import defaultdict
from pathlib import Path
import json


def canonical_columns(limit):
    spf = list(range(limit + 1))
    for p in range(2, limit + 1):
        if spf[p] == p:
            for m in range(p * p, limit + 1, p):
                if spf[m] == m:
                    spf[m] = p
    divisor_products = [defaultdict(int) for _ in range(limit + 2)]
    columns = [{} for _ in range(limit + 1)]
    omega = [0] * (limit + 1)
    for n in range(2, limit + 1):
        source = defaultdict(int)
        m = n
        while m > 1:
            source[spf[m]] += 1
            omega[n] += 1
            m //= spf[m]
        for neighbor in (n - 1, n + 1):
            for p, e in divisor_products[neighbor].items():
                source[p] -= e
        columns[n] = {p: e for p, e in source.items() if e}
        for multiple in range(2 * n, limit + 2, n):
            for p, e in columns[n].items():
                divisor_products[multiple][p] += e
    return spf, omega, columns, divisor_products


def main():
    cap = 2001
    spf, omega, columns, products = canonical_columns(cap)
    weights = {2: 1}
    for p in range(3, cap + 1, 2):
        if spf[p] == p:
            assert columns[p][p] == 1 and max(columns[p]) == p
            weights[p] = -sum(e * weights[q] for q, e in columns[p].items() if q != p)
    residual = lambda v: sum(e * weights[p] for p, e in v.items())
    term_residuals = [residual(v) for v in columns]
    product_residuals = [residual(v) for v in products[:cap + 1]]
    positives = [m for m in range(3, cap + 1, 2) if product_residuals[m] > 0]
    deep_zeros = [m for m in range(3, cap + 1, 2)
                  if omega[m] >= 3 and product_residuals[m] == 0]
    composite_term_zeros = [m for m in range(3, cap + 1, 2)
                           if spf[m] != m and term_residuals[m] == 0]
    result = {
        "cap": cap,
        "purpose": "Falsify the precise claim T(D(m))<=0 for odd m, strict for Omega(m)>=3, using the odd-prime c-basis residual.",
        "definition": "T(2)=1, T(c(p))=0 for odd prime p; unique integer additive homomorphism.",
        "first_positive_divisor_product": positives[0] if positives else None,
        "first_deep_zero_divisor_product": deep_zeros[0] if deep_zeros else None,
        "first_zero_odd_composite_term": composite_term_zeros[0] if composite_term_zeros else None,
        "samples": [],
        "status": "Finite falsification check only; no universal inequality is assumed.",
    }
    selected = {9, 15, 25, 27, 45, 49, 99, 125, 165, 243, 723}
    selected.update(x for x in [result["first_positive_divisor_product"],
                               result["first_deep_zero_divisor_product"],
                               result["first_zero_odd_composite_term"]] if x is not None)
    for m in sorted(selected):
        result["samples"].append({"m": m, "Omega": omega[m],
                                   "T_c": term_residuals[m],
                                   "T_D": product_residuals[m],
                                   "D_prime_exponents": dict(sorted((p, e) for p, e in products[m].items() if e))})
    here = Path(__file__).resolve().parent
    (here / "targeted_normal_form_results.json").write_text(json.dumps(result, indent=2) + "\n")
    # Specialize the same declared prefix; this is not another interval scan.
    def factor(m):
        out = defaultdict(int)
        while m > 1:
            out[spf[m]] += 1
            m //= spf[m]
        return dict(out)

    h2_roots, zero_roots = [], []
    for n in range(4, cap, 2):
        fs = [factor(n - 1), factor(n + 1)]
        composite = [m for m in (n - 1, n + 1) if spf[m] != m]
        if not composite or any(max(factor(m)) ** 2 >= n + 1 for m in composite):
            continue
        h2_roots.append(n)
        if product_residuals[n - 1] + product_residuals[n + 1] == 0:
            zero_roots.append({"n": n, "factors": fs,
                               "T_D_lower": product_residuals[n - 1],
                               "T_D_upper": product_residuals[n + 1]})
    specialization = {
        "scope": "H2 specialization of the same declared 2001 prefix; no expansion",
        "cap": cap,
        "H2_even_nontwins": len(h2_roots),
        "zero_residual_roots": zero_roots,
        "status": "Finite observations only; T(S(10))=0 already prevents a universal scalar nonvanishing claim.",
    }
    assert len(h2_roots) == 161 and [r["n"] for r in zero_roots] == [10]
    (here / "h2_normal_form_fixed_prefix.json").write_text(json.dumps(specialization, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "samples"}, indent=2))
    print(json.dumps([r for r in result["samples"] if r["m"] in {
        result["first_positive_divisor_product"], result["first_deep_zero_divisor_product"],
        result["first_zero_odd_composite_term"]}], indent=2))


if __name__ == "__main__":
    main()
