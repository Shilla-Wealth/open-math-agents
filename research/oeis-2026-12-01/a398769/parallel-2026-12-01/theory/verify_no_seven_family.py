"""Structural checks of the proved pure-3/9 primitive family; no search."""
from pathlib import Path
import json


def v3(n):
    assert n > 0
    r = 0
    while n % 3 == 0:
        n //= 3
        r += 1
    return r


def main():
    results = []
    for r in range(2, 8):
        h = 3 ** (r - 2)
        t = 3 * h
        length = (t + 4) * h
        # Build by positional arithmetic, independent of the closed formula.
        digits = [9] * length
        positions = list(range(0, t * h, h))
        for i in positions:
            digits[i] = 3
        n = 0
        for digit in reversed(digits):
            n = 10 * n + digit
        modulus = 3 ** (r + 1)
        q = pow(10, h, modulus)
        formula_mod = (pow(10, length, modulus) - 1 -
                       6 * sum(pow(q, i, modulus) for i in range(t))) % modulus
        assert n % modulus == formula_mod == 2 * 3 ** r
        assert v3(n) == r
        assert length % 2 == 1
        assert digits.count(3) == t
        assert digits.count(9) == length - t
        digit_sum = sum(digits)
        assert digit_sum == 9 * h * (3 * h + 2)
        assert v3(digit_sum) == r
        product_exponent = digits.count(3) + 2 * digits.count(9)
        assert product_exponent == 6 * h * h + 5 * h
        gaps = [positions[i + 1] - positions[i] for i in range(t - 1)]
        gaps.append(length + positions[0] - positions[-1])
        # A unique cyclic marker forbids a nontrivial rotational symmetry.
        assert gaps.count(5 * h) == 1
        assert all(g == h for g in gaps[:-1])
        assert r < product_exponent + v3(digit_sum)
        results.append({
            "r": r, "spacing_h": h, "length": length,
            "count_3": t, "count_9": length - t,
            "digit_sum": digit_sum,
            "v3_n": r, "v3_sum": v3(digit_sum),
            "v3_product": product_exponent,
            "unique_cyclic_gap": 5 * h,
            "word_primitive_by_unique_gap": True,
            "counterexample": False,
        })
    output = {"method": "direct_word_construction_and_integer_arithmetic", "results": results}
    text = json.dumps(output, indent=2) + "\n"
    Path(__file__).with_name("no_seven_family.json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
