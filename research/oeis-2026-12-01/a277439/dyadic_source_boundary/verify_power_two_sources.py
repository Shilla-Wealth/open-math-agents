#!/usr/bin/env python3
"""Fixed power-of-two tests of a proposed source-positivity lemma.

These are tests of auxiliary claims, not an original-conjecture scan.
The declared family is n=2^k, 2<=k<=32; only three decisive source
failures receive an independent top-down source expansion.
"""
from functools import cache
from math import isqrt
from pathlib import Path
import json

K = 32
bound = isqrt(2**K + 1)
sieve = bytearray(b'\x01') * (bound + 1)
sieve[:2] = b'\x00\x00'
for p in range(2, isqrt(bound) + 1):
    if sieve[p]:
        sieve[p*p:bound+1:p] = b'\x00' * ((bound-p*p)//p+1)
primes = [p for p in range(2, bound+1) if sieve[p]]


@cache
def proper(m):
    assert 1 <= m <= 2**K+1
    rest = m
    out = [1]
    for p in primes:
        if p*p > rest:
            break
        if rest % p == 0:
            old = out[:]
            power = 1
            while rest % p == 0:
                rest //= p; power *= p
                out.extend(d*power for d in old)
    if rest > 1:
        out += [d*rest for d in out[:]]
    return tuple(sorted(d for d in out if 1 < d < m))


@cache
def children(n):
    return proper(n-1) + proper(n+1)


@cache
def response(n):
    values = [int(n % (2**j) == 0) for j in range(1, K+1)]
    for d in children(n):
        assert d < n
        for j, value in enumerate(response(d)):
            values[j] -= value
    return tuple(values)


def expand_source(n, q):
    """Top-down integer source expansion; does not call response()."""
    nodes = {n}
    pending = [n]
    while pending:
        m = pending.pop()
        for d in children(m):
            if d not in nodes:
                nodes.add(d); pending.append(d)
    weights = dict.fromkeys(nodes, 0)
    weights[n] = 1
    value = 0
    for m in sorted(nodes, reverse=True):
        weight = weights[m]
        value += weight * int(m % q == 0)
        for d in children(m):
            weights[d] -= weight
    return value, len(nodes)


def main():
    rows = []
    for k in range(2, K+1):
        vector = response(2**k)
        assert all(x == 0 for x in vector[k:])
        rows.append({'k': k, 'n': 2**k, 'sources': vector[:k],
                     'valuation_2_c': sum(vector),
                     'valuation_2_S': k-sum(vector)})
    decisive = []
    for k, j, expected in ((16, 6, 0), (22, 6, -1), (23, 9, -4)):
        value, nodes = expand_source(2**k, 2**j)
        assert value == response(2**k)[j-1] == expected
        decisive.append({'k': k, 'j': j, 'n': 2**k, 'Q': 2**j,
                         'source_response': value, 'dag_nodes': nodes,
                         'top_down_audit_passed': True})
    assert all(row['valuation_2_c'] > row['k'] for row in rows if row['k'] >= 3)
    data = {'status': 'The two proposed componentwise positivity claims are false.',
            'scope': 'Only n=2^k for 2<=k<=32; three independently audited failures.',
            'warning': 'The observed positivity of the full sum is finite evidence only.',
            'rows': rows, 'decisive_failures': decisive,
            'memoized_source_states': response.cache_info().currsize}
    Path(__file__).with_name('power_two_source_checks.json').write_text(json.dumps(data, indent=2)+'\n')
    print(json.dumps({'decisive_failures': decisive,
                      'memoized_source_states': response.cache_info().currsize,
                      'all_assertions_passed': True}, indent=2))


if __name__ == '__main__':
    main()
