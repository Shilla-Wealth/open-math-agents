# The proposed H2 negative-quadrant obstruction is false

Date: 2026-12-01. **A277439 remains unsolved.** This pass refutes a
specific stronger obstruction by exact arithmetic, including an independently
recomputed literal rational recurrence. The witness is not a counterexample
to the original conjecture or to binary odd nonintegrality.

## 1. Why this candidate was tested

The sufficient binary-odd route asks whether every nonempty product of
distinct odd-index c-values is nonintegral. Arbitrary binary odd products
cannot be excluded by their 2- and 3-valuations alone: the already saved
companion block c(83)c(165) has those coordinates (1,12), with negative
coordinates at 13 and 41. The actual denominator of an even original
index has the additional structure of two coprime principal divisor sets.

A plausible structure-specific candidate was therefore:

> For every even non-twin H2 index n, with S(n)=D(n-1)D(n+1), one has
> min(v_2(S(n)),v_3(S(n)))<0.

Here H2 means that every prime factor ell of each **composite** neighbor
satisfies ell^2<n+1; a prime neighbor is exempt. This candidate would give
a two-coordinate obstruction to S(n)=1 and is not the fixed determinant
sign already refuted at 59562. The candidate itself is false.

## 2. A genuine H2 counterexample to the candidate

Take

    n = 18230,
    n-1 = 18229 (prime),
    n+1 = 18231 = 3 * 59 * 103.

All prime factors of the composite neighbor satisfy the H2 inequality,
since 103^2=10609<18231. Its six proper divisors greater than one are

    3, 59, 103, 177, 309, 6077.

Their exact coordinates are:

| d | v_2(c(d)) | v_3(c(d)) |
| ---: | ---: | ---: |
| 3 | -1 | 1 |
| 59 | -9 | -3 |
| 103 | -24 | -6 |
| 177 | -14 | 13 |
| 309 | -32 | 39 |
| 6077 | 132 | 8 |
| **Sum for D(18231)** | **52** | **52** |

Because D(18229)=1, these sums are exactly the original S-coordinates:

    (v_2(S(18230)), v_3(S(18230))) = (52,52).

Thus **both coordinates are strictly positive in a genuine H2 instance**.
No fixed assertion that one of these two coordinates is negative can be
used to finish the remaining class.

The full exact rational denominator product is

    D(18231) =
      2^52 * 3^52 * 5^4 * 17^10 * 19^12 * 43 * 59^4 * 73 * 79
      * 103^3 * 109 * 127
      /
      (11^10 * 13^9 * 23^4 * 29^6 * 31^5 * 37^2 * 47 * 53
       * 61 * 89 * 101 * 337 * 1013^2).

The numerator and denominator have 311 and 210 bits, respectively. Their
prime supports are disjoint. In particular this is **not an integer**:
its 11-valuation is -10, for example. It therefore supplies no
counterexample to binary odd nonintegrality.

Nor does it contradict A277439. Since v_2(n)=1 and v_3(n)=0,

    v_2(c(18230)) = -51,
    v_3(c(18230)) = -52.

Either coordinate already proves c(18230) differs from n. The weaker
joint-nonvanishing conjecture for the two coordinates survives this
example, as does the previous H2 antiparallel-sector candidate.

## 3. Targeted construction leading to the example

A precursor tried the actual principal closure of the positive companion
block {83,165}. Its least common multiple is

    13695 = 3 * 5 * 11 * 83.

Both 13693 and 13697 are prime and 83^2<13695. Its complete proper-divisor
product has coordinates (-321,144); the extra cross divisors destroy the
positive 2-coordinate of the original block. Multiplying 13695 by each of
the 24 odd primes through 97 also gave a negative 2-coordinate. These
were bounded attempts to test closure, not a proof of a closure sign rule.

The more focused construction takes

    m=3pq,   3<p<q<3p,   p,q prime.

It has exactly six proper divisors:

    3,p,q,3p,3q,pq,

and q<3p is equivalent to q^2<m. Thus it builds the strict single-neighbor
smooth condition into the parameters. The exact test used p,q<=2000,
ordered pairs by pq, with a 5000-case cap, and stopped at its first
nonnegative pair after **156 cases**:

    m=15369=3*47*109,
    (v_2(D(m)),v_3(D(m)))=(21,1).

The companion original indices 15368 and 15370 are both in H1, because
15367=11^2*127 and 15371=19*809. This first witness therefore refuted only
the single-ideal version of the candidate. A separate exact rational
calculation checks it in `quadrant_falsification.py`.

The subsequent test addressed the **actual two-neighbor H2 statement**
with one declared ceiling of 1,000,000, inside the already verified
100-million original-conjecture prefix. It stopped immediately at
**18230**, after 1252 even non-twin H2 candidates. No assertion is made
about an unvisited suffix, and no new original-conjecture interval has
been established.

## 4. Independent arithmetic and reproducibility

`h2_quadrant_falsification.cpp` implements the canonical scalar recurrence
by propagating completed c-valuations to all proper multiples. Each
addition and subtraction uses a signed 128-bit intermediate and checks
before conversion to signed 64-bit storage. A separate largest-prime-factor
sieve tests primality and the exact H2 threshold. The largest absolute
c-coordinate encountered before stopping was 1111; no overflow check
failed.

`verify_h2_quadrant.py` reads no sieve state and imports no search script.
It uses exhaustive trial-divisor lists and Python `Fraction` to compute
the complete rational recurrence. It checks all six child values,
primality of 18229, factorization of 18231, both low-prime coordinates,
and the complete reduced rational values. The dependency closure has
141 indices. The exact c(18230) numerator and denominator have 220 and
308 bits.

The coordinating agent independently recomputed the same rational product
using a separate ascending trial-divisor implementation, and confirmed
both coordinates and every prime exponent in the displayed full
factorization. This is an independent computational audit, not a Lean
certificate or external peer review.

From the repository root:

```sh
python research/oeis-2026-12-01/a277439/binary_carry_track/quadrant_falsification.py

g++ -std=c++17 -O3 -Wall -Wextra -Werror \
  research/oeis-2026-12-01/a277439/binary_carry_track/h2_quadrant_falsification.cpp \
  -o /tmp/a277439_h2_quadrant
/tmp/a277439_h2_quadrant \
  > research/oeis-2026-12-01/a277439/binary_carry_track/h2_quadrant_falsification_results.json
python research/oeis-2026-12-01/a277439/binary_carry_track/verify_h2_quadrant.py
```

The exact source values and scoped output are preserved in
`quadrant_falsification_results.json`,
`h2_quadrant_falsification_results.json`, and
`h2_quadrant_verification.json`.

## 5. What remains

Principal divisor closure and strict smoothness do not force a negative
2- or 3-coordinate, separately or at an original H2 root. The full vector
at 18230 has positive and negative entries, so a valid integrality proof
must permit witnesses beyond these two primes, or use a different
criterion for the original equality. The established target needs only
one nonzero coordinate, of either sign. No descent preserving the two
neighboring divisor sets or unrestricted noncancellation proof was found
in this pass.

## 6. Subsequent targeted exceptional-square check

The separate [exceptional-square note](EXCEPTIONAL_SQUARE_FAMILY.md)
examines the remaining own-prime cancellations at n=p^2+1,
p=3*2^r-1 prime and r odd. It shows that H1 does not automatically handle
all such primes beyond 5: r=43 gives the genuine H2 index
696341272097973628072624130. At that same index, an independently
certified introduced prime ell=17197934878705583 has
v_ell(c(n))=8 while v_ell(n)=0, excluding the input exactly. That is one
individual valuation certificate, not a proof of the exceptional family.
