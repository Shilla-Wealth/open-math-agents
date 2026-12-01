"""Five declared tests of H2-only odd-root paired-height positivity.

The first four k values come from saved term/divisor-height failures.
The final k=3**9 transfers the newly certified global odd-root failure
into the automatic H2 family n=2*k*k-1. No other roots are searched.
Only required scalar dependency states are computed.
"""

from functools import cache
from pathlib import Path
import json


PARAMETERS = (27, 99, 711, 723, 3 ** 9)
EXPECTED = ((167, -131), (986, -253), (13108, -8875),
            (7784, -5068), (1088356, -408370))


@cache
def factor(n):
    result = []
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent:
            result.append((p, exponent))
        p = 3 if p == 2 else p + 2
    if n > 1:
        result.append((n, 1))
    return tuple(result)


@cache
def proper(n):
    ds = [1]
    for p, exponent in factor(n):
        previous = ds[:]
        power = 1
        for _ in range(exponent):
            power *= p
            ds.extend(d * power for d in previous)
    return tuple(sorted(d for d in ds if 1 < d < n))


@cache
def U(n):
    return sum(t(d) for d in proper(n))


@cache
def H(p):
    assert factor(p) == ((p, 1),)
    return 1 if p == 2 else U(p - 1) + U(p + 1)


@cache
def t(n):
    if n < 2:
        return 0
    factors = factor(n)
    if n != 2 and factors == ((n, 1),):
        return 0
    return sum(e * H(p) for p, e in factors) - U(n - 1) - U(n + 1)


def main():
    rows = []
    for k, expected in zip(PARAMETERS, EXPECTED):
        n = 2 * k * k - 1
        assert k >= 3 and n % 2 == 1
        assert n - 1 == 2 * (k - 1) * (k + 1)
        assert n + 1 == 2 * k * k
        # Every prime of either displayed factorization is at most
        # k+1, and this strict square bound proves the H2 hypothesis.
        assert (k + 1) ** 2 < n + 1
        pair = (U(n - 1), U(n + 1))
        assert pair == expected
        rows.append({"k": k, "n": n, "automatic_H2_bound":
                     {"prime_upper_bound": k + 1,
                      "square": (k + 1) ** 2, "strict_threshold": n + 1},
                     "T_D_pair": pair, "T_S": sum(pair)})
    result = {
        "status": "The restricted positive-sign candidate survives these five tests; no theorem follows.",
        "definition": "T(2)=1 and T(c(p))=0 for every odd prime p",
        "declared_k_values": PARAMETERS,
        "derivation": "H(p)=U(p-1)+U(p+1) for odd prime p; U(m)=sum_(proper d|m)t(d); t(n)=sum_p v_p(n)H(p)-U(n-1)-U(n+1).",
        "cases": rows,
        "term_dependency_states": t.cache_info().currsize,
        "prime_weight_dependency_states": H.cache_info().currsize,
        "scope": "Exact scalar computations on five declared H2 roots; neither a prefix scan nor a full-rational noncancellation proof.",
    }
    Path(__file__).with_name("h2_square_probe_results.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
