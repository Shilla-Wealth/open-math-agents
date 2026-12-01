"""Independent Python/SymPy verification of published terms and record witnesses."""
import json
import math
import random
import re
from pathlib import Path
from sympy import isprime

root=Path(__file__).resolve().parent
expected=[1,2,3,4,8,16,64,114,190,204,294,366,378,390,554,1470,1650]

def digit_sum(n,b):
    total=0
    while n:
        n,d=divmod(n,b)
        total+=d
    return total

def first_witness(n):
    for b in range(2,math.isqrt(n)+1):
        s=digit_sum(n,b)
        if isprime(s):return b,s
    return 0,0

observed=[n for n in range(1,1651) if first_witness(n)[0]==0]
assert observed==expected,(observed,expected)

records={}
for name in ['scan_1e8.log','structured.log']:
    for n,b,s in re.findall(r'^RECORD (\d+) base (\d+) sum (\d+)$',(root/name).read_text(),re.M):
        n,b,s=map(int,(n,b,s))
        assert first_witness(n)==(b,s),(n,b,s,first_witness(n))
        records[n]=(b,s)

values=[int(x) for x in (root/'structured_candidates.txt').read_text().splitlines()]
rng=random.Random(401001)
sample=rng.sample(values,10000)
for n in sample:
    assert first_witness(n)[0]>0,n

out={'published_terms_reproduced':observed,'record_first_witnesses_rechecked':len(records),
     'structured_sample_rechecked':len(sample),'sample_seed':401001,
     'independent_primality_checker':'sympy.isprime',
     'ordinary_scan_record':{'n':79734900,'first_base':272,'digit_sum':467},
     'structured_record':{'n':81472283982078990,'first_base':458,'digit_sum':1493},
     'warning':'The complete 1..100000000 scan was not independently rerun in Python or formalized in Lean.'}
(root/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
