#!/usr/bin/env python3
"""Fixed exact checks for the general boundary transfer and its application."""
from math import gcd, isqrt
from functools import lru_cache
import json

from finite_state_audit import kernel, divisors, state_value
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path

_spec = spec_from_file_location("dyadic_transfer_audit",
    Path(__file__).resolve().parents[1] / "dyadic_multiplier_continuation" / "audit.py")
_module = module_from_spec(_spec)
_spec.loader.exec_module(_module)
vp_c, literal_c, integer_vp = _module.vp_c, _module.literal_c, _module.integer_vp


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def next_prime(n):
    while not prime(n):
        n += 1
    return n


def factors(n):
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


@lru_cache(None)
def h(a, b, d):
    return sum(kernel(a*e, b*e) for e in divisors(d))


def outside_prediction(a, b, small):
    result, j, remaining = 0, 0, small
    while True:
        result += (-1)**j * h(a, b, remaining)
        if remaining % 2:
            return result
        remaining //= 2
        j += 1


def main():
    identity_checks = 0
    for a in (2, 3, 4, 5, 6, 8):
        for b in range(1, a):
            if gcd(a, b) != 1:
                continue
            for epsilon in (-1, 1):
                for d in range(1, 242):
                    left = kernel(a*d, b*d+epsilon)
                    if d % 2 == 0:
                        left += kernel(a*(d//2), b*(d//2)+epsilon)
                    right = int(d == 1 and b == 1 and epsilon == -1)
                    right -= h(a,b,d)-kernel(a*d,b*d)
                    right -= sum(state_value(a,b,(v,-2*epsilon),d)
                                 for v in divisors(a) if v >= 3 and v % 2)
                    if d % 2 == 0:
                        right -= sum(state_value(a,b,(v,-epsilon),d//2)
                                     for v in divisors(a) if v >= 2)
                    assert left == right, (a,b,epsilon,d,left,right)
                    identity_checks += 1

    outside_checks = 0
    for a in (3, 4, 5, 6):
        q = next_prime(2*a)
        r = next_prime(q+1)
        for b in range(1,a):
            if gcd(a,b) != 1:
                continue
            for small in (1,2,3,4,6,9,10,12,15):
                if any(p >= 2*a for p in factors(small)):
                    continue
                predicted = outside_prediction(a,b,small)
                for large in (q, q*q, q*r, r**3):
                    d = small*large
                    for epsilon in (-1,1):
                        assert -kernel(a*d,b*d+epsilon) == predicted, (
                            a,b,small,large,epsilon,predicted)
                        outside_checks += 1

    # Fixed parameters declared in advance; includes t=2, where this one
    # coordinate is zero and no original non-equality is inferred from it.
    cases = ((0,0,7,43), (1,0,7,89), (2,0,7,173), (3,0,7,337),
             (0,1,7,127), (1,2,7,757), (0,0,77,463), (0,0,49,307))
    canonical_checks, literal_checks, samples = 0, 0, []
    for case_index, (t,alpha,w,p) in enumerate(cases):
        assert w > 1 and all(q >= 7 for q in factors(w))
        d = 2**t * 3**alpha * w
        assert prime(p) and p > 6*d
        expected = (-1,1,0)[t % 3]
        for sigma in (-1,1):
            for epsilon in (-1,1):
                n = d*(3*p+sigma)+epsilon
                assert n % p != 0
                observed = -vp_c(n,p)
                assert observed == expected, (n,p,expected,observed)
                assert -kernel(3*d,sigma*d+epsilon) == expected
                canonical_checks += 1
                if case_index < 2:
                    rat = literal_c(n)
                    observed_literal = -(integer_vp(rat.numerator,p)
                                         - integer_vp(rat.denominator,p))
                    assert observed_literal == expected and rat != n
                    literal_checks += 1
                samples.append(dict(t=t,alpha=alpha,w=w,d=d,p=p,
                                    sigma=sigma,epsilon=epsilon,n=n,
                                    denominator_vp=observed))
    print(json.dumps(dict(boundary_coefficient_identity_checks=identity_checks,
                          outside_prime_checks=outside_checks,
                          canonical_family_checks=canonical_checks,
                          literal_fraction_checks=literal_checks,
                          family_examples=samples,
                          scope='Exact fixed diagnostics; no enlarged original interval or full conjecture proof'),
                     indent=2))


if __name__ == '__main__':
    main()
