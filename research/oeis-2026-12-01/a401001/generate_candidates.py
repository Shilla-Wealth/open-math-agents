"""Deterministic structured candidates for A401001; no primality assumptions.

Numbers with many small factors suppress prime digit sums in many bases,
because s_b(n) == n modulo b-1. None of these filters proves the conjecture.
"""
import json
import math
import random
from pathlib import Path

root = Path(__file__).resolve().parent
limit = 10**18
values = set()
sizes = {}

def multiples(label, cores, max_m):
    before = len(values)
    for p in set(cores):
        for m in range(1, min(max_m, limit // p) + 1):
            values.add(p * m)
    sizes[label] = len(values) - before

primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
primorials=[]
p=1
for q in primes:
    p*=q
    if p<=limit:primorials.append(p)
multiples('primorial_multiples',primorials,50000)

factorials=[]
p=1
for j in range(2,21):
    p*=j
    if p<=limit:factorials.append(p)
multiples('factorial_multiples',factorials,10000)

lcm=[]
p=1
for j in range(2,60):
    p=math.lcm(p,j)
    if p<=limit:lcm.append(p)
multiples('lcm_multiples',lcm,10000)

before=len(values)
def smooth(n,i):
    if i==4:
        values.add(n)
        return
    p=[2,3,5,7][i]
    while n<=limit:
        smooth(n,i+1)
        n*=p
smooth(1,0)
sizes['seven_smooth']=len(values)-before

before=len(values)
for p in primorials:
    for m in range(1,1001,2):
        n=p*m
        while n<=limit:
            values.add(n)
            n*=2
sizes['scaled_primorial_multiples']=len(values)-before

before=len(values)
rng=random.Random(401001)
for _ in range(100000):
    # Bias towards smooth numbers while retaining varied binary digit patterns.
    n=1
    for q in rng.sample(primes[:10],10):
        for _ in range(rng.randrange(5)):
            if n*q>limit:break
            n*=q
    values.add(n)
sizes['random_smooth_seed401001']=len(values)-before

values={n for n in values if n>1650}
path=root/'structured_candidates.txt'
path.write_text(''.join(f'{n}\n' for n in sorted(values)))
meta={'upper_limit':limit,'candidate_count':len(values),'stage_new_counts_before_small_filter':sizes,
      'minimum':min(values),'maximum':max(values),'seed':401001}
(root/'structured_candidates.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta))
