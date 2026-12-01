# Testing a possible extension of the prime-support argument

The successful Lean proof works below a prime-square threshold. A possible
way to extend it would be to select the largest prime appearing anywhere in
the denominator's full dependency graph, including sources that later
cancel, and show that the input is bounded by a small multiple of its square.

`closure_bound_probe.cpp` computes that largest source prime P exactly. It
propagates maxima instead of rational valuations:

    M_c(n) = max(greatest_prime_factor(n), M_D(n-1), M_D(n+1)),
    M_D(m) = max of M_c(d) over proper divisors 1<d<m.

The source bound deliberately includes canceled terms. It therefore does
not imply that P has nonzero valuation in the final rational number.

Through n=10,000,000 the successive large records include:

| n | Largest source prime P | n/P^2 |
| --- | --- | --- |
| 4,902 | 47 | 2.2191 |
| 50,652 | 137 | 2.6987 |
| 580,860 | 379 | 4.0438 |
| 1,008,432 | 433 | 5.3786 |

At the final record, n-1=53^2*359 and n+1=1,008,433 is prime. At n=50,652,
n+1=37^3 and n-1=50,651 is prime. Thus this obstruction already occurs in
the simpler-looking case with only one composite neighbor.

There are 129 non-twin inputs in this range with n>P^2, and six with
n>2P^2. In particular, a proposed universal bound n<=2P^2 is false. No
claim is made that a different constant works, or that n/P^2 is unbounded.

The record through 50,000 agrees with the independent full dependency
calculation from the other research track. All cross-products used to
compare record ratios use 128-bit integer arithmetic. The printed decimal
ratios are for presentation only.

Reproduce from this directory:

    g++ -O3 -std=c++17 closure_bound_probe.cpp -o closure_bound_probe
    ./closure_bound_probe 10000000 > closure_bound_10000000.txt

This is a failed-route analysis, not a proof or disproof of A277439.
