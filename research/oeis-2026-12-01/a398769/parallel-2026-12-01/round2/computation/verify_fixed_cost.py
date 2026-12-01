"""Independent checks of the fixed-cost {3,9} attack.

The C++ search appends digits recursively modulo 3^30. This checker instead
chooses the positions of the 9s, constructs the full Python integer as
3*repunit(L) + 6*sum(10**position), and compares complete valuation
histograms through cost 36. At cost 45 it checks the exact composition
count, the histogram total, and every reported maximizing witness; it
does not claim a second complete enumeration of that cost.
"""

from collections import Counter
from itertools import combinations
import json
from math import prod
from pathlib import Path


def valuation(n, p):
    assert n > 0
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def independent_histogram(cost):
    histogram = Counter()
    for nines in range(cost // 3 + 1):
        length = cost - 2 * nines
        powers = [10**i for i in range(length)]
        all_threes = (10**length - 1) // 3
        for positions in combinations(range(length), nines):
            n = all_threes + 6 * sum(powers[i] for i in positions)
            histogram[valuation(n, 3)] += 1
    return histogram


def audit():
    rows = [json.loads(line) for line in Path("fixed-cost-three-nine-run.jsonl").read_text().splitlines()]
    counts = [1] + [0] * max(row["cost"] for row in rows)
    for w in range(1, len(counts)):
        counts[w] = counts[w-1] + (counts[w-3] if w >= 3 else 0)
    result = []
    for row in rows:
        w = row["cost"]
        histogram = {int(k):v for k, v in row["histogram"].items()}
        assert row["modulus"] == 3**30
        assert row["maximum_is_exact"] and row["zero_residues"] == 0
        assert row["words"] == counts[w] == sum(histogram.values())
        assert row["maximum_v3_lower_bound"] == max(histogram)
        assert row["violations"] == sum(n for v, n in histogram.items() if 2*v > w+1)
        witnesses = []
        for word in row["maximizers"]:
            n = int(word)
            digits = list(map(int, word))
            p = prod(digits)
            s = sum(digits)
            v = valuation(n, 3)
            assert set(digits) <= {3,9}
            assert s == 3*w and v == row["maximum_v3_lower_bound"]
            witnesses.append(dict(word=word, product=str(p), sum=s, v3=v,
                                  product_divides=n % p == 0,
                                  canonical_counterexample=n % (p*s) == 0))
        independent = w <= 36
        if independent:
            assert independent_histogram(w) == histogram
        result.append(dict(cost=w, words=counts[w], exact_maximum_v3=max(histogram),
                           full_independent_histogram_checked=independent,
                           inequality_violations=row["violations"], witnesses=witnesses))

    # A concrete refutation of an overstrong weighted-product proposal.
    n = 33933333
    digits = list(map(int, str(n)))
    p = prod(digits)
    v3, v7 = valuation(n,3), valuation(n,7)
    smooth = 3**v3 * 7**v7
    assert (p,v3,v7,smooth) == (19683,1,5,50421) and smooth > p
    weighted_counterexample = dict(
        proposed_false_claim="For every {3,7,9} word, its {3,7}-part is at most its digit product.",
        word=str(n), length=len(digits), product=p, v3=v3, v7=v7,
        smooth_part=smooth, product_divides=n%p==0,
        canonical_counterexample=n%(p*sum(digits))==0,
        limitation="Even length and no digit 7; this does not refute an odd-length or mixed-word version.")
    out = dict(fixed_cost=result, failed_weighted_claim=weighted_counterexample,
               scope="Exact finite-cost evidence, not an unrestricted valuation inequality or A398769 proof.")
    Path("fixed-cost-verification.json").write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    audit()
