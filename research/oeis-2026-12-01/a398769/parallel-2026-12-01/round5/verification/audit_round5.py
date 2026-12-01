#!/usr/bin/env python3
"""Independent exact audits of the round-five constructions and false budget.

No generator is imported. Modular exponentiation, repunit evaluation and
decimal long division use implementations separate from the generating code.
Finite checks audit saved instances; the unrestricted construction proofs are
reviewed separately in independent_review.md. No original conjecture is proved.
"""

import argparse
from collections import Counter
from hashlib import sha256
import json
from math import gcd, prod
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROUND = HERE.parent
CANONICAL_SHA256 = "54c1921a4b2ef85893ea2779816cb83c4a0b9107ed1cb8406e1df34141be51d0"


def modpow(base, exponent, modulus):
    """Left-to-right binary exponentiation, using no built-in modular pow."""
    assert exponent >= 0 and modulus > 0
    result = 1 % modulus
    for bit in bin(exponent)[2:]:
        result = result * result % modulus
        if bit == "1":
            result = result * base % modulus
    return result


def repunit_mod(length, modulus):
    """Binary composition of affine maps x -> 10*x+1; no division by 9."""
    assert length >= 0 and modulus > 0
    result_a, result_b = 1, 0
    base_a, base_b = 10 % modulus, 1 % modulus
    while length:
        if length & 1:
            result_b = (result_a * base_b + result_b) % modulus
            result_a = result_a * base_a % modulus
        base_b = base_b * (base_a + 1) % modulus
        base_a = base_a * base_a % modulus
        length >>= 1
    return result_b


def valuation(n, prime):
    assert n > 0 and prime > 1
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def read(relative):
    return json.loads((ROUND / relative).read_text())


def audit_budget_witness():
    saved = read("computation/combined-budget-counterexample.json")
    n = int(saved["word"])
    assert n == 933993337373333333397
    digits = [int(x) for x in str(n)]
    counts = Counter(digits)
    p, s = prod(digits), sum(digits)
    vals = {prime: valuation(n, prime) for prime in (3, 5, 7)}
    svals = {prime: valuation(s, prime) for prime in (3, 5, 7)}
    assert n == 3**13 * 7**3 * 1707942898273
    assert gcd(1707942898273, 21) == 1
    assert counts == {3: 14, 7: 3, 9: 4}
    assert s == 99 and p == 10763703445887
    assert vals == {3: 13, 5: 0, 7: 3} and svals == {3: 2, 5: 0, 7: 0}
    assert len(digits) == 21 and len(digits) % 2 == 1 and n % 2 == 1
    assert set(digits) <= {3, 5, 7, 9} and 1 not in digits and s % 9 == 0
    assert n % 5**(counts[5] + svals[5]) == 0
    assert n % 7**(counts[7] + svals[7]) == 0
    assert counts[5] + svals[5] <= 8
    lhs, rhs = 6*vals[3] + 9*counts[7], s + 6*counts[5] + 3
    assert (lhs, rhs) == (105, 102) and lhs > rhs
    assert n % p == 9279544976541 and n % (p*s) == 838084710309840
    assert saved["N"] == str(n) and saved["P"] == str(p) and saved["S"] == s
    assert saved["counts"] == {str(k): v for k, v in counts.items()}
    assert saved["length"] == len(digits)
    for prime in (3, 5, 7):
        assert saved[f"v{prime}"] == vals[prime]
        assert saved[f"required_v{prime}"] == valuation(p*s, prime)
    assert saved["budget_lhs"] == lhs and saved["budget_rhs"] == rhs
    assert saved["full_five_seven_primary_conditions"] is True
    assert saved["digit_sum_condition"] is True
    assert saved["product_divides"] is False and saved["canonical_counterexample"] is False
    assert all(str(n) != str(n)[:i]*(len(digits)//i)
               for i in range(1, len(digits)) if len(digits) % i == 0)
    assert saved["primitive"] is True
    return {
        "word": str(n), "counts_a_b_c_d": [14, 0, 3, 4], "digit_sum": s,
        "digit_product": str(p), "factorization": "3^13 * 7^3 * 1707942898273",
        "full_primary_hypotheses_verified": True, "budget_lhs": lhs, "budget_rhs": rhs,
        "N_mod_P": str(n % p), "N_mod_PS": str(n % (p*s)),
        "original_counterexample": False, "auxiliary_budget_counterexample": True,
    }


def audit_concatenations():
    saved = read("computation/concatenation-lift-results.json")
    assert [row["r"] for row in saved["rows"]] == list(range(4, 81))
    assert [row["r"] for row in saved["lifting_steps"]] == list(range(2, 81))
    preceding_next = 2
    for row in saved["lifting_steps"]:
        r, root, period = row["r"], int(row["root"]), int(row["period"])
        assert root == preceding_next and period == 3**(r-1)
        assert 0 <= root < period and root % 3 == 2
        lo, hi = 3**(r+1), 3**(r+2)
        assert (334*modpow(10, root, lo)-1) % lo == 0
        increment = (modpow(10, period, hi)-1) % hi
        assert increment % lo == 0 and increment != 0
        survivors = [root+j*period for j in range(3)
                     if (334*modpow(10, root+j*period, hi)-1) % hi == 0]
        assert survivors == [int(row["next_root"])]
        preceding_next = survivors[0]
    for row in saved["rows"]:
        r, n = row["r"], int(row["n"])
        lo, hi = 3**(r+1), 3**(r+2)
        residue = (334*modpow(10, n, hi)-1) % hi
        assert n % 70 == 0 and n % 3 == 2 and n >= 2*3**r
        assert residue in (lo, 2*lo)
        assert int(row["lower_modulus"]) == lo and int(row["higher_modulus"]) == hi
        assert int(row["numerator_residue_mod_higher"]) == residue
        assert modpow(10, 2*3**r, hi) == 1
        assert int(row["original_length"]) == n+3 and (n+3) % 2 == 1
        assert row["original_v3"] == r+1 and row["normalized_v3"] == r
        assert valuation(n+1, 3) == 2 and gcd(n+1, 35) == 1
        original_sum, normalized_sum = 9*(n+1), 3*(n+1)
        assert int(row["original_digit_sum"]) == original_sum
        assert int(row["normalized_digit_sum"]) == normalized_sum
        assert row["original_sum_v3"] == valuation(original_sum, 3) == 4
        assert row["normalized_sum_v3"] == valuation(normalized_sum, 3) == 3
        assert row["original_sum_v5"] == valuation(original_sum, 5) == 0
        assert row["original_sum_v7"] == valuation(original_sum, 7) == 0
        assert row["full_five_seven_primary_conditions"] is True
        assert valuation(333, 3) == 2
        suffix_mod_27 = (modpow(10, n, 27)-1) % 27
        assert suffix_mod_27 in (9, 18) and row["fixed_block_valuations"] == [2, 2]
        assert int(row["original_product_v3"]) == 2*n+3 > r+1
        assert row["valuation_minus_sum_valuation"] == r-3
        assert int(row["weighted_defect"]) == 3*n+2-2*r > 0
        assert row["original_product_divides"] is False
        assert row["canonical_counterexample"] is False
    # Materialize only the first, modest-size instance as an extra decimal check.
    first = saved["rows"][0]
    n = int(first["n"])
    assert n == 3500
    number = int("333" + "9"*n)
    normalized = int("111" + "3"*n)
    assert number == 334*10**n-1 == 3*normalized
    assert valuation(number, 3) == 5 and valuation(normalized, 3) == 4
    assert saved["original_target_proved"] is False and saved["weighted_inequality_proved"] is False
    return {
        "exact_valuation_instances": 77, "r_range": [4, 80], "lift_steps": 79,
        "all_exponents_divisible_by_70": True, "all_words_fail_product_divisibility": True,
        "materialized_first_word_length": n+3,
        "arbitrary_r_claim_status": "human induction reviewed separately",
    }


def audit_dual_concatenations():
    saved = read("computation/dual-concatenation-lift-results.json")
    assert [row["r"] for row in saved["rows"]] == list(range(6, 81))
    assert [row["r"] for row in saved["lifting_steps"]] == list(range(81))
    assert 10**9-2998 == 3**7*457246 and 457246 % 3 != 0
    assert valuation(2997, 3) == 4
    preceding_next = 0
    for row in saved["lifting_steps"]:
        r, root, period = row["r"], int(row["root"]), int(row["period"])
        assert root == preceding_next and period == 3**r and 0 <= root < period
        lo, hi = 3**(r+2), 3**(r+3)
        assert (2998*modpow(10, root, lo)-1) % lo == 0
        increment = (modpow(10, period, hi)-1) % hi
        assert increment % lo == 0 and increment != 0
        survivors = [root+j*period for j in range(3)
                     if (2998*modpow(10, root+j*period, hi)-1) % hi == 0]
        assert survivors == [int(row["next_root"])]
        preceding_next = survivors[0]
    for row in saved["rows"]:
        r, n = row["r"], int(row["n"])
        lo, hi = 3**(r+2), 3**(r+3)
        residue = (2998*modpow(10, n, hi)-1) % hi
        assert n % 70 == 0 and n >= 6*3**r
        assert residue in (lo, 2*lo)
        assert int(row["lower_modulus"]) == lo and int(row["higher_modulus"]) == hi
        assert int(row["numerator_residue_mod_higher"]) == residue
        assert modpow(10, 2*3**(r+1), hi) == 1
        assert int(row["original_length"]) == n+3 and (n+3) % 2 == 1
        assert row["original_v3"] == r+1 and row["normalized_v3"] == r
        assert valuation(n, 3) == 2 and valuation(n+9, 3) == 5 and gcd(n+9, 35) == 1
        assert int(row["original_digit_sum"]) == 3*(n+9)
        assert int(row["normalized_digit_sum"]) == n+9
        assert row["original_sum_v3"] == 6 and row["normalized_sum_v3"] == 5
        assert row["normalized_count3"] == row["original_count9"] == 3
        assert row["run_count"] == 2
        suffix_mod_81 = repunit_mod(n, 81)
        assert suffix_mod_81 % 9 == 0 and suffix_mod_81 % 27 != 0
        assert row["original_block_valuations"] == [3, 3]
        assert row["normalized_block_valuations"] == [2, 2]
        assert int(row["original_product_v3"]) == n+6 > r+1
        assert row["normalized_valuation_minus_sum_valuation"] == r-5
        assert int(row["weighted_defect"]) == n+8-2*r > 0
        assert row["full_five_seven_primary_conditions"] is True
        assert row["original_product_divides"] is False and row["canonical_counterexample"] is False
    assert saved["original_conjecture_solved"] is False and saved["weighted_inequality_proved"] is False
    return {"exact_valuation_instances": 75, "r_range": [6,80], "lift_steps": 81,
            "all_exponents_divisible_by_70": True, "all_words_fail_product_divisibility": True,
            "constant_identity_10_pow_9_minus_2998_checked": True,
            "arbitrary_r_claim_status": "human induction reviewed separately"}


def audit_group_data(saved):
    groups = saved["group_checks"]
    assert [row["decimal_precision"] for row in groups["orders"]] == list(range(4, 25))
    for row in groups["orders"]:
        k, order = row["decimal_precision"], int(row["exact_order"])
        modulus = 10**k
        assert order == 2**(k-2)*5**(k-1)
        assert modpow(3, order, modulus) == 1
        assert modpow(3, order//2, modulus) != 1 and modpow(3, order//5, modulus) != 1
    subgroup = {modpow(3, t, 80) for t in range(4)}
    assert subgroup == {1, 3, 9, 27}
    representatives = (1131, 1133, 1113, 1111)
    cosets = [{s*h % 80 for h in subgroup} for s in representatives]
    assert [sorted(c) for c in cosets] == groups["cosets_mod80"]
    assert len(set.union(*cosets)) == 16 == sum(map(len, cosets))
    assert set.union(*cosets) == {x for x in range(80) if x % 20 in (11, 13, 17, 19)}
    for row in groups["complete_suffix_orbit_checks"]:
        k, modulus = row["decimal_precision"], 10**row["decimal_precision"]
        order = 2**(k-2)*5**(k-1)
        powers = [1]
        for _ in range(order-1):
            powers.append(3*powers[-1] % modulus)
        assert len(set(powers)) == order
        prefix = int("1"*(k-4) or "0")*10000
        actual = {((prefix+s)*h) % modulus for s in representatives for h in powers}
        expected = {x for x in range(modulus) if x % 20 in (11, 13, 17, 19)}
        assert actual == expected and row["residues"] == len(actual)
        assert row["all_admissible_residues_covered"] is True


def audit_suffixes(saved):
    rows = saved["symbolic_terminal_suffix_witnesses"]
    assert len(rows) == 9
    for row in rows:
        k, r = row["requested_suffix_width"], row["exact_removed_three_valuation"]
        length, suffix = int(row["all_one_prefix_length"]), int(row["source_suffix"])
        assert len(str(suffix)) == k and set(str(suffix)) <= {"1", "3"}
        assert length >= 1 and (length+k) % 2 == 1
        assert int(row["source_total_length"]) == length+k and row["source_length_is_odd"] is True
        lo, hi = 3**r, 3**(r+1)
        a_mod = (10**k*repunit_mod(length, hi)+suffix) % hi
        assert a_mod in (lo, 2*lo)
        assert int(row["source_residue_mod_3_to_r_plus_1"]) == a_mod
        assert row["terminal_quotient_mod3"] == a_mod//lo
        joint_modulus = lo*10**k
        a_joint = (10**k*repunit_mod(length, joint_modulus)+suffix) % joint_modulus
        assert a_joint % lo == 0
        q_suffix = str(a_joint//lo).zfill(k)
        assert q_suffix == row["requested_suffix"] == row["terminal_quotient_suffix"]
        assert int(q_suffix) % 20 in (11, 13, 17, 19)
        leading = row["terminal_quotient_leading_digits"]
        width, denominator = len(leading), 3**(r+2)
        denominator_digits = len(str(denominator))
        numerator = 10**(denominator_digits+width-1)
        q, rem = divmod(numerator, denominator)
        assert str(q) == leading and 0 < rem < denominator
        exponent = length+k-denominator_digits-width+1
        constant = 9*suffix-10**k
        assert exponent >= k+1 and abs(constant) < 10**(k+1)
        assert row["leading_digits_verified_by_exact_integer_gaps"] is True
        source_sum = length+sum(map(int, str(suffix)))
        deficit = length+k+str(suffix).count("3")+valuation(source_sum, 3)-r
        assert int(row["remaining_three_adic_deficit"]) == deficit > 0
        assert row["is_counterexample"] is False
    return len(rows)


def audit_blocks(saved):
    rows = saved["universal_block_witnesses"]
    assert [row["block_width"] for row in rows] == [1, 2, 3]
    for row in rows:
        k = row["block_width"]
        r, length, denominator = 3*k+3, 3**(3*k+3), 3**(3*k+5)
        assert row["removed_three_valuation"] == r and row["source_all_one_length"] == length
        assert row["denominator"] == denominator and length % 9 == 0
        assert modpow(10, length, denominator) == 1
        assert modpow(10, length//3, denominator) != 1
        assert modpow(10, length, 3*denominator) != 1
        # Independent long division in base 10^9, not one digit per step.
        remainder, chunks = 1, []
        for _ in range(length//9):
            chunk, remainder = divmod(10**9*remainder, denominator)
            chunks.append(f"{chunk:09d}")
        assert remainder == 1
        padded = "".join(chunks)
        canonical = padded.lstrip("0")
        leading_zeros = len(padded)-len(canonical)
        assert leading_zeros == row["removed_padding_zeros"] <= r+2
        assert len(canonical) == row["canonical_quotient_digits"]
        assert sha256(canonical.encode()).hexdigest() == row["canonical_quotient_sha256"]
        extended = padded+padded[:k-1]
        cyclic_counts = Counter(extended[i:i+k] for i in range(length))
        canonical_counts = Counter(canonical[i:i+k] for i in range(len(canonical)-k+1))
        assert len(canonical_counts) == row["distinct_canonical_blocks"] == 10**k
        assert min(cyclic_counts.values()) == row["minimum_cyclic_occurrences"]
        assert min(canonical_counts.values()) == row["minimum_canonical_occurrences"]
        lower = length//10**k
        assert lower == row["proved_cyclic_lower_bound"] >= r+k+2
        assert min(cyclic_counts.values()) >= lower
        assert min(canonical_counts.values()) >= lower-leading_zeros-k+1 >= 1
        assert row["remaining_three_adic_deficit"] == length
        assert row["is_counterexample"] is False
    # Numeric instances check the stated explicit growth inequality; its simple
    # induction, rather than this loop, supplies the unrestricted statement.
    assert all(3**(3*k+3) >= (4*k+5)*10**k for k in range(1, 101))
    return [row["distinct_canonical_blocks"] for row in rows]


def audit_compressions(saved):
    data = saved["compression_diagnostic"]
    word = "313111111111111131111"
    n, digit_sum = int(word), sum(map(int, word))
    r = valuation(n, 3)
    delta = len(word)+word.count("3")+valuation(digit_sum, 3)-r
    assert len(word) == 21 and word.count("3") == 3 and digit_sum == 27
    assert r == 12 and delta == 15
    assert data["source"] == word and data["length"] == 21 and data["digit_threes"] == 3
    assert data["digit_sum"] == 27 and data["three_valuation"] == 12 and data["deficit"] == 15
    assert data["all_single_111_compressions_increase_deficit"] is True
    rows = data["compression_cases"]
    positions = [i for i in range(len(word)-2) if word[i:i+3] == "111"]
    assert len(positions) == 13 and [x["position_from_left_zero_based"] for x in rows] == positions
    for row, i in zip(rows, positions):
        prefix, suffix = word[:i], word[i+3:]
        compressed = prefix+"3"+suffix
        u, ell = int(prefix or "0"), len(suffix)
        nn = int(compressed)
        difference = n-nn
        assert difference == 18*(55*u+6)*10**ell
        nr, dr = valuation(nn, 3), valuation(difference, 3)
        new_delta = len(compressed)+compressed.count("3")+valuation(digit_sum, 3)-nr
        assert sum(map(int, compressed)) == digit_sum
        assert (new_delta <= delta) == (nr >= r-1) == (dr >= r-1)
        assert nr <= 7 and new_delta >= 19 > delta
        assert row["prefix"] == prefix and row["compressed_word"] == compressed
        assert row["compressed_three_valuation"] == nr
        assert row["difference_three_valuation"] == dr
        assert row["compressed_deficit"] == new_delta
    assert data["is_counterexample"] is False
    return {"source_word": word, "source_deficit": delta, "compressions_checked": 13,
            "minimum_new_deficit": min(x["compressed_deficit"] for x in rows),
            "does_not_refute_a_descent_conditioned_on_nonpositive_deficit": True}


def conditional_count_bookkeeping():
    """A discarded implication of the now-refuted auxiliary inequality."""
    suffixes = ("", "5", "75", "375", "9375", "59375", "359375", "3359375", "93359375")
    survivors = []
    # In the mixed 3/9 branch, 9|S. The hypothetical inequality would imply
    # 3(a+d)+2c <= 11b-9 <=79, so a,d<=26 and c<=39 are exhaustive here.
    for b in range(9):
        for a in range(27):
            for d in range(27):
                if a+d == 0:
                    continue
                for c in range(40):
                    length, s = a+b+c+d, 3*a+5*b+7*c+9*d
                    if length % 2 != 1 or s % 9 != 0:
                        continue
                    if 3*(a+d)+2*c+6*valuation(s, 3) > 11*b+3:
                        continue
                    beta = b+valuation(s, 5)
                    if beta > 8:
                        continue
                    required = Counter(suffixes[beta])
                    if any(count < required[digit] for digit, count in zip("3579", (a,b,c,d))):
                        continue
                    survivors.append((a,b,c,d,length,s,beta))
    maxima = [max((x[4] for x in survivors if x[1] == b), default=None) for b in range(9)]
    assert maxima == [None, None, 7, 11, 19, 25, 31, 35, 43]
    assert len(survivors) == 313 and sum(x[4] > 24 for x in survivors) == 197
    assert (7,8,26,2,43,261,8) in survivors
    return {
        "status": "discarded_conditional_bookkeeping_only",
        "premise_auxiliary_inequality_is_false": True,
        "scope": "mixed 3/9 branch only; no actual length bound is established",
        "max_lengths_by_number_of_fives_0_through_8": maxima,
        "conditional_count_profiles": len(survivors), "conditional_profiles_above_24": 197,
        "conditional_max_length_example_a_b_c_d_S_beta": [7,8,26,2,261,8],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE/"round5-independent-audit.json")
    args = parser.parse_args()
    canonical = HERE.parents[5]/"statements/oeis-a398769.lean"
    assert sha256(canonical.read_bytes()).hexdigest() == CANONICAL_SHA256
    budget = audit_budget_witness()
    concatenations = audit_concatenations()
    dual_concatenations = audit_dual_concatenations()
    quotient = read("theory/quotient-language-verification.json")
    audit_group_data(quotient)
    suffix_count = audit_suffixes(quotient)
    block_counts = audit_blocks(quotient)
    compression = audit_compressions(quotient)
    sources = [
        "computation/combined-budget-counterexample.json",
        "computation/concatenation_lifts.py", "computation/concatenation_lifts.md",
        "computation/concatenation-lift-results.json",
        "computation/dual_concatenation_lifts.py", "computation/dual_concatenation_lifts.md",
        "computation/dual-concatenation-lift-results.json",
        "theory/verify_quotient_language.py", "theory/quotient_language.md",
        "theory/quotient-language-verification.json",
    ]
    report = {
        "status": "all_independent_exact_checks_passed",
        "canonical_sha256_verified": CANONICAL_SHA256,
        "source_sha256": {p: sha256((ROUND/p).read_bytes()).hexdigest() for p in sources},
        "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "auxiliary_budget_refutation": budget,
        "concatenation_construction": concatenations,
        "dual_concatenation_construction": dual_concatenations,
        "terminal_quotient_language": {
            "orders_checked_at_decimal_precisions": [4,24],
            "complete_suffix_orbits_at_precisions": [4,5,6],
            "symbolic_exact_terminal_suffix_witnesses": suffix_count,
            "distinct_canonical_blocks_at_widths_1_2_3": block_counts,
            "compression_diagnostic": compression,
            "arbitrary_length_claims_status": "human proof independently reviewed; not Lean formalized",
        },
        "discarded_conditional_count_reduction": conditional_count_bookkeeping(),
        "original_target_proved": False, "original_target_disproved": False,
        "negative_numerical_optimizer_statuses_used_as_proofs": False,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
