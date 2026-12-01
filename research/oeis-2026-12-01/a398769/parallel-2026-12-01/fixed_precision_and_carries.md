# What fixed 3/7-adic tests and moment carries can establish

## Status

This file proves a limitation of fixed-precision modular filters and derives
an exact carry recurrence. Neither is a proof or disproof of A398769.
The accompanying Python script uses arbitrary-precision integer arithmetic;
its individual example certificates are independently reproducible.

## Arbitrarily high simultaneous fixed precision is attainable

**Proposition.** For every pair of integers `r>=2` and `s>=1`, there is an
primitive odd-length decimal word using only digits 3 and 7 such that its value `N`
is divisible by `3^r*7^s` and its digit sum is divisible by 9. The number
of occurrences of 3 is at least `r`, and the number of occurrences of 7
is at least `s`.

This shows that no single fixed modulus `3^r*7^s`, combined only with the
established alphabet, parity, five-count, sum-9, and primitivity restrictions, can exclude
every candidate. It does not address tests whose required precision grows
with the actual digit counts, as the original problem requires.

### Construction and proof

Set

    M = 3^r * 7^s,
    h = phi(M) = 12 * 3^(r-1) * 7^(s-1),
    L = h*(2M-1) + 1,
    R_L = (10^L-1)/9.

Euler's theorem applies since `gcd(10,M)=1`, giving `10^h=1 (mod M)`.
The integer `h` is even, so `L` is odd. Since 4 is invertible modulo M,
there is a unique `m0` with `0<=m0<M` satisfying

    4*m0 = -3*R_L (mod M).

Put `m=m0+M`, so `M<=m<=2M-1`. Begin with an all-3 word of length L
and replace its digits at positions

    0, h, 2h, ..., (m-1)h

by 7, counting the units position as zero. These are valid distinct
positions below L. The resulting number is

    N = 3*R_L + 4*sum(10^(h*i), i=0,...,m-1).

Modulo M the sum is m, so `N=3*R_L+4m=0 (mod M)`. There are exactly m
sevens and L-m threes. Both counts exceed the claimed fixed exponents:
`m>=M>=s`, while
`L-m >= (h-1)*(2M-1)+1 >= r`. Finally `9|M|N`, and the ordinary
decimal congruence `N=S (mod 9)` gives `9|S`, where `S=3L+4m`.

To check primitivity, list the cyclic gaps between successive sevens.
There are `m-1` gaps equal to h, and one remaining gap equal to
`L-(m-1)h = h*(2M-m)+1 > h`. A rotation preserving the word must
preserve this unique longer gap and hence its starting position. The
rotation is therefore the identity. This proves primitivity.

This is an explicit construction for all r and s, not a conclusion
extrapolated from sample computations.

### Every constructed word fails the full condition

This fact also has a uniform proof. The elementary lifting identity gives
`v_3(10^h-1)=r+2`. Euler's theorem gives `7^s | 10^h-1`.
Consequently `9M | 10^h-1`, so `M | R_h` and `R_L=1 (mod M)`.
The choice of m can thus be written explicitly as

    4m = aM-3,
    a=5 if M=3 (mod 4), and a=7 if M=1 (mod 4).

Write `T=sum(10^(h*i), i=0,...,m-1)`. Since `10^h-1` divides `T-m`,
we have `9M | T-m`. The exact identity is

    N = aM + 3(R_L-1) + 4(T-m).

As `M | R_L-1`, this gives `N=aM (mod 3M)`. Neither possible value
of a is divisible by 3, so `v_3(N)=r`. Similarly

    S = aM + 3h(2M-1)

has valuation r, since `v_3(h)=r`. There is at least one digit 3,
so the product times sum requires strictly more than r powers of 3.
Thus no member of the family is a counterexample to A398769.

### Exact example checks

`fixed_precision.py` evaluates the two geometric sums by binary
concatenation modulo the required modulus. It never divides by a
noninvertible residue. For its smallest example it also assembles the
entire integer independently, digit by digit, and checks the result.
The committed JSON records four examples, including `r=s=10` with a
compactly specified word of `317963919367935095653379773` digits.

All four examples are explicitly verified **not** to be counterexamples:
their actual valuations are far below those of their full digit
product times sum. The large word is represented by the proved formula;
no claim is made that its decimal expansion was materialized or searched.

## Exact 3-adic moment carries

For digits `d_i` indexed from the units position, define

    T_j = sum_{i=j}^{L-1} binom(i,j)*d_i.

The binomial theorem gives the exact identity

    N = sum_{j=0}^{L-1} 9^j*T_j,

because `10^i=(1+9)^i`. In particular `T_0=S`.

Starting with `C_0=0`, divisibility by `9^m` is equivalent to the first
m carry conditions

    T_j+C_j = 0 (mod 9),
    C_(j+1) = (T_j+C_j)/9,        0<=j<m.

If j exceeds the degree, take `T_j=0`. This equivalence follows by
successive division of the displayed expansion by 9. An extra factor 3
can be tested modulo 3 at the next stage when the required exponent is odd.

The recurrence is a reliable exact test, but the moments and the incoming
carries are not uniformly bounded as L grows. Treating a few observed
carry states as a complete finite-state proof would therefore be invalid.

The known near miss `357937935933375` passes six base-9 carry conditions.
At index 6, `T_6=29711` and `C_6=2910`, giving residue 5 modulo 9.
Consequently `v_3(N)=12`, while its product times sum requires exponent 16.
This explains its failure exactly, without extending a digit-length bound.

## Single-prime exclusions fail

Two small exact witnesses refute attempts to settle the problem using
only one of its prime requirements:

- `33777` has `P=3^2*7^3` and `S=27`, with `v_3(N)=5`.
  It meets the entire required 3-adic valuation, including the digit sum,
  while failing the 7-adic requirement.
- `97335` has `P=3^4*5*7` and `S=27`, with
  `N/(5*7*27)=103`. Its 5- and 7-adic requirements hold, and it is even
  divisible by its digit sum, while its required 3-adic exponent fails.

Both are checked by the exact script and neither satisfies the original
product-times-sum divisibility condition.
