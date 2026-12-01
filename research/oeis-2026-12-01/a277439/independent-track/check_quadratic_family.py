"""Independent checks for n = 2*p^2 - 1 and 2*p^2 + 1 in A277439.

The canonical recurrence check uses an integer valuation sieve, independent
of the universal kernel and the proposed closed formula. All arithmetic is
exact Python integer arithmetic. No saved state, third-party package, or
network access is needed.
"""

from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import json


@lru_cache(None)
def divisors(n):
    assert n >= 1
    result = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            result.append(d)
            if d * d != n:
                result.append(n // d)
    return tuple(sorted(result))


@lru_cache(None)
def kernel(a, b):
    assert a >= 1
    value = int(b == 0)
    for epsilon in (-1, 1):
        for q in divisors(gcd(a, b - epsilon)):
            if q >= 2:
                value -= kernel(a // q, (b - epsilon) // q)
    return value


def prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, isqrt(n) + 1))


def power_exponent(n, base):
    """Return r >= 0 for n=base^r, or None if no such r exists."""
    assert n >= 1 and base >= 2
    exponent = 0
    while n % base == 0:
        n //= base
        exponent += 1
    return exponent if n == 1 else None


def canonical_valuation(n, p):
    """Compute v_p(c(n)) from the original proper-divisor recurrence.

    Before index k is processed, denominator[m] contains all already-known
    proper-divisor contributions. In particular, every proper divisor >= 2
    of k-1 or k+1 is < k. After computing e_p(k), add it to every proper
    multiple m>=2*k. The omitted c(1)=1 factors have valuation zero.
    """
    denominator = [0] * (n + 2)
    value = 0
    for k in range(2, n + 1):
        reduced, source = k, 0
        while reduced % p == 0:
            reduced //= p
            source += 1
        value = source - denominator[k - 1] - denominator[k + 1]
        if value:
            for m in range(2 * k, n + 2, k):
                denominator[m] += value
    return value


def alias_terms(n, p):
    result = []
    modulus, exponent = p, 1
    while modulus <= n:
        lo = n // (modulus + 1) + 1
        hi = (n - 1) // (modulus - 1)
        for a in range(lo, hi + 1):
            b = n - a * modulus
            result.append({
                "r": exponent,
                "a": a,
                "b": b,
                "coefficient": kernel(a, b),
            })
        modulus *= p
        exponent += 1
    return result


def predicted_minus(p):
    if p == 2:
        return -3, "prime_2_direct_case"
    if p == 3:
        return -4, "prime_3_exception"
    if power_exponent(p + 1, 2) is not None:
        return -2, "mersenne_prime_gt_3"
    if power_exponent(2 * p - 1, 3) is not None:
        return -2, "twice_prime_minus_1_power_of_3"
    return -3, "ordinary_case"


def plus_corrections(p):
    r = (power_exponent((2 * p + 1) // 5, 3)
         if (2 * p + 1) % 5 == 0 else None)
    s = (power_exponent((p + 1) // 3, 2)
         if (p + 1) % 3 == 0 else None)
    first = r is not None and r >= 1 and r % 2 == 1
    second = s is not None and s >= 1
    return first, second, r, s


def predicted_plus(p):
    if p == 2:
        return -3, "prime_2_direct_case"
    first, second, r, s = plus_corrections(p)
    assert not (first and second)
    if first:
        return -2, "five_times_odd_power_of_3"
    if second:
        parity = "odd" if s % 2 else "even"
        return -3 + (-1) ** s, "three_times_power_of_2_" + parity
    return -3, "ordinary_case"


def prime_factors(n):
    result = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            result.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result


def main():
    # Check the auxiliary coefficient identities, including all base cases.
    endpoint_checks = 0
    odd_coefficient_checks = 0
    plus_odd_coefficient_checks = 0
    second_endpoint_checks = 0
    third_endpoint_checks = 0
    for a in range(1, 513):
        r2 = power_exponent(a, 2)
        expected_endpoint = (-1) ** r2 if r2 is not None else 0
        assert kernel(a, a - 1) == expected_endpoint, ("endpoint", a)
        assert kernel(a, -(a - 1)) == expected_endpoint, ("symmetry", a)
        endpoint_checks += 2
        expected_second = int(a == 2) - (kernel(a // 3, a // 3 - 1) if a % 3 == 0 else 0)
        assert kernel(a, a - 2) == expected_second, ("second_endpoint", a)
        second_endpoint_checks += 1
        if a % 2 == 0:
            k = a // 2
            expected_third = -kernel(k, k - 2) - kernel(k, k - 1)
            if a % 4 == 0:
                expected_third -= kernel(a // 4, a // 4 - 1)
            assert kernel(a, a - 3) == expected_third, ("third_endpoint", a)
            third_endpoint_checks += 1
        if a % 2:
            r3 = power_exponent(a, 3)
            expected_lower = (-1) ** r3 if r3 is not None else 0
            assert kernel(a, (a - 1) // 2) == expected_lower, ("lower", a)
            assert kernel(a, (a + 1) // 2) == 0, ("upper", a)
            odd_coefficient_checks += 2
            assert kernel(a, (a + 3) // 2) == 0, ("further_upper", a)
            expected_further_lower = int(a == 3)
            if a % 5 == 0:
                expected_further_lower -= kernel(a // 5, (a // 5 - 1) // 2)
            assert kernel(a, (a - 3) // 2) == expected_further_lower, ("further_lower", a)
            plus_odd_coefficient_checks += 2

    rows = []
    for p in range(2, 158):
        if not prime(p):
            continue
        for offset in (-1, 1):
            n = 2 * p * p + offset
            terms = alias_terms(n, p)
            if offset == -1:
                # These five minus-family bands are exact even at p=2.
                expected_bands = [
                    (1, 2 * p - 1, p - 1),
                    (1, 2 * p, -1),
                    (1, 2 * p + 1, -p - 1),
                    (1, 2 * p + 2, -2 * p - 1),
                    (2, 2, -1),
                ]
                formula_value, family_case = predicted_minus(p)
                if p > 2:
                    assert kernel(2 * p, -1) == -2
                    assert kernel(2 * p + 1, -p - 1) == 0
                    assert not (power_exponent(p + 1, 2) is not None and
                                power_exponent(2 * p - 1, 3) is not None)
            else:
                if p == 2:
                    expected_bands = [(1, a, 9 - 2 * a) for a in range(4, 9)] + [(2, 2, 1)]
                else:
                    expected_bands = [
                        (1, 2 * p - 1, p + 1),
                        (1, 2 * p, 1),
                        (1, 2 * p + 1, 1 - p),
                        (1, 2 * p + 2, 1 - 2 * p),
                    ]
                    if p == 3:
                        expected_bands.append((1, 9, -8))
                        assert kernel(9, -8) == 0
                    expected_bands.append((2, 2, 1))
                formula_value, family_case = predicted_plus(p)
                if p > 2:
                    assert kernel(2 * p, 1) == -2
                    assert kernel(2 * p - 1, p + 1) == 0
                    first, second, r, s = plus_corrections(p)
                    assert kernel(2 * p + 1, 1 - p) == int(first)
                    assert kernel(2 * p + 2, 1 - 2 * p) == ((-1) ** s if second else 0)
                    assert not (first and second)
            assert [(t["r"], t["a"], t["b"]) for t in terms] == expected_bands
            alias_value = sum(t["coefficient"] for t in terms)
            direct_value = canonical_valuation(n, p)
            assert direct_value == alias_value == formula_value, (p, offset, direct_value, alias_value, formula_value)
            assert formula_value < 0 and n % p != 0
            neighboring_primes = sorted(set(prime_factors(n - 1) + prime_factors(n + 1)))
            in_h2 = all(q * q < n + 1 for q in neighboring_primes)
            if offset == -1:
                assert in_h2 == (p > 2)
            rows.append({
                "p": p,
                "offset": offset,
                "n": n,
                "case": family_case,
                "canonical_recurrence_valuation": direct_value,
                "kernel_alias_valuation": alias_value,
                "closed_formula_valuation": formula_value,
                "alias_terms": terms,
                "neighboring_prime_factors": neighboring_primes,
                "in_residual_H2_family": in_h2,
            })

    counts = {"minus": {}, "plus": {}}
    h2_primes = {"minus": [], "plus": []}
    for row in rows:
        family = "minus" if row["offset"] == -1 else "plus"
        counts[family][row["case"]] = counts[family].get(row["case"], 0) + 1
        if row["in_residual_H2_family"]:
            h2_primes[family].append(row["p"])
    result = {
        "minus_claim": "v_p(c(2*p^2-1)) is -4 for p=3; -2 for p>3 satisfying either the Mersenne condition or 2*p-1 a power of 3; -3 otherwise, including p=2",
        "plus_claim": "v_p(c(2*p^2+1)) is -3 plus 1 when 2*p+1=5*3^r with odd r>=1, plus (-1)^s when p+1=3*2^s with s>=1; these corrections are disjoint, and p=2 also has value -3",
        "status": "Exact finite independent checks of separately proved mathematical infinite families; not a solution of full A277439 and not a Lean proof",
        "arithmetic": "Exact Python integers; exhaustive trial-division primality in the stated finite range",
        "canonical_recurrence_method": "Independent proper-divisor valuation sieve, not the universal kernel",
        "prime_bound_inclusive": 157,
        "prime_cases_per_family": len(rows) // 2,
        "total_index_cases": len(rows),
        "maximum_n": max(row["n"] for row in rows),
        "auxiliary_endpoint_checks": endpoint_checks,
        "auxiliary_odd_coefficient_checks": odd_coefficient_checks,
        "auxiliary_plus_odd_coefficient_checks": plus_odd_coefficient_checks,
        "auxiliary_second_endpoint_checks": second_endpoint_checks,
        "auxiliary_third_endpoint_checks": third_endpoint_checks,
        "case_counts": counts,
        "H2_primes_in_finite_check": h2_primes,
        "all_checks_passed": True,
        "rows": rows,
    }
    destination = Path(__file__).with_name("quadratic_family_checks.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "rows"}, indent=2))


if __name__ == "__main__":
    main()
