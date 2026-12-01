"""Independent small-case audit and integer-bound review of theory's MITM.

The full production searches are not repeated here. Their count metadata
and precision are checked; independent arbitrary-precision enumeration
checks fourteen small cases, including positive hits and empty results.
"""
import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import subprocess


def words(cost):
    values = []
    for threes in range(cost//3+1):
        length = cost-2*threes
        powers = [10**i for i in range(length)]
        repunit = (10**length-1)//9
        for positions in combinations(range(length),threes):
            values.append(repunit+2*sum(powers[i] for i in positions))
    return values


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary",type=Path,required=True)
    args = parser.parse_args()
    theory = Path("../theory")
    counts = [1]+[0]*81
    for i in range(1,82):
        counts[i] = counts[i-1]+(counts[i-3] if i>=3 else 0)
    checks = []
    for w in (9,18):
        all_values = words(w)
        assert len(all_values) == counts[w]
        for r in range(1,8):
            output = subprocess.run([str(args.binary.resolve()),str(w),str(r)],check=True,text=True,capture_output=True)
            result = json.loads(output.stdout)
            expected = {a for a in all_values if a%3**r == 0}
            witnesses = set(map(int,result["witnesses"]))
            assert bool(expected) == bool(witnesses)
            assert witnesses <= expected
            assert int(result["represented_words"]) == len(all_values)
            checks.append(dict(cost=w,precision=r,independent_word_count=len(all_values),
                               independent_hit_count=len(expected),reported_witnesses=len(witnesses)))
    large_metadata = []
    for w in range(9,82,9):
        data = json.loads((theory/f"weighted_mitm_cost{w}.json").read_text())
        assert data["cost"] == w and data["tested_v3_A_threshold"] == (w+1)//2
        assert int(data["modulus"]) == 3**((w+1)//2)
        assert int(data["represented_words"]) == counts[w]
        represented = 0
        for delta,row in enumerate(data["splits"]):
            pc,sc = w//2+delta,w-w//2-delta
            assert row["prefix_cost"] == pc and row["suffix_cost"] == sc
            prefix_count = counts[pc if delta == 0 else pc-3]
            suffix_count = counts[sc]
            assert row["prefixes"] == prefix_count and row["suffixes"] == suffix_count
            assert int(row["represented_words"]) == prefix_count*suffix_count
            lengths = [ell for ell in range(1,sc+1) if (sc-ell)%2 == 0 and (sc-ell)//2 <= ell]
            assert lengths and all(b-a == 2 for a,b in zip(lengths,lengths[1:]))
            assert min(lengths) <= 15
            assert row["lookups"] == prefix_count*len(lengths)
            assert row["unique_suffix_residues"] <= suffix_count
            represented += prefix_count*suffix_count
        assert represented == counts[w]
        large_metadata.append(dict(cost=w,represented_words=represented,
                                   precision=(w+1)//2,metadata_verified=True,
                                   full_large_search_repeated=False))
    assert 3**41*10**15 < 2**128
    assert 100*3**41 < 2**128
    assert 42 < 64
    files = ["weighted_mitm.cpp","weighted_mitm_small_checks.json"]+[f"weighted_mitm_cost{w}.json" for w in range(9,82,9)]
    report = dict(status="algorithm_and_bounds_reviewed_small_cases_independently_verified",
                  reviewed_file_sha256={name:sha256((theory/name).read_bytes()).hexdigest() for name in files},
                  small_checks=checks,large_metadata_checks=large_metadata,
                  maximum_initial_product_bound=str(3**41*10**15),uint128_limit=str(2**128),
                  limitation="No second full production run; no unrestricted valuation inequality or A398769 proof.")
    Path("weighted-mitm-independent-review.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))


if __name__ == "__main__":
    main()
