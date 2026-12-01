from pathlib import Path
from math import prod
import csv,hashlib,json,mmap,struct
from sympy import isprime

B=Path(__file__).resolve().parent
data=json.loads((B/'smooth_candidates_47.json').read_text())
assert data['squarefree_D_count']==32767
assert len(data['candidates'])==84
assert len({r['n']for r in data['candidates']})==84
for r in data['candidates']:
    n=r['n'];assert 10**8<n<=10**18 and n*n-r['D']*r['y']**2==1
    for value,key in ((n-1,'left_factors'),(n+1,'right_factors')):
        fs={int(p):e for p,e in r[key].items()}
        assert prod(p**e for p,e in fs.items())==value
        assert all(p<=47 and isprime(p)for p in fs)

run=json.loads((B/'large_target_results.json').read_text())
records={r['n']:dict(r)for r in run['records']}
witnesses=[];independently_matched=0
for file in ('large_independent_witnesses.jsonl','pell_extended_witnesses.jsonl','pell_1023286908188737.jsonl'):
    for line in (B/file).read_text().splitlines():
        r=json.loads(line);n=r['n']
        assert r['s2']==r['left'][0]+r['right'][0]
        assert r['s3']==r['left'][1]+r['right'][1]
        assert r['s2'] or r['s3']
        for value,key in ((n-1,'left_factors'),(n+1,'right_factors')):
            assert prod(p**e for p,e in r[key])==value
            assert all(isprime(p)for p,e in r[key])
        if records[n]['status']=='excluded':
            assert r['s2']==records[n]['s2'] and r['s3']==records[n]['s3']
            independently_matched+=1
        else:
            records[n].update(status='excluded',s2=r['s2'],s3=r['s3'],resolved_by=file)
        witnesses.append(r)

with (B/'valuation_base.bin').open('rb') as f:
    base_hash=hashlib.file_digest(f,'sha256').hexdigest()
with (B/'valuation_base.bin').open('rb') as f:
    mm=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
    checked=0
    for file in ('valuations_first_2000.csv','v2_zero_non_twins.csv','v3_zero_non_twins.csv'):
        for r in csv.DictReader((B.parent/file).open()):
            n=int(r['n']);assert struct.unpack_from('<ii',mm,8+8*n)==(int(r['v2_c']),int(r['v3_c']));checked+=1

summary=dict(target_count=len(records),excluded_count=sum(r['status']=='excluded'for r in records.values()),max_excluded=max(n for n,r in records.items()if r['status']=='excluded'),unresolved=[r for r in records.values()if r['status']!='excluded'],fixed_alphabet=dict(primes=data['primes'],minimum_exclusive=10**8,maximum=10**18,candidate_count=84,all_candidates_excluded=all(records[r['n']]['status']=='excluded'for r in data['candidates'])),independent_large_matches=independently_matched,base_reference_rows_checked=checked,base_sha256=base_hash,exact_witnesses=witnesses)
(B/'large_target_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items()if k not in('exact_witnesses','unresolved')},indent=2))
print('Unresolved:',[r['n']for r in summary['unresolved']])
