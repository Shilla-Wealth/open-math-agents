#!/usr/bin/env python3
"""Independently verify coprime lifts and any recorded solver witnesses."""

from collections import Counter
import hashlib
import json
from math import gcd, prod
from pathlib import Path


def modular_power(base, exponent, modulus):
    answer = 1
    for bit in bin(exponent)[2:]:
        answer = answer*answer % modulus
        if bit == "1":
            answer = answer*base % modulus
    return answer


def val(n, p):
    assert n > 0
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent


def word_check(candidate):
    word = candidate["word"]
    digits = list(map(int, word))
    assert digits and set(digits) <= {3, 5, 7, 9}
    number, product, digit_sum = int(word), prod(digits), sum(digits)
    assert len(word) == candidate["length"] and len(word) % 2 == 1
    assert number == int(candidate["N"])
    assert product == int(candidate["P"]) and digit_sum == candidate["S"]
    assert candidate["counts"] == dict(Counter(word))
    assert candidate["product_divides"] == (number % product == 0)
    assert candidate["canonical_counterexample"] == (number % (product*digit_sum) == 0)
    for p in (3, 5, 7):
        assert candidate[f"v{p}"] == val(number, p)
        assert candidate[f"required_v{p}"] == val(product*digit_sum, p)
    return digits, number, product, digit_sum


def main():
    here = Path(__file__).resolve().parent
    computation = here.parent / "computation"
    lift_path = here / "coprime-lifts.json"
    lifts = json.loads(lift_path.read_text())
    assert [e["precision"] for e in lifts["examples"]] == list(range(3, 41))
    for example in lifts["examples"]:
        n, length, position = example["n"], example["L"], example["j"]
        precision = example["precision"]
        assert length == 84*n*n+1 and position == 42*n*n+42*n+81
        assert length % 2 == 1 and 0 < position < length and position % 6 == 3
        assert position > 10000 and length-position > 10000
        assert gcd(length, position) == example["gcd"] == 1
        modulus = 7**(precision+1)
        residue = (7*modular_power(10, length, modulus)
                   - 18*modular_power(10, position, modulus)-25) % modulus
        assert residue == example["next_precision_residue"] != 0
        assert residue % (7**precision) == 0
        assert example["actual_v7_F"] == precision < length-2 == example["required_v7_F"]
        assert example["canonical_counterexample"] is False

    files, witnesses, canonical = [], [], []
    paths = sorted(computation.glob("carry-milp-*-results.json"))
    paths += [computation / "carry-milp-results.json", computation / "lattice-results.json"]
    for path in dict.fromkeys(paths):
        if not path.exists():
            continue
        rows = json.loads(path.read_text())
        status_counts = Counter()
        for row in rows:
            spec, result = row["profile"], row["result"]
            status_counts[result["status"]] += 1
            if path.name.startswith("carry"):
                candidates = [result["candidate"]] if result.get("candidate") else []
            else:
                candidates = result.get("hits", [])
                if result["status"] == "lll_heuristic_finished":
                    assert result["negative_result_is_exclusion"] is False
            for candidate in candidates:
                digits, number, product, digit_sum = word_check(candidate)
                assert len(digits) == spec["length"]
                modulus = product*digit_sum if spec["modulus_kind"] == "PS" else product
                assert number % modulus == 0
                if path.name.startswith("carry"):
                    for digit in (3, 5, 7, 9):
                        assert digits.count(digit) == int(spec["counts"].get(str(digit), 0))
                    quotient_digits = candidate["quotient_digits_little_endian"]
                    assert all(type(d) is int and 0 <= d <= 9 for d in quotient_digits)
                    quotient = sum(d*10**i for i, d in enumerate(quotient_digits))
                    assert quotient == int(candidate["model_quotient"])
                    assert number == modulus*quotient
                    multiplier_digits = list(map(int, reversed(str(modulus))))
                    carries = candidate["carries"]
                    assert len(carries) == len(digits)+1 and carries[0] == carries[-1] == 0
                    carry_bound = 9*min(len(multiplier_digits), len(quotient_digits))
                    assert all(type(c) is int and 0 <= c <= carry_bound for c in carries)
                    for i, digit in enumerate(reversed(digits)):
                        column = sum(a*b for u, a in enumerate(multiplier_digits)
                                     for v, b in enumerate(quotient_digits) if u+v == i)
                        assert column+carries[i] == digit+10*carries[i+1]
                else:
                    for digit, key in ((5, "fives"), (7, "sevens"), (9, "nines")):
                        assert digits.count(digit) == spec[key]
                    for position, digit in spec["fixed"].items():
                        assert digits[-1-int(position)] == digit
                witnesses.append({"file": path.name, "profile": spec["label"],
                                  "word": candidate["word"],
                                  "counterexample": candidate["canonical_counterexample"]})
                if candidate["canonical_counterexample"]:
                    canonical.append(candidate["word"])
        files.append({"file": path.name,
                      "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                      "statuses": dict(status_counts)})
    report = {"status": "all_recorded_witnesses_and_diagnostic_pairs_verified",
              "coprime_examples_checked": len(lifts["examples"]),
              "coprime_lifts_sha256": hashlib.sha256(lift_path.read_bytes()).hexdigest(),
              "solver_files": files, "solver_witnesses": witnesses,
              "distinct_canonical_counterexamples": sorted(set(canonical)),
              "negative_solver_statuses_prove_exclusions": False,
              "auditor_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (here / "diagnostics-independent-audit.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({"coprime_examples_checked": len(lifts["examples"]),
                      "solver_files_checked": len(files), "witnesses_checked": len(witnesses),
                      "distinct_words": sorted({w["word"] for w in witnesses}),
                      "canonical_counterexamples": sorted(set(canonical))}, indent=2))


if __name__ == "__main__":
    main()
