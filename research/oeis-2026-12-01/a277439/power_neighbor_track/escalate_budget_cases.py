"""Inspect largest non-own coordinates for the budget-limited power cases."""
from pathlib import Path
import json,time
from power_neighbor_probe import timeout,BudgetExceeded,candidate_primes,evaluate_terms
BASE=Path(__file__).parent
source=[json.loads(line) for line in(BASE/'power_neighbor_results.jsonl').read_text().splitlines()]
rows=[];start=time.monotonic()
with (BASE/'budget_case_escalation.jsonl').open('w') as f:
    for src in source:
        if src['status']!='budget_limited':continue
        if time.monotonic()-start>30:break
        row={'m':src['m'],'base_prime':src['base_prime'],'power':src['power'],'target_n':src['target_n'],'trials':[],'status':'pending'}
        try:
            with timeout(.5):ps=candidate_primes(src['indices'])
            row['candidate_primes']=ps
            for q in ps[:12]:
                if q==src['base_prime']:continue
                try:
                    with timeout(.5):r=evaluate_terms(src['indices'],q,15000)
                    row['trials'].append({'p':q,**r})
                    if r['value']:
                        row['status']='excluded_by_non_own_prime';break
                except BudgetExceeded as ex:row['trials'].append({'p':q,'budget':str(ex)})
            else:row['status']='no_witness_within_budget'
        except BudgetExceeded as ex:row['status']='candidate_factorization_budget';row['budget']=str(ex)
        rows.append(row);f.write(json.dumps(row)+'\n');f.flush()
summary={'processed':len(rows),'seconds':time.monotonic()-start,'status_counts':{s:sum(r['status']==s for r in rows) for s in sorted({r['status'] for r in rows})},'leading_zero_runs':[{**{k:r[k] for k in('m','base_prime','power','status')},'zero_candidates':[t['p'] for t in r['trials'] if t.get('value')==0]} for r in rows if any(t.get('value')==0 for t in r['trials'])], 'limitation':'An unresolved or budget-limited input is not a counterexample.'}
(BASE/'budget_case_escalation.summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary))
