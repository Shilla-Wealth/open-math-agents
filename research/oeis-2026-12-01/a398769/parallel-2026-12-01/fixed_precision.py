"""Exact witnesses showing the limits of bounded 3/7-adic filters.

These are NOT counterexamples to A398769.  The fixed-precision construction
has unbounded digit length, but its product exponents exceed the precision
being tested.  No random arithmetic or floating-point test is used.
"""

from math import comb, gcd, prod
import json
from pathlib import Path


def geom_mod(base, count, modulus):
    """Return (base**count, sum(base**i for i in range(count))) modulo m.

    Binary concatenation works even if base-1 is not invertible modulo m.
    """
    assert count >= 0 and modulus > 0
    power, total = 1 % modulus, 0
    chunk_power, chunk_total = base % modulus, 1 % modulus
    while count:
        if count & 1:
            total = (total + power * chunk_total) % modulus
            power = power * chunk_power % modulus
        chunk_total = chunk_total * (1 + chunk_power) % modulus
        chunk_power = chunk_power * chunk_power % modulus
        count >>= 1
    return power, total


def valuation(n, p):
    assert n > 0 and p > 1
    answer = 0
    while n % p == 0:
        n //= p
        answer += 1
    return answer


def fixed_precision(r, s):
    """Compact description of a word divisible by 3**r * 7**s.

    r>=2, s>=1.  In an all-3 word of odd length L, change m digits to 7
    at positions 0,h,...,(m-1)h, where h=phi(3**r*7**s).  Digits are
    indexed from the units digit.  No enormous decimal string is required.
    """
    assert r >= 2 and s >= 1
    modulus = 3**r * 7**s
    period = 12 * 3**(r-1) * 7**(s-1)
    length = period * (2 * modulus - 1) + 1
    assert period % 2 == 0 and length % 2 == 1
    assert pow(10, period, modulus) == 1
    repunit = geom_mod(10, length, modulus)[1]
    assert repunit == 1
    m0 = (-3 * repunit * pow(4, -1, modulus)) % modulus
    sevens = m0 + modulus
    coefficient = 5 if modulus % 4 == 3 else 7
    assert 4 * sevens == coefficient * modulus - 3
    threes = length - sevens
    digit_sum = 3 * length + 4 * sevens
    assert modulus <= sevens < 2 * modulus
    assert (sevens - 1) * period < length
    assert threes >= r and sevens >= s and digit_sum % 9 == 0

    def value_mod(q):
        return (3 * geom_mod(10, length, q)[1]
                + 4 * geom_mod(pow(10, period, q), sevens, q)[1]) % q

    assert value_mod(modulus) == 0
    actual = {}
    for p in (3, 7):
        exponent = 0
        while value_mod(p ** (exponent + 1)) == 0:
            exponent += 1
        actual[str(p)] = exponent
    assert actual["3"] == r == valuation(digit_sum, 3)
    required = {
        "3": threes + valuation(digit_sum, 3),
        "7": sevens + valuation(digit_sum, 7),
    }
    assert any(actual[p] < required[p] for p in actual)
    exceptional_gap = length - (sevens - 1) * period
    assert exceptional_gap > period

    # A second, direct construction independently checks the smallest case.
    direct = None
    if length < 10000:
        digits = [3] * length
        for i in range(sevens):
            digits[i * period] = 7
        n = 0
        for d in reversed(digits):
            n = 10 * n + d
        assert n % modulus == 0
        assert sum(digits) == digit_sum
        assert all(valuation(n, p) == actual[str(p)] for p in (3, 7))
        direct = "verified using independently assembled Python integer"
    return dict(precision_3=r, precision_7=s, modulus=str(modulus),
                spacing=period, length=length, count_3=threes, count_7=sevens,
                digit_sum=digit_sum, actual_valuations=actual,
                required_valuations=required, direct_check=direct,
                primitive_certificate=dict(ordinary_seven_gap=period,
                                           unique_long_seven_gap=exceptional_gap),
                is_counterexample=False)


def moment_carries(n):
    """Exact base-9 carries of the binomial expansion 10**i=(1+9)**i."""
    digits = list(map(int, str(n)))[::-1]
    moments = [sum(comb(i, j) * digits[i] for i in range(j, len(digits)))
               for j in range(len(digits))]
    assert sum(9**j * value for j, value in enumerate(moments)) == n
    carry, records = 0, []
    for j, moment in enumerate(moments):
        total = moment + carry
        records.append(dict(index=j, moment=moment, incoming_carry=carry,
                            residue_mod_9=total % 9))
        if total % 9:
            break
        carry = total // 9
    return dict(n=str(n), digit_product=str(prod(digits)), digit_sum=sum(digits),
                valuation_3=valuation(n, 3),
                required_valuation_3=valuation(prod(digits) * sum(digits), 3),
                carries=records)


def audit_small_helpers():
    for base in range(2, 14):
        for length in range(31):
            for modulus in (1, 3, 7, 9, 21, 27, 49, 63, 81, 343):
                power, total = geom_mod(base, length, modulus)
                assert power == pow(base, length, modulus)
                assert total == sum(base**i for i in range(length)) % modulus


def main():
    audit_small_helpers()
    examples = [fixed_precision(r, s) for r, s in ((2, 1), (3, 2), (6, 4), (10, 10))]
    output = dict(
        status="verified witnesses to failure of fixed precision, not original counterexamples",
        fixed_precision_examples=examples,
        moment_carries=[moment_carries(n) for n in (33777, 97335, 357937935933375)],
    )
    text = json.dumps(output, indent=2) + "\n"
    Path(__file__).with_name("fixed_precision_results.json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
