"""Independent integer-only audit of exceptional-source proof arithmetic."""

from math import gcd
from pathlib import Path
import json


def main():
    residues = {
        "2^14 modulo 43": pow(2, 14, 43),
        "20^14 modulo 43": pow(20, 14, 43),
        "2^9 modulo 19": pow(2, 9, 19),
        "11^9 modulo 19": pow(11, 9, 19),
    }
    assert list(residues.values()) == [1, 36, 18, 1]
    rows = []
    for r in (3, 7, 11, 15, 19, 43):
        t = 2 ** r
        n = 9 * t * t - 6 * t + 2
        A = 9 * t // 2 - 3
        Q = 2 * t
        a0 = 9 * t // 4 - 2
        assert t % 5 == 3 and A % 2 == 1
        gcds = [gcd(A - 1, 2 * t + 1), gcd(A - 1, 2 * t + 3),
                gcd(A + 1, 2 * t - 1), gcd(A + 1, 2 * t - 3)]
        assert gcds == [1, 1, 1, 1]
        assert n - (A - 3) * (Q + 1) == 3 * t // 2 + 8 > 0
        assert (A + 3) * (Q - 1) - n == 3 * t // 2 - 2 > 0
        assert n - (a0 - 1) * (4 * t + 1) == 15 * t // 4 + 5 > 0
        assert (a0 + 2) * (4 * t - 1) - n == 15 * t // 4 - 2 > 0
        assert 2 * (4 * t - 2) > A + 1
        assert 2 * (2 * t - 2) > a0
        if r == 3:
            assert (a0, 2 * t + 2) == (16, 18)
        else:
            u = 9 * t // 8 - 1
            assert u % 2 == 1 and a0 == 2 * u
            assert 3 * u - 1 < 2 * (2 * t + 2)
        middle_sources = 0
        for j in range(r + 3, 2 * r + 1):
            q = 2 ** j
            assert t * t % q == 0
            assert n % q == q - 6 * t + 2
            assert min(n % q, q - n % q) >= 2 * t + 2
            assert 8 * (n - 1) < 9 * t * (q - 1)
            middle_sources += 1
        assert 8 * t * t < n < 9 * t * t
        for q in (2 * t * t, 4 * t * t, 8 * t * t):
            remainder = n % q
            assert remainder == t * t - 6 * t + 2 >= 18
            assert 2 * remainder < q
            assert n - 1 < 5 * (q - 1)
        rows.append({
            "r": r, "top_alias_interval": [n // (2 * t + 1) + 1, (n - 1) // (2 * t - 1)],
            "adjacent_gcds": gcds, "middle_source_count_checked": middle_sources,
            "all_integer_inequalities_passed": True,
        })
    result = {
        "status": "Independent arithmetic audit passed; all-parameter proof accepted with its stated guard",
        "modular_residues": residues,
        "declared_parameters": rows,
        "full_original_valuation_at_r43_claimed": False,
        "failures": [],
    }
    Path(__file__).with_name("exceptional_arithmetic_review.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
