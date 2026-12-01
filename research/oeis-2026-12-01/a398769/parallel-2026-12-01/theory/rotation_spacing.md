# Unrestricted spacing and counting of divisible cyclic rotations

## Status and scope

The argument below is a human mathematical proof. It establishes the
rotation-count and primitivity properties appearing in one upstream
reduction of OEIS A398769. It does **not** establish that no eligible
primitive word exists, and does not solve the original conjecture.
The complete auxiliary statement is kernel-checked as
`A398769.Independent.necklace_filter_bound` in
[`RotationBounds.lean`](../verification/RotationBounds.lean). It matches the
rotation-count and Boolean primitivity conclusion of the upstream
`oeis-a398769.R1.H2.R1.H1` step. Its dependency report contains only the
standard Lean axioms `propext`, `Classical.choice`, and `Quot.sound`.
No novelty claim is made.

## Setup

Let `w` be a decimal word with positive odd length `L`, using only digits
`{3,5,7,9}`. Its digit product is

    P = 3^alpha * 5^beta * 7^gamma,

where `alpha = count(3) + 2*count(9)`, `beta = count(5)`, and
`gamma = count(7)`. For an offset `t` modulo `L`, let `N_t` be the integer
obtained by cyclically rotating the word by `t` positions. All rotations
still have length `L` and product `P`.

Call an offset good if `9*P` divides `N_t`. Define

    M = 9*P,
    g = gcd(M, 10^L - 1),
    Q = M/g.

## Proposition

1. There are at most two good offsets.
2. If `L^2 * 10^L <= P^2`, there is at most one good offset.
3. If there is a good offset, the word is primitive.

The third conclusion follows from `primitive_words.md`, since `P` divides
the corresponding rotation and primitivity is invariant under rotation.
We prove the first two conclusions here.

## Lemma 1: the common divisor is small

The exact identity is

    g = 3^min(alpha+2, 2+v_3(L)).

Indeed `5` does not divide `10^L-1`. The order of 10 modulo 7 is 6, so `7`
does not divide `10^L-1` when `L` is odd. Finally,

    v_3(10^L-1) = 2 + v_3(L)

by the elementary 3-adic lifting identity. These account for all prime
factors of `M`.

In particular,

    g <= 9*3^v_3(L) <= 9L,
    Q >= P/L >= 3^L/L.                              (1)

The inequalities involving quotients are ordinary rational inequalities;
equivalently `L*Q >= P >= 3^L` are integer inequalities.

## Lemma 2: every gap between good offsets is long

Take two good offsets separated in the forward cyclic direction by an
integer `j` with `0<j<L`. Let `A` be the `j`-digit prefix moved from the
front to the back by that rotation. Then

    N_next = 10^j*N_current - A*(10^L-1).

Both values are divisible by `M`, so `M` divides `A*(10^L-1)`. Dividing
out the gcd gives `Q` divides `A`. The prefix consists of positive digits,
so

    0 < Q <= A < 10^j.                              (2)

This reasoning is about offsets; it does not assume in advance that the
rotation values are distinct.

## At most two good offsets

Suppose there were three distinct good offsets. Arrange them cyclically,
and let the three positive successive gap lengths be `j1,j2,j3`, with
`j1+j2+j3=L`. Apply (2) to each gap and multiply:

    Q^3 < 10^(j1+j2+j3) = 10^L.                    (3)

For `L>=5`, inequality (1) gives the reverse bound, because

    Q^3 >= 27^L/L^3 >= 10^L.                       (4)

For completeness, `27^L >= L^3*10^L` at `L=5` is the explicit integer
inequality `14348907 >= 12500000`. If it holds at `L>=5`, it holds at
`L+1`, since

    27L^3 >= 10(L+1)^3.

For example `(L+1)/L <= 6/5` gives
`10*((L+1)/L)^3 <= 432/25 < 27`. Thus induction proves (4) for every
`L>=5`. This contradicts (3).

The smaller positive odd lengths are immediate:

- `L=1`: a single digit has value equal to its product, so no rotation is
  divisible by `9P`.
- `L=3`: divisibility by `9P` implies divisibility by 9. Thus the digit sum,
  an odd integer between 9 and 27, must be 9 or 27. The word is consequently
  `333` or `999`. But `243` does not divide `333`, and `6561` does not divide
  `999`, so neither has a good offset.

This proves the bound of two for every positive odd length.

## The stronger product bound gives at most one

Suppose `L^2*10^L <= P^2` and two distinct offsets were good. Their two
positive cyclic gaps sum to `L`; multiplication of (2) gives

    Q^2 < 10^L.

But (1) and the assumed inequality give

    Q^2 >= P^2/L^2 >= 10^L,

a contradiction. Therefore at most one offset is good. QED.

## The remaining mathematical gap

A bound of two (or one) good offsets permits a single good primitive word.
The original conjecture requires proving that no primitive odd word over
this alphabet has `P*S` dividing its value, where `S` is the digit sum.
The spacing argument alone does not supply that additional obstruction.
