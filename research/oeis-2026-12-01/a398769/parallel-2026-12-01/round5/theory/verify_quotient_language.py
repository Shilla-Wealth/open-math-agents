#!/usr/bin/env python3
"""Exact implementation audits for the terminal quotient language theorem.

The arbitrary-length claims are proved in quotient_language.md.  These checks
audit its formulas and give symbolic exact witnesses whose source words can be
far too long to materialize.  Python's standard library is sufficient.
"""
from __future__ import annotations

from hashlib import sha256
from itertools import product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DOMAIN = (11, 13, 17, 19)
REPRESENTATIVES = (1131, 1133, 1113, 1111)


def valuation(n, prime):
    assert n > 0
    result = 0
    while n % prime == 0:
        result += 1; n //= prime
    return result


def repunit_mod(length, modulus):
    """Return R_length modulo modulus without creating the decimal word."""
    residue = pow(10, length, 9*modulus)
    assert residue % 9 == 1
    return (residue-1)//9


def audit_orders_and_cosets():
    order_rows = []
    for k in range(4, 25):
        modulus = 10**k
        order = 2**(k-2)*5**(k-1)
        assert pow(3, order, modulus) == 1
        assert pow(3, order//2, modulus) != 1
        assert pow(3, order//5, modulus) != 1
        order_rows.append({'decimal_precision': k, 'exact_order': str(order)})
    subgroup80 = {pow(3, i, 80) for i in range(4)}
    assert subgroup80 == {1, 3, 9, 27}
    cosets = [{s*h % 80 for h in subgroup80} for s in REPRESENTATIVES]
    assert len(set.union(*cosets)) == sum(map(len, cosets)) == 16
    assert set.union(*cosets) == {n for n in range(80) if n % 20 in DOMAIN}
    coverage = []
    for k in (4, 5, 6):
        modulus = 10**k; order = 2**(k-2)*5**(k-1)
        prefix = ((10**(k-4)-1)//9)*10**4
        residues = set()
        for short in REPRESENTATIVES:
            s = prefix+short; x = s
            for _ in range(order):
                residues.add(x)
                x = 3*x % modulus
            assert x == s
        assert len(residues) == modulus//5
        assert all(n % 20 in DOMAIN for n in residues)
        coverage.append({'decimal_precision': k, 'all_admissible_residues_covered': True,
                         'residues': len(residues)})
    return {'orders': order_rows, 'cosets_mod80': [sorted(c) for c in cosets],
            'complete_suffix_orbit_checks': coverage}


def suffix_certificate(residue, width=4, leading_width=10):
    assert width >= 4 and 0 <= residue < 10**width and residue % 20 in DOMAIN
    modulus = 10**width
    # Using all sixteen four-digit endings can select a smaller exponent than
    # the four representatives needed for the existence proof.
    prefix = ((10**(width-4)-1)//9)*10**4
    suffixes = {prefix+int(''.join(ds)) for ds in product('13', repeat=4)}
    order = 2**(width-2)*5**(width-1)
    x = residue
    for r in range(1, order+1):
        x = 3*x % modulus
        if x in suffixes:
            suffix = x; break
    else:
        raise AssertionError('The suffix orbit coverage theorem failed')

    # Lift the unique repunit length one ternary digit at a time.
    length = 0; step = 1
    for _ in range(r):
        next_modulus = 3*step
        candidates = [length+j*step for j in range(3)
                      if (pow(10, width, next_modulus)*
                          repunit_mod(length+j*step, next_modulus)+suffix) % next_modulus == 0]
        assert len(candidates) == 1
        length = candidates[0]; step = next_modulus
    assert step == 3**r
    higher = 3*step
    exact_lengths = []
    for j in range(3):
        candidate = length+j*step
        a_mod = (pow(10, width, higher)*repunit_mod(candidate, higher)+suffix) % higher
        assert a_mod % step == 0
        if a_mod != 0:
            exact_lengths.append(candidate)
    assert len(exact_lengths) == 2
    length = exact_lengths[0]
    if (length+width) % 2 == 0:
        length += higher
    denominator = 3**(r+2)
    denominator_digits = len(str(denominator))
    minimum_length = denominator_digits+leading_width
    period = 2*higher
    if length < minimum_length:
        length += ((minimum_length-length+period-1)//period)*period
    assert length >= 1 and (length+width) % 2 == 1
    a_mod = (pow(10, width, higher)*repunit_mod(length, higher)+suffix) % higher
    assert a_mod in (step, 2*step)
    quotient_suffix = suffix*pow(pow(3, r, modulus), -1, modulus) % modulus
    assert quotient_suffix == residue

    # Exact leading digits follow without materializing A.  With C=9s-10^k,
    # q=(10^(L+k)+C)/3^(r+2).  The remainder gaps below exceed |C| after
    # multiplication by 10^(L+k-h-leading_width+1), because that exponent is
    # at least k+1.  No floating logarithm is used.
    scale = 10**(denominator_digits+leading_width-1)
    leading, remainder = divmod(scale, denominator)
    assert 10**(leading_width-1) <= leading < 10**leading_width
    assert 0 < remainder < denominator
    constant = 9*suffix-modulus
    exponent = length+width-denominator_digits-leading_width+1
    assert exponent >= width+1 and abs(constant) < 10**(width+1)
    source_sum = length+sum(map(int, str(suffix)))
    source_threes = str(suffix).count('3')
    deficit = length+width+source_threes+valuation(source_sum, 3)-r
    assert deficit > 0
    return {
        'requested_suffix_width': width,
        'requested_suffix': str(residue).zfill(width),
        'source_suffix': str(suffix),
        'exact_removed_three_valuation': r,
        'all_one_prefix_length': str(length),
        'source_total_length': str(length+width),
        'source_length_is_odd': True,
        'source_formula': f'10^{width} * R_L + {suffix}',
        'source_residue_mod_3_to_r_plus_1': str(a_mod),
        'terminal_quotient_mod3': a_mod//step,
        'terminal_quotient_suffix': str(quotient_suffix).zfill(width),
        'terminal_quotient_leading_digits': str(leading),
        'leading_digits_verified_by_exact_integer_gaps': True,
        'remaining_three_adic_deficit': str(deficit),
        'is_counterexample': False,
    }


def universal_block_certificate(k):
    r = 3*k+3; length = 3**r; denominator = 3**(r+2)
    assert length >= (r+k+2)*10**k
    assert pow(10, length, denominator) == 1
    assert pow(10, length, 3*denominator) != 1
    # Long division constructs the repeating block of 1/3^(r+2) exactly.
    remainder = 1
    visited = bytearray(length)
    digits = bytearray()
    for _ in range(length):
        assert remainder % 9 == 1
        grid_index = (remainder-1)//9
        assert 0 <= grid_index < length and not visited[grid_index]
        visited[grid_index] = 1
        digit, remainder = divmod(10*remainder, denominator)
        digits.append(digit)
    assert remainder == 1 and all(visited)
    leading_zeros = next(i for i, d in enumerate(digits) if d)
    assert leading_zeros <= r+2
    block_count = 10**k; rolling_modulus = 10**(k-1)
    value = 0
    for digit in digits[:k]: value = 10*value+digit
    cyclic_counts = [0]*block_count
    for i in range(length):
        cyclic_counts[value] += 1
        value = (value % rolling_modulus)*10+digits[(i+k) % length]
    canonical_counts = [0]*block_count
    value = 0
    for digit in digits[leading_zeros:leading_zeros+k]: value = 10*value+digit
    for i in range(leading_zeros, length-k+1):
        canonical_counts[value] += 1
        if i < length-k:
            value = (value % rolling_modulus)*10+digits[i+k]
    lower = length//block_count
    assert min(cyclic_counts) >= lower
    assert min(canonical_counts) >= lower-(leading_zeros+k-1) >= 1
    canonical_ascii = bytes(d+48 for d in digits[leading_zeros:])
    return {
        'block_width': k, 'removed_three_valuation': r,
        'source_all_one_length': length, 'denominator': denominator,
        'canonical_quotient_digits': length-leading_zeros,
        'removed_padding_zeros': leading_zeros,
        'distinct_canonical_blocks': sum(n > 0 for n in canonical_counts),
        'minimum_cyclic_occurrences': min(cyclic_counts),
        'minimum_canonical_occurrences': min(canonical_counts),
        'proved_cyclic_lower_bound': lower,
        'canonical_quotient_sha256': sha256(canonical_ascii).hexdigest(),
        'all_remainders_1_mod9_visited_exactly_once': True,
        'remaining_three_adic_deficit': length,
        'is_counterexample': False,
    }


def compression_diagnostic():
    word = '313111111111111131111'
    number = int(word)
    length = len(word); threes = word.count('3'); digit_sum = sum(map(int, word))
    r = valuation(number, 3)
    deficit = length+threes+valuation(digit_sum, 3)-r
    rows = []
    for position in range(length-2):
        if word[position:position+3] != '111':
            continue
        new_word = word[:position]+'3'+word[position+3:]
        new_number = int(new_word)
        prefix = int(word[:position] or '0')
        suffix_length = length-position-3
        difference = 18*(55*prefix+6)*10**suffix_length
        assert number-new_number == difference
        new_r = valuation(new_number, 3)
        difference_r = valuation(difference, 3)
        new_sum = sum(map(int, new_word))
        new_deficit = len(new_word)+new_word.count('3')+valuation(new_sum, 3)-new_r
        assert new_sum == digit_sum
        assert len(new_word)+new_word.count('3') == length+threes-1
        assert ((new_deficit <= deficit) == (new_r >= r-1) == (difference_r >= r-1))
        rows.append({'position_from_left_zero_based': position, 'prefix': str(prefix),
                     'compressed_word': new_word, 'compressed_three_valuation': new_r,
                     'difference_three_valuation': difference_r,
                     'compressed_deficit': new_deficit})
    assert (length, threes, digit_sum, r, deficit) == (21, 3, 27, 12, 15)
    assert len(rows) == 13
    assert max(row['compressed_three_valuation'] for row in rows) == 7
    assert min(row['compressed_deficit'] for row in rows) == 19
    return {'source': word, 'length': length, 'digit_threes': threes,
            'digit_sum': digit_sum, 'three_valuation': r, 'deficit': deficit,
            'all_single_111_compressions_increase_deficit': True,
            'compression_cases': rows, 'is_counterexample': False}


def main():
    output = {
        'status': 'all exact checks passed',
        'scope': ('Implementation audits and symbolic witnesses for the arbitrary-length '
                  'human theorem in quotient_language.md. No original conjecture or '
                  'weighted valuation inequality is proved by these checks.'),
        'group_checks': audit_orders_and_cosets(),
        'symbolic_terminal_suffix_witnesses': [
            suffix_certificate(u) for u in (11, 13, 17, 19, 1233, 1357, 9999, 7319, 9093)],
        'universal_block_witnesses': [universal_block_certificate(k) for k in (1, 2, 3)],
        'compression_diagnostic': compression_diagnostic(),
    }
    (HERE/'quotient-language-verification.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({'status': output['status'],
                      'symbolic_suffix_witnesses': len(output['symbolic_terminal_suffix_witnesses']),
                      'canonical_block_counts': [x['distinct_canonical_blocks']
                                                 for x in output['universal_block_witnesses']]}, indent=2))


if __name__ == '__main__': main()
