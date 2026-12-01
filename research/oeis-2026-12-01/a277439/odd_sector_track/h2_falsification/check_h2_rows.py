#!/usr/bin/env python3
"""Factor the two neighbors and independently verify antiparallel witnesses."""
import csv
import importlib.util
import json
from pathlib import Path
import time

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    'sector_verify', here.parent / 'verify_sector_examples.py')
independent = importlib.util.module_from_spec(spec)
spec.loader.exec_module(independent)


def factor(n):
    answer = {}
    q = 2
    while q*q <= n:
        while n % q == 0:
            answer[q] = answer.get(q, 0)+1
            n //= q
        q = 3 if q == 2 else q+2
    if n > 1:
        answer[n] = answer.get(n, 0)+1
    return answer


def main():
    start = time.monotonic()
    results = []
    for row in csv.DictReader((here/'antiparallel_sectors.csv').open()):
        n = int(row['n'])
        exact = independent.sectors(n)
        for key in ('s2','s3','u2','u3','v2','v3'):
            assert exact[key] == int(row[key]), (n,key,exact,row)
        u2,u3,v2,v3 = (exact[k] for k in ('u2','u3','v2','v3'))
        assert u2*v3 == u3*v2
        assert u2*v2+u3*v3 < 0
        neighbors = {m: factor(m) for m in (n-1,n+1)}
        h1 = [dict(neighbor=m,prime=p)
              for m, fs in neighbors.items() if sum(fs.values()) > 1
              for p in fs if p*p >= n+1]
        exact.update(neighbor_factorizations=neighbors,
                     satisfies_H2=not h1,
                     large_prime_H1_witnesses=h1,
                     ratio_num=int(row['ratio_num']),ratio_den=int(row['ratio_den']))
        results.append(exact)
    payload = dict(
        method='Exact trial factorization plus independent memoized divisor recurrence; no sieve state',
        antiparallel_rows=len(results),
        h2_antiparallel_rows=sum(r['satisfies_H2'] for r in results),
        exact_verified_rows=results,
        seconds=time.monotonic()-start,
        limitation='Finite falsification check only; absence is not a proof of conditional separation.')
    (here/'h2_filter_and_verification.json').write_text(json.dumps(payload,indent=2)+'\n')
    print(json.dumps({k:v for k,v in payload.items() if k!='exact_verified_rows'},indent=2))
    for r in results:
        if r['satisfies_H2']:
            print('H2_ANTIPARALLEL',json.dumps(r))


if __name__ == '__main__':
    main()
