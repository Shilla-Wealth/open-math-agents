"""Independent finite check of the proposed large-prime valuation identity.

This verifies a derived formula against the defining valuation recurrence;
it is not a proof of the formula or of the original conjecture.
"""
import json
from pathlib import Path
from sympy import primerange, divisor_count

primes = list(primerange(2, 102))
N = max(primes)**2 - 1
proper_divisors = [[] for _ in range(N + 2)]
for d in range(1, (N + 1)//2 + 1):
    for m in range(2*d, N + 2, d):
        proper_divisors[m].append(d)

def vp(n, p):
    value = 0
    while n % p == 0:
        n //= p
        value += 1
    return value

checks = 0
boundary_checks = 0
exceptions_h1 = []
minimum_bracket = None
for p in primes:
    bound = p*p - 1
    e = [0] * (bound + 1)
    # c(1)=1. Adding the two sums separately retains repeated divisors.
    for n in range(2, bound + 1):
        e[n] = vp(n, p)
        e[n] -= sum(e[d] for d in proper_divisors[n-1])
        e[n] -= sum(e[d] for d in proper_divisors[n+1])
    for n in range(1, bound + 1):
        for eps in (-1, 1):
            if (n-eps) % p:
                continue
            h = (n-eps)//p
            if h <= 0:
                continue
            a, u = 0, h
            while u % 2 == 0:
                a += 1
                u //= 2
            bracket = (a//2 + 1)*int(divisor_count(u)) - int(a % 2 == 0)
            predicted = -bracket
            if h == 1:
                if e[n] != predicted:
                    exceptions_h1.append({'p': p, 'n': n, 'eps': eps,
                                          'actual': e[n], 'predicted': predicted})
                continue
            assert e[n] == predicted, (p,n,eps,h,e[n],predicted)
            assert bracket > 0, (p,n,eps,h,bracket)
            checks += 1
            boundary_checks += n+1 == p*p
            minimum_bracket = bracket if minimum_bracket is None else min(minimum_bracket, bracket)

out = {'prime_range': [2, 101], 'prime_count': len(primes),
       'maximum_n': N, 'scope': 'Every n <= p^2-1 for each tested prime p, both epsilon signs with h >= 2',
       'cases_checked': checks, 'square_boundary_cases': boundary_checks,
       'minimum_positive_bracket': minimum_bracket,
       'h_equals_1_mismatches': exceptions_h1,
       'status': 'All asserted h>=2 cases passed; computation alone is not a proof.'}
path = Path(__file__).resolve().parent / 'independent_formula_check.json'
path.write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
