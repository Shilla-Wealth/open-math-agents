"""Exact arithmetic witnesses and modular checks; not a conjecture proof."""
from collections import Counter
from math import prod
from pathlib import Path
import json


def valuation(n, p):
    assert n > 0 and p in (3, 5, 7)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def record(n):
    ds = [int(d) for d in str(n)]
    p, s = prod(ds), sum(ds)
    assert n % 2 == 1 and len(ds) % 2 == 1
    assert all(d in (3, 5, 7, 9) for d in ds)
    return {
        "n": n,
        "digit_counts": dict(sorted(Counter(ds).items())),
        "product": p,
        "sum": s,
        "remainder_mod_product_times_sum": n % (p * s),
        "valuations_n": {str(q): valuation(n, q) for q in (3, 5, 7)},
        "valuations_required": {str(q): valuation(p * s, q) for q in (3, 5, 7)},
    }


def main():
    records = [record(33777), record(97335), record(9933999333399)]
    assert records[0]["valuations_n"]["3"] == records[0]["valuations_required"]["3"] == 5
    assert records[0]["valuations_n"]["7"] == 0
    assert 97335 % records[1]["sum"] == 0
    assert records[1]["valuations_n"]["5"] == records[1]["valuations_required"]["5"] == 1
    assert records[1]["valuations_n"]["7"] == records[1]["valuations_required"]["7"] == 1
    assert records[1]["valuations_n"]["3"] == 3
    assert records[1]["valuations_required"]["3"] == 7
    assert records[2]["sum"] == 81
    assert records[2]["valuations_n"]["3"] == 11
    v3_sum = valuation(records[2]["sum"], 3)
    assert v3_sum == 4
    assert records[2]["valuations_required"]["3"] == 24
    assert all(x["remainder_mod_product_times_sum"] != 0 for x in records)

    # This finite table verifies the generators' full mod-20 subgroup.
    group = {1, 3, 7, 9}
    assert all((a * b) % 20 in group for a in group for b in group)
    tails = {(10 * a + b) % 20 for a in (3, 7, 9) for b in (3, 7, 9)}
    assert tails == {13, 17, 19}
    assert group.isdisjoint(tails)
    result = {"single_prime_obstructions": records,
              "three_seven_mod20_subgroup": sorted(group),
              "no_five_two_digit_tail_residues": sorted(tails)}
    text = json.dumps(result, indent=2) + "\n"
    Path(__file__).with_name("obstructions.json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
