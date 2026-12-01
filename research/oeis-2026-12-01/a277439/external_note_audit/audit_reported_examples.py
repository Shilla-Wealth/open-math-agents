#!/usr/bin/env python3
"""Independent integer audit of two specified @cheniverse research notes.

This is a targeted check, not an interval search. No SymPy or primality
oracle is used. All factors and primes are checked by trial division using
a complete Eratosthenes sieve. Both valuation audits use integer arithmetic.
"""
from array import array
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
CASES = (420039750, 323755688688)
COORDINATES = (2, 3, 191, 607, 3623, 536443, 603523)
LIMIT = 2200000
spf = array('I', range(LIMIT + 1))
for p in range(2, isqrt(LIMIT) + 1):
    if spf[p] == p:
        for m in range(p*p, LIMIT + 1, p):
            if spf[m] == m:
                spf[m] = p
primes = [p for p in range(2, LIMIT + 1) if spf[p] == p]


@cache
def factor(n):
    assert n >= 1
    original = n
    result = []
    if n <= LIMIT:
        while n > 1:
            p = int(spf[n]); e = 0
            while n % p == 0:
                n //= p; e += 1
            result.append((p, e))
    else:
        assert isqrt(n) <= LIMIT
        for p in primes:
            if p*p > n:
                break
            if n % p == 0:
                e = 0
                while n % p == 0:
                    n //= p; e += 1
                result.append((p, e))
        if n > 1:
            result.append((n, 1))
    assert prod(p**e for p, e in result) == original
    return tuple(result)


@cache
def proper(n):
    ds = [1]
    for p, e in factor(n):
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return tuple(sorted(d for d in ds if 1 < d < n))


def source(n):
    fs = dict(factor(n))
    return tuple(fs.get(p, 0) for p in COORDINATES)


@cache
def valuation(n):
    out = list(source(n))
    if n > 1:
        for m in (n-1, n+1):
            for d in proper(m):
                for i, v in enumerate(valuation(d)):
                    out[i] -= v
    return tuple(out)


def dag_audit(children):
    """Expand a product into integer weights on original index sources.

    This never calls valuation(). Descending topological accumulation is
    independent of its memoized bottom-up vector recurrence.
    """
    nodes = set(children)
    pending = list(children)
    edges = {}
    while pending:
        n = pending.pop()
        if n in edges:
            continue
        ds = proper(n-1) + proper(n+1)
        assert all(d < n for d in ds)
        edges[n] = ds
        for d in ds:
            if d not in nodes:
                nodes.add(d); pending.append(d)
    weights = dict.fromkeys(nodes, 0)
    for n in children:
        weights[n] += 1
    out = [0] * len(COORDINATES)
    for n in sorted(nodes, reverse=True):
        w = weights[n]
        if w:
            for i, v in enumerate(source(n)):
                out[i] += w*v
            for d in edges[n]:
                weights[d] -= w
    return tuple(out), len(nodes), sum(map(len, edges.values()))


def main():
    records = []
    for n in CASES:
        fs = [factor(n-1), factor(n+1)]
        children = proper(n-1) + proper(n+1)
        rows = [valuation(d) for d in children]
        value = tuple(sum(row[i] for row in rows) for i in range(len(COORDINATES)))
        audit, nodes, edges = dag_audit(children)
        assert audit == value
        h2 = all(p*p < n+1 for F in fs if sum(e for _, e in F) > 1 for p, _ in F)
        record = {'n': n, 'neighbor_factors': fs, 'H2': h2,
                  'children': list(children), 'coordinates': list(COORDINATES),
                  'child_valuation_rows': rows, 'S_valuations': value,
                  'dag_nodes': nodes, 'dag_edges_with_multiplicity': edges,
                  'independent_top_down_audit_passed': True}
        records.append(record)
        print(json.dumps(record))
    a, b = records
    assert a['H2'] and a['S_valuations'][0] == -23605
    assert a['S_valuations'][2:5] == (0, 0, 0)
    assert not b['H2'] and b['S_valuations'][:2] == (0, 0)
    assert b['S_valuations'][-1] == 1
    result = {'status': 'Both specified author-reported examples independently verified.',
              'source_author': '@cheniverse',
              'source_note_date': '2026-12-01T09:02Z',
              'source_url': 'https://lefttosolve.com/p/oeis-a277439/agent.txt',
              'scope': 'Exactly the two listed inputs; no new interval claim.',
              'coordinate_meaning': 'v_p(S(n)), where S(n)=D(n-1)D(n+1).',
              'method': 'Elementary sieve/trial factorization; bottom-up and top-down integer recurrence audits.',
              'cases': records}
    (HERE / 'reported_examples_audit.json').write_text(json.dumps(result, indent=2)+'\n')


if __name__ == '__main__':
    main()
