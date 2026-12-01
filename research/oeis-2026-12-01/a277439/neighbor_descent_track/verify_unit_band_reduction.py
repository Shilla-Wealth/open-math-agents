"""Exact finite audit of written unit-band reductions, not a search."""

from pathlib import Path
import json

from verify_neighbor_descent import children, c_vector, is_prime, S_vector


def main():
    upper_pairs = five_pairs = 0
    five_nonzero = {"source": 0, "coefficient2": 0, "coefficient4": 0}
    valuation_values = {}
    primes = [p for p in range(3, 668, 2) if is_prime(p)]
    for n in range(4, 2002, 2):
        a = set(children(n))
        if not a:
            continue
        M = max(a)
        v = S_vector(n)
        for p in primes:
            if p > M:
                break
            if M >= 49 and not is_prime(M) and M < 3 * p:
                assert not (p in a and (2 * p - 1 in a or 2 * p + 1 in a))
                present = bool(a & {p, 2 * p - 1, 2 * p + 1})
                assert (v.get(p, 0) != 0) == present
                upper_pairs += 1
            if p < 11 or M >= 5 * p or n + 1 >= p * p:
                continue
            source = a & {p, 3 * p}
            second = a & {2 * p - 1, 2 * p + 1}
            fourth = a & {4 * p - 3, 4 * p - 1, 4 * p + 1, 4 * p + 3}
            assert sum(bool(t) for t in (source, second, fourth)) <= 1
            assert len(fourth) <= 1
            present = bool(source or second or fourth)
            assert (v.get(p, 0) != 0) == present
            expected = sum(c_vector(d).get(p, 0) for d in source | second | fourth)
            assert expected == v.get(p, 0)
            five_pairs += 1
            if source:
                five_nonzero["source"] += 1
            if second:
                five_nonzero["coefficient2"] += 1
            if fourth:
                five_nonzero["coefficient4"] += 1
            valuation_values[str(v.get(p, 0))] = valuation_values.get(str(v.get(p, 0)), 0) + 1
    result = {
        "status": "Exact audit of written band noncancellation theorems; unrestricted descent remains open",
        "even_root_ceiling": 2000,
        "original_conjecture_range_extended": False,
        "upper_band_prime_root_pairs": upper_pairs,
        "five_band_prime_root_pairs": five_pairs,
        "five_band_selected_types": five_nonzero,
        "five_band_coordinate_values": valuation_values,
        "failures": [],
    }
    Path(__file__).with_name("unit_band_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
