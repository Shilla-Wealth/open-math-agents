"""Compare the sparse evaluator with complete, unpruned prime vectors."""
from pathlib import Path
import json
from sparse_prime_witness import evaluate

LIMIT = 2000
spf = list(range(LIMIT + 2))
for p in range(2, LIMIT + 2):
    if spf[p] == p:
        for m in range(p*p, LIMIT + 2, p):
            if spf[m] == m:
                spf[m] = p

def factor_vector(n):
    out = {}
    while n > 1:
        p = spf[n]
        out[p] = out.get(p, 0) + 1
        n //= p
    return out

ds = [[] for _ in range(LIMIT + 2)]
for d in range(2, (LIMIT+1)//2 + 1):
    for m in range(2*d, LIMIT + 2, d):
        ds[m].append(d)
c = [{} for _ in range(LIMIT + 1)]
for n in range(2, LIMIT + 1):
    c[n] = factor_vector(n)
    for d in ds[n-1] + ds[n+1]:
        for p, e in c[d].items():
            c[n][p] = c[n].get(p, 0) - e
    c[n] = {p:e for p,e in c[n].items() if e}

primes = [p for p in range(2, 102) if spf[p] == p]
count = 0
for n in range(3, LIMIT+1):
    for p in primes:
        result = evaluate(n, p)
        assert result['e'] == c[n].get(p, 0), (n,p,result['e'],c[n].get(p,0))
        count += 1
summary = dict(limit=LIMIT, primes=primes, exact_comparisons=count,
               discrepancies=0, reference='complete unpruned prime-exponent vectors')
Path(__file__).with_name('sparse_witness_validation.json').write_text(
    json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary))
