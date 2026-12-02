"""Discovery only: complete Lucas certificates, independently verified elsewhere."""
from math import gcd,prod
from pathlib import Path
import json,sympy as s
roots=[89,103651,60356909,446860998197,648446250537745111]
cert={}
def build(n):
    if n in cert:return
    if n==2:
        cert[n]={'prime':2};return
    fs=sorted((int(q),int(e)) for q,e in s.factorint(n-1).items())
    assert prod(q**e for q,e in fs)==n-1
    for q,e in fs:build(q)
    a=2
    while not (pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//q,n)-1,n)==1 for q,e in fs)):a+=1
    cert[n]={'prime':n,'factors_n_minus_one':fs,'base':a}
for n in roots:build(n)
obj={'roots':roots,'method':'Complete Lucas primality criterion with recursive certification of every factor of n-1','certificates':[cert[n] for n in sorted(cert)]}
Path(__file__).with_name('prime_certificate.json').write_text(json.dumps(obj,indent=2)+'\n')
print('certified roots',roots,'nodes',len(cert))
