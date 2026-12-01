"""Exact certificate for one bounded binary-odd repair construction.

No numerical solver, old sieve, or originating valuation implementation is
imported. Canonical valuations are computed by memoized trial-divisor
recursion; the fixed seed is checked separately with literal Fraction.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json


@cache
def divisors(n):
    out = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d*d != n:
                out.append(n // d)
    return tuple(sorted(out))


def proper(n):
    return tuple(d for d in divisors(n) if 1 < d < n)


def prime(n):
    return n >= 2 and divisors(n) == (1, n)


def factor(n):
    out = {}
    d = 2
    while d*d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


@cache
def vector(n):
    if n <= 1:
        return ()
    value = factor(n)
    for m in (n - 1, n + 1):
        for d in proper(m):
            assert 1 < d < n
            for p, e in vector(d):
                value[p] = value.get(p, 0) - e
    return tuple(sorted((p, e) for p, e in value.items() if e))


def block_vector(block):
    value = defaultdict(int)
    for n in block:
        for p, e in vector(n):
            value[p] += e
    return {p: e for p, e in value.items() if e}


@cache
def rational(n):
    if n <= 1:
        return Fraction(1)
    denominator = Fraction(1)
    for m in (n - 1, n + 1):
        for d in proper(m):
            denominator *= rational(d)
    return Fraction(n) / denominator


def universe(cert):
    limit = cert['limit']
    seed = set(cert['seed'])
    blocks = [(n,) for n in cert['singleton_indices']]
    assert len(set(cert['singleton_indices'])) == len(blocks)
    assert all(n % 2 and 3 <= n <= limit and n not in seed
               for n in cert['singleton_indices'])
    for p in range(3, (limit + 1)//2 + 1, 2):
        if not prime(p):
            continue
        for sign in (-1, 1):
            n = 2*p + sign
            if n <= limit and p not in seed and n not in seed:
                blocks.append((p, n))
    assert len(blocks) == len(set(blocks))
    return blocks


def prune(blocks, values, seed_value):
    """All-negative zero-source rows force their incident columns to zero."""
    active = set(range(len(blocks)))
    traces = []
    while True:
        rows = defaultdict(list)
        for j in sorted(active):
            for p, e in values[j].items():
                rows[p].append((j, e))
        witnesses = {}
        for p, row in sorted(rows.items()):
            if seed_value.get(p, 0) == 0 and all(e < 0 for _, e in row):
                for j, _ in row:
                    witnesses.setdefault(j, p)
        if not witnesses:
            return sorted(active), traces
        traces.append([
            {'block': list(blocks[j]), 'prime': p, 'coefficient': values[j][p]}
            for j, p in sorted(witnesses.items())
        ])
        active.difference_update(witnesses)


def check(cert):
    blocks = universe(cert)
    assert len(blocks) == cert['expected_initial_blocks']
    values = [block_vector(b) for b in blocks]
    seed_value = block_vector(cert['seed'])
    seed_fraction = prod((rational(n) for n in cert['seed']), start=Fraction(1))
    known_seed = Fraction(2 * 3**12 * 5**2 * 7, 13 * 41**2)
    assert seed_fraction == known_seed
    assert seed_value == {2: 1, 3: 12, 5: 2, 7: 1, 13: -1, 41: -2}
    # Separate boundary audit of the overlap example used in the proof note.
    assert rational(13) == Fraction(13, 42)
    assert rational(25) == Fraction(175, 19968)
    D48 = prod((rational(d) for d in proper(48)), start=Fraction(1))
    completion = 2 * D48 * rational(13) * rational(25)
    assert completion == 9216
    overlaps = (rational(13), rational(25), rational(13) * rational(25))
    overlap_numerators = [value.numerator for value in overlaps]
    assert overlap_numerators == [13, 175, 25]
    assert all(9216 % numerator for numerator in overlap_numerators)
    active, traces = prune(blocks, values, seed_value)
    assert [len(t) for t in traces] == cert['expected_pruned_counts']
    assert len(active) == cert['expected_remaining_blocks']
    weights = {int(p): w for p, w in cert['prime_weights'].items()}
    capacity = {int(n): w for n, w in cert['index_capacity_weights'].items()}
    assert all(prime(p) and isinstance(w, int) and w >= 0
               for p, w in weights.items())
    assert all(n % 2 and n not in cert['seed'] and isinstance(w, int) and w >= 0
               for n, w in capacity.items())
    inequalities = []
    for j in active:
        lhs = sum(weights.get(p, 0) * e for p, e in values[j].items())
        rhs = sum(capacity.get(n, 0) for n in blocks[j])
        assert lhs <= rhs, (blocks[j], lhs, rhs)
        inequalities.append({'block': list(blocks[j]), 'weighted_value': lhs,
                             'capacity_bound': rhs, 'slack': rhs - lhs})
    seed_score = sum(weights.get(p, 0) * e for p, e in seed_value.items())
    cap_score = sum(capacity.values())
    assert seed_score == cert['expected_weighted_seed']
    assert cap_score == cert['expected_total_capacity']
    assert seed_score + cap_score == -cert['strict_margin'] < 0
    return {
        'status': 'Exact finite capacity obstruction verified; no universal A277439 proof.',
        'limit': cert['limit'], 'seed': cert['seed'],
        'initial_blocks': len(blocks), 'pruned_counts': [len(t) for t in traces],
        'remaining_blocks': len(active),
        'prime_weights': len(weights), 'capacity_weights': len(capacity),
        'weighted_seed': seed_score, 'total_capacity': cap_score,
        'strict_margin': -(seed_score + cap_score),
        'literal_seed_fraction': [seed_fraction.numerator, seed_fraction.denominator],
        'overlap_example': {'M': 47, 'p': 23, 'K': 9216,
                            'nonempty_overlap_numerators': overlap_numerators,
                            'none_divides_K': True},
        'pruning_witnesses': traces,
        'block_inequalities': inequalities,
        'failures': [],
    }


if __name__ == '__main__':
    here = Path(__file__).parent
    result = check(json.loads((here / 'capacity_certificate.json').read_text()))
    (here / 'capacity_certificate_check.json').write_text(
        json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items()
                      if k not in ('pruning_witnesses', 'block_inequalities')}, indent=2))
