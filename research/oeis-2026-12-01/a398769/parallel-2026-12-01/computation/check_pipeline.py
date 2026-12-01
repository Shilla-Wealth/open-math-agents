"""Small independent audit of both exact search implementations.

Usage: python check_pipeline.py /absolute/path/to/smooth_attack
"""
from pathlib import Path
from math import prod
import json
import subprocess
import sys

b=json.loads(Path('brute-through-11.json').read_text())['results']
m=json.loads(Path('mitm-through-11.json').read_text())
for x,y in zip(b,m):
    assert x['length']==y['length']
    assert sorted(x['product_candidates'],key=lambda z:int(z['n']))==sorted(y['product_candidates'],key=lambda z:int(z['n']))
assert len(b)==len(m)==11

# Build primes independently by trial division over all smaller integers.
hs=[1]+[h for h in range(11,48) if all(h%d for d in range(2,h))]
observed=subprocess.run([sys.argv[1],'40','40','47'],check=True,text=True,capture_output=True)
rows={tuple(map(int,line.split())) for line in observed.stdout.splitlines()}
expected=set();full_alphabet=[];product_hits=[]
for h in hs:
    for a in range(41):
        for b5 in range(9):
            for c in range(41):
                n=h*3**a*5**b5*7**c
                if a+c<26 or set(str(n)[-12:])<=set('3579'):
                    expected.add((h,a,b5,c,n%10**12))
                if set(str(n))<=set('3579'):
                    full_alphabet.append(n)
                    assert (h,a,b5,c,n%10**12) in rows
                    if n%prod(map(int,str(n)))==0:product_hits.append(n)
assert rows==expected
assert len(rows)==len(observed.stdout.splitlines())
report=dict(brute_mitm_agree_through_length=11,brute_words=sum(x['words'] for x in b),suffix_sieve_matches_independent_bigint_filter=True,suffix_sieve_audit_exponent_max=40,suffix_sieve_audit_h_max=47,suffix_sieve_audit_integers=len(hs)*41**2*9,suffix_sieve_audit_rows=len(rows),suffix_sieve_audit_full_alphabet_hits=len(full_alphabet),suffix_sieve_audit_product_hits=sorted(product_hits))
Path('pipeline-crosscheck.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
