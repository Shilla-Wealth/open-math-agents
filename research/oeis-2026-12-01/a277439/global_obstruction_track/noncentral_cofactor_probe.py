"""A fixed kernel-pool attempt to falsify prime-opposite own-prime coupling.

Only a<=128 and q<=10000 are used; both bounds lie within the existing
coefficient and cofactor parameter ranges. One is testing a structural
lemma, not expanding an A277439 interval. Stop at the first exact failure.
"""

from math import gcd
from pathlib import Path
import json

from coupling_prime_opposite_probe import kernel, prime, smallest_factor, valuation


def main():
    patterns = []
    for a in range(2, 129, 2):
        square_units = {j*j % (2*a) for j in range(1, 2*a, 2) if gcd(j, a) == 1}
        for b in range(-a+1, a, 2):
            if abs(b) == 1:
                continue
            if kernel(a, b) == -2 and (a+b) % (2*a) in square_units:
                patterns.append((a, b))
    rows, zeros, found = [], [], None
    last_q = 1
    for q in range(3, 10001, 2):
        last_q = q
        if not prime(q):
            continue
        for a, b in patterns:
            if (q*q-b) % a:
                continue
            p = (q*q-b) // a
            if p <= max(q, a + abs(b)) or not prime(p):
                continue
            indices = [q, p, q*q, p*q]
            p_terms = [valuation(d, p) for d in indices]
            assert [t['value'] for t in p_terms] == [0, 1, -2, 1]
            q_terms = [valuation(d, q) for d in indices]
            own_q = sum(t['value'] for t in q_terms)
            m = p*q*q
            row = dict(a=a, b=b, p=p, q=q, m=m, own_q=own_q,
                       p_terms=p_terms, q_terms=q_terms)
            rows.append(row)
            if own_q == 0:
                row['opposite_neighbors'] = [dict(m=m+s, smallest_factor=smallest_factor(m+s))
                                             for s in (-2, 2)]
                zeros.append(row)
                if any(t['m'] == t['smallest_factor'] for t in row['opposite_neighbors']):
                    found = row
                    break
        if found:
            break
        kernel.cache_clear()
    result = dict(
        purpose='Falsification of an own-prime coupling lemma at a prime opposite neighbor.',
        original_conjecture_status='Unresolved; zero own coordinates do not establish unity.',
        declared_a_cap=128, declared_q_cap=10000, stopped_q=last_q,
        kernel_patterns=patterns, eligible_cases_processed=len(rows),
        first_counterexample=found, simultaneous_own_zeros=zeros, processed_cases=rows,
        primality_method='Exhaustive odd trial division to the exact square root.',
    )
    Path(__file__).with_name('noncentral_cofactor_probe.json').write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('simultaneous_own_zeros','processed_cases')}, indent=2))


if __name__ == '__main__':
    main()
