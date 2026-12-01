# A rigorous unrestricted lemma: a candidate word is primitive

## Status

This is a human mathematical proof of one necessary condition for a
counterexample to OEIS A398769. It is not a proof of the conjecture.
The proof does not assume any unproved part of the conjecture and does not
use a search bound. The corresponding product-divisibility theorem is kernel-checked as
`A398769.Independent.no_proper_odd_repetition` in
[`Repetition.lean`](../verification/Repetition.lean), with only standard Lean
axioms. No novelty claim is made.

## Proposition

Let `w` be a nonempty decimal word of odd length, all of whose digits lie
in `{3,5,7,9}`. Let `N(w)` be its value and `P(w)` the product of its digits.
If `P(w)` divides `N(w)`, then `w` is primitive: there is no nonempty word
`u` and integer `r >= 2` such that `w` is the concatenation of `r` copies
of `u`.

Consequently every counterexample to the original conjecture must be a
primitive decimal word. This conclusion uses only digit-product divisibility,
so it is stronger than the corresponding assertion for product-times-sum.

## Proof

Assume `w = u^r` with `r >= 2`. Write `m = length(u)`, `A = N(u)`, and
`D = P(u)`. Since `m*r` is odd, both `m` and `r` are odd; in particular
`m >= 1` and `r >= 3`. Set

    q = 10^m,
    C = 1 + q + ... + q^(r-1).

Then

    N(w) = A*C,        P(w) = D^r.

Every prime factor of `D` is one of `3,5,7`. We first determine exactly what
factors from this set can be supplied by `C`.

### 1. The geometric factor supplies no factor 5 or 7

Modulo 5, `q = 0`, so `C = 1 (mod 5)`.

Modulo 7, the multiplicative order of 10 is 6:

    10^1,...,10^6 = 3,2,6,4,5,1 (mod 7).

An odd exponent therefore never gives residue 1. Both `m` and `mr` are odd,
so neither `q-1` nor `q^r-1` is divisible by 7. The identity

    (q-1)*C = q^r-1

then implies that `7` does not divide `C`.

### 2. The geometric factor supplies exactly the 3-part of r

Since `q = 1 (mod 9)`, the standard lifting-the-exponent identity gives

    v_3(C) = v_3(q^r-1) - v_3(q-1) = v_3(r).

This instance also has a short elementary proof. Define
`C_t = 1 + q + ... + q^(t-1)`. If `3` does not divide `t`, then
`C_t = t (mod 3)`, so `v_3(C_t)=0`. For every positive `t`,

    C_(3t) = C_t * (1 + q^t + q^(2t)).

The second factor is `3 (mod 9)`, and therefore contributes exactly one
factor 3. Repeatedly remove the powers of 3 from `r` to obtain
`v_3(C)=v_3(r)`.

### 3. Product divisibility forces an impossible size inequality

Suppose `D^r` divides `A*C`. For primes 5 and 7, all the required factors
must come from `A`. For the prime 3, the factor `C` supplies exactly as many
powers of 3 as `r` does. Since `D` has no other prime factors, this proves

    D^r divides A*r,

and, since these are positive integers,

    D^r <= A*r.                                      (1)

On the other hand, every digit of `u` is at least 3, so `D >= 3^m`, while
`A < 10^m`.

For `m >= 2` and `r >= 3`,

    3^(mr) > r*10^m.                                 (2)

Here is an explicit proof of (2). At `r=3,m=2` the inequality is
`729 > 300`. Increasing `m` multiplies the left side by 27 and the right
side by 10, so it holds at `r=3` for all `m>=2`. For fixed `m>=2`, increasing
`r` to `r+1` multiplies the left side by `3^m >= 9`, whereas the right side
is multiplied by `(r+1)/r < 2`; induction proves (2).

Thus for `m>=2`,

    D^r >= 3^(mr) > r*10^m > r*A,

contradicting (1).

For `m=1`, the block is a single digit `d>=3`, so `D=A=d`. Equation (1)
would imply `d^(r-1) <= r`. But `d^(r-1) >= 3^(r-1) > r` for every `r>=3`
(the base case is `9>3`, and each increment multiplies the left side by 3).
This is the final contradiction. Therefore `w` is primitive. QED.

## What this does and does not remove

This excludes every attempt to create a counterexample by repeating any
fixed allowed block an odd number of times. It excludes repetitions of
the known 15-digit product-divisible near-miss, and all repdigits of odd length at least three over the
allowed alphabet. The single-digit cases of the original conjecture fail
directly because `d*d` does not divide `d` for `d>=3`.
It says nothing about arbitrary primitive words, which remain the central
unresolved case.
