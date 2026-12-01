"""One capped falsification of the factorial-cumulation integrality candidate.

This is not a new scan of A277439.  The candidate is the stronger assertion
Q(n)=product(c(d)**floor(n/d),2<=d<=n) is always an integer.  Every update
uses arbitrary-precision integers and the canonical proper-divisor
valuation recurrence.  The declared loop stops at its first negative
coordinate; an unvisited prime or suffix is never reported as checked.
"""

from hashlib import sha256
from pathlib import Path
import json


CAP = 100000
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def scalar_first_failure(p, limit):
    e = [0] * (limit + 1)
    proper_sums = [0] * (limit + 2)
    cumulative = 0
    maximum_abs_coordinate = 0
    for n in range(2, limit + 1):
        value, source = n, 0
        while value % p == 0:
            value //= p
            source += 1
        e[n] = source - proper_sums[n - 1] - proper_sums[n + 1]
        previous = cumulative
        cumulative += e[n] + proper_sums[n]
        maximum_abs_coordinate = max(maximum_abs_coordinate, abs(e[n]))
        if cumulative < 0:
            # Independent aggregation of the completed canonical coordinates.
            weighted = sum((n // d) * e[d] for d in range(2, n + 1))
            assert weighted == cumulative
            return {
                "prime": p, "first_negative_index_in_this_coordinate": n,
                "valuation_Q": cumulative,
                "previous_cumulative": previous,
                "e_p_c_n": e[n],
                "D_n_minus_one": proper_sums[n - 1],
                "D_n": proper_sums[n],
                "D_n_plus_one": proper_sums[n + 1],
                "maximum_abs_c_coordinate_encountered": maximum_abs_coordinate,
                "weighted_sum_agrees": True,
                "coordinate_prefix_sha256": sha256(
                    json.dumps(e[:n + 1], separators=(",", ":")).encode()
                ).hexdigest(),
            }
        for multiple in range(2 * n, limit + 2, n):
            proper_sums[multiple] += e[n]
    return None


def main():
    visited = []
    failure = None
    for p in PRIMES:
        visited.append(p)
        failure = scalar_first_failure(p, CAP)
        if failure is not None:
            break
    assert failure is not None
    assert (failure["prime"], failure["first_negative_index_in_this_coordinate"],
            failure["valuation_Q"]) == (2, 22575, -18)
    result = {
        "status": "The factorial-cumulation integrality candidate is false; A277439 remains open.",
        "candidate": "Q(n)=product(c(d)^floor(n/d),2<=d<=n) is an integer for every n",
        "declared_index_cap": CAP,
        "declared_primes": PRIMES,
        "visited_primes": visited,
        "stopped_at_first_negative_coordinate": True,
        "failure": failure,
        "limitations": [
            "No original-conjecture interval was extended.",
            "No later prime or unvisited suffix is claimed to be checked.",
            "Nonintegrality of this auxiliary product is not an A277439 counterexample.",
        ],
    }
    Path(__file__).with_name("factorial_cumulation_falsification.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
