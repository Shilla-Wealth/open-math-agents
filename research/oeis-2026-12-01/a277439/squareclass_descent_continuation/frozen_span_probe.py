#!/usr/bin/env python3
"""Test a named span candidate only on a pre-existing frozen S2-zero table.

No consecutive interval is generated or enlarged. Factorizations are
elementary and exact. The complete squareclass is retained.
"""
from functools import cache
from math import isqrt, prod
from pathlib import Path
import csv
import hashlib
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'v2_zero_non_twins.csv'
INPUT_BYTES = SOURCE.read_bytes()
INPUT_ROWS = list(csv.DictReader(INPUT_BYTES.decode().splitlines()))
LIMIT = max(int(r['n'])+1 for r in INPUT_ROWS)
BOUND = isqrt(LIMIT)
flags = bytearray(b'\x01')*(BOUND+1)
flags[:2] = b'\x00\x00'
for p in range(2,isqrt(BOUND)+1):
    if flags[p]:
        flags[p*p:BOUND+1:p] = b'\x00'*((BOUND-p*p)//p+1)
PRIMES = tuple(p for p in range(2,BOUND+1) if flags[p])
LABELS = {}


@cache
def factor(n):
    assert 1 <= n <= LIMIT
    original=n; fs=[]
    for p in PRIMES:
        if p*p > n:
            break
        if n%p==0:
            e=0
            while n%p==0:
                n//=p;e+=1
            fs.append((p,e))
    if n>1:
        fs.append((n,1))
    assert prod(p**e for p,e in fs)==original
    return tuple(fs)


def prime(n):
    return n>=2 and factor(n)==((n,1),)


@cache
def proper(m):
    ds=[1]
    for p,e in factor(m):
        ds=[d*p**j for d in ds for j in range(e+1)]
    return tuple(sorted(d for d in ds if 1<d<m))


@cache
def source(n):
    out=0
    for p,e in factor(n):
        if e%2:
            if p not in LABELS:
                LABELS[p]=len(LABELS)
            out^=1<<LABELS[p]
    return out


@cache
def canonical(n):
    if n<=1:
        return 0
    out=source(n)
    for d in proper(n-1)+proper(n+1):
        assert d<n
        out^=canonical(d)
    return out


def decode(bits):
    return sorted(p for p,i in LABELS.items() if bits>>i&1)


def h2(n):
    return all(p*p<n+1 for m in (n-1,n+1) if not prime(m)
               for p,_ in factor(m))


def main():
    records=[];failures=[]
    for row in INPUT_ROWS:
        n=int(row['n'])
        assert int(row['s2'])==0
        if not h2(n):
            continue
        value=0
        for d in proper(n-1)+proper(n+1):
            value^=canonical(d)
        sources=[source(m) for m in (n-1,n,n+1)]
        masks=[]
        for mask in range(8):
            total=0
            for i,x in enumerate(sources):
                if mask>>i&1:
                    total^=x
            if total==value:
                masks.append(mask)
        assert not(value>>(LABELS[2])&1)
        if 3 not in LABELS:
            source(3)
        assert (value>>LABELS[3]&1)==int(row['s3'])%2
        record={'n':n,'H2':True,'neighbor_factors':[factor(n-1),factor(n+1)],
                'S_squareclass':decode(value),'three_source_classes':[decode(x) for x in sources],
                'span_masks':masks,'saved_s3':int(row['s3'])}
        records.append(record)
        if masks:
            failures.append(record)
            print('SPAN FAILURE',json.dumps(record),flush=True)
    data={'source_file':str(SOURCE.relative_to(HERE.parent)),
          'source_sha256':hashlib.sha256(INPUT_BYTES).hexdigest(),
          'source_row_count':len(INPUT_ROWS),'source_maximum_root':LIMIT-1,
          'H2_test_count':len(records),'span_failure_count':len(failures),
          'original_square_count':sum(not r['S_squareclass'] for r in records),
          'scope':'Exactly the H2 rows in the pre-existing frozen S2-zero table; no generated interval or enlarged range.',
          'records':records,'factor_states':factor.cache_info().currsize,
          'canonical_states':canonical.cache_info().currsize,
          'original_conjecture':'Unproved; this checks a stronger auxiliary candidate.'}
    (HERE/'frozen_span_results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:v for k,v in data.items() if k!='records'},indent=2))


if __name__=='__main__':
    main()
