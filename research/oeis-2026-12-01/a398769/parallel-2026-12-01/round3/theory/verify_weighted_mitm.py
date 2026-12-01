#!/usr/bin/env python3
"""Independent small positive controls and coverage-accounting checks for MITM."""

import argparse
import json
import subprocess
from itertools import combinations
from math import comb
from pathlib import Path


def count_words(weight: int) -> int:
    return sum(comb(weight - 2 * d, d) for d in range(weight // 3 + 1))


def small_words(weight: int) -> list[int]:
    result = []
    for d in range(weight // 3 + 1):
        length = weight - 2 * d
        for positions in combinations(range(length), d):
            digits = ["1"] * length
            for i in positions:
                digits[i] = "3"
            result.append(int("".join(digits)))
    return result


def check_record(record: dict, weight: int, exponent: int) -> None:
    assert record["cost"] == weight
    assert record["tested_v3_A_threshold"] == exponent
    assert record["required_v3_A_for_violation"] == (weight + 1) // 2
    assert int(record["modulus"]) == 3**exponent
    assert int(record["represented_words"]) == count_words(weight)
    mid = weight // 2
    total = 0
    for delta, row in enumerate(record["splits"]):
        pc, sc = mid + delta, weight - mid - delta
        assert row["prefix_cost"] == pc and row["suffix_cost"] == sc
        prefixes = count_words(pc if delta == 0 else pc - 3)
        suffixes = count_words(sc)
        assert row["prefixes"] == prefixes and row["suffixes"] == suffixes
        assert 0 < row["unique_suffix_residues"] <= suffixes
        assert row["lookups"] == prefixes * (sc // 3 + 1)
        represented = prefixes * suffixes
        assert int(row["represented_words"]) == represented
        total += represented
    assert len(record["splits"]) == 3 and total == count_words(weight)
    for word in record["witnesses"]:
        assert set(word) <= {"1", "3"}
        assert sum(map(int, word)) == weight
        assert int(word) % 3**exponent == 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--directory", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert 3**41 * 10**15 < 2**128
    cases = []
    for weight in (9, 18):
        words = small_words(weight)
        assert len(words) == count_words(weight)
        for exponent in range(1, 8):
            hits = {n for n in words if n % 3**exponent == 0}
            record = json.loads(subprocess.check_output(
                [str(args.binary), str(weight), str(exponent)], text=True, timeout=30
            ))
            check_record(record, weight, exponent)
            assert bool(hits) == bool(record["witnesses"])
            assert all(int(s) in hits for s in record["witnesses"])
            cases.append({"cost": weight, "precision": exponent,
                          "independent_full_word_count": len(words),
                          "independent_hit_count": len(hits),
                          "mitm_positive_witnesses": len(record["witnesses"])})
    files = []
    for weight in range(9, 82, 9):
        path = args.directory / f"weighted_mitm_cost{weight}.json"
        record = json.loads(path.read_text())
        check_record(record, weight, (weight + 1) // 2)
        assert record["status"] == "no_weighted_inequality_counterexample_at_this_cost"
        assert record["witnesses"] == []
        files.append({"file": path.name, "cost": weight,
                      "represented_words": count_words(weight)})
    result = {
        "verified": True,
        "independent_small_cases": cases,
        "positive_control_cases": sum(x["independent_hit_count"] > 0 for x in cases),
        "checked_result_files": files,
        "arithmetic_bound": "3^41*10^15 < 2^128",
        "limitation": "Large-cost absence relies on the MITM computation; this script independently checks small positive/negative cases and complete coverage accounting.",
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"verified": True, "small_cases": len(cases),
                      "positive_control_cases": result["positive_control_cases"],
                      "checked_result_files": len(files)}, indent=2))


if __name__ == "__main__":
    main()
