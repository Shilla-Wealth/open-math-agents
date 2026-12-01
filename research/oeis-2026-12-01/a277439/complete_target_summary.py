"""Combine the historical 94-input result with the three reviewed witnesses."""
from pathlib import Path
import json

root = Path(__file__).resolve().parent
old = json.loads((root/'independent-track/large_target_summary.json').read_text())
review = json.loads((root/'sparse_witness_review.json').read_text())
raw = [json.loads(line) for line in (root/'sparse_pell_witnesses.jsonl').read_text().splitlines()]
unresolved = {r['n'] for r in old['unresolved']}
assert {r['n'] for r in review['results']} == unresolved == {r['n'] for r in raw}
raw_by_n = {r['n']:r for r in raw}
for r in review['results']:
    w = raw_by_n[r['n']]
    assert r['primality']['is_prime'] and r['matches_original_row']
    assert r['range']['abs_b_lt_a'] and r['range']['a_plus_abs_b_lt_p']
    assert r['n'] == r['a']*r['p']+r['b'] and r['n'] % r['p'] != 0
    assert r['e_p_c_n'] == w['e'] != 0
    assert r['v_p_n_over_c_n'] == w['denominator_valuation'] != 0
assert old['excluded_count']+len(unresolved) == old['target_count'] == 97
out = dict(
    status='97 selected large inputs excluded; unrestricted conjecture unsolved',
    scope='This is a selected finite target set, not an interval verification.',
    target_count=97, excluded_count=97, unresolved=[],
    maximum_target=max(r['n'] for r in raw),
    fixed_alphabet=old['fixed_alphabet'],
    historical_low_prime_exclusions=old['excluded_count'],
    independently_reviewed_large_prime_exclusions=[
        {k:r[k] for k in ('n','p','a','b','e_p_c_n','v_p_n_over_c_n')}
        for r in review['results']],
    lean_status='H1 and support lemmas are checked; these finite computations are not Lean certificates')
(root/'completed_large_target_summary.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
