# Unrestricted observations and limits of the lattice route

These are human arguments. They are not Lean proofs and do not settle the
canonical A398769 statement.

## 1. The digit sum also consumes the 5-adic allowance

Let N be a positive integer all of whose decimal digits belong to
`D={3,5,7,9}`. Then

    v5(N) <= 8.                                            (1)

To prove this, build a possible suffix divisible by increasing powers of
5. If a suffix u of length r-1 is fixed, extending it by a leading digit d
requires

    u/5^(r-1) + d*2^(r-1) = 0 (mod 5).

The four allowed digits have distinct residues modulo 5, so there is at
most one extension. The unique suffixes for r=1,...,8 are

    5, 75, 375, 9375, 59375, 359375, 3359375, 93359375.

At r=9, the previous suffix divided by 5^8 is 239, and `2^8=1 (mod 5)`.
An extension would therefore need `d=1 (mod 5)`, which none of D supplies.
This excludes divisibility by 5^9 for every word of length at least nine.

There is a short-word issue to check. A positive multiple of 5^9 has at
least seven decimal digits. If N has seven or eight digits, divisibility
by 5^9 would force its whole expansion to be the seventh or eighth word
above. But these values are respectively `43*5^7` and `239*5^8`, whose
5-adic valuations are seven and eight. This proves (1) for all lengths.

Now let b count the digit 5, and let S be the digit sum. If `P*S divides N`,
then

    b + v5(S) <= v5(N) <= 8.                                (2)

Thus the suffix needed by the original conjecture is the suffix for
`r=b+v5(S)`, not merely the suffix for b. Whenever r is at most the word
length, that entire suffix must occur. In the odd-length situation of the
original target, r cannot exceed the word length: if an odd length L were
smaller than r, divisibility by 5^L would force the whole word to be the
Lth listed suffix; the odd entries have valuation exactly L, a contradiction.
For L>=9, (1) already gives r<=8<=L.

This refinement explains why some early lattice profiles were excluded
for an elementary reason. In a three-5 profile with S=135, the fourth
digit from the right must be 9, because the required suffix is 9375.
If all nines had been fixed elsewhere while remaining digits were allowed
only to be 3 or 7, that profile was already impossible. The preferred
profiles ending `-full5` enforce (2) before the other positions are fixed.

The refinement does not bound the total length. For example, it gives no
extra 5-adic consumption when S is coprime to 5.

## 2. A fixed short carry vector obstructs a uniform norm separation

In the binary lattice construction, free position i contains either 3 or
7, with its indicator x_i contributing `4*10^i*x_i` to N. The lattice has
a modular equation and a count equation. Suppose three consecutive
positions i,i+1,i+2 are free. The coefficient vector

    (10,-11,1)

at these positions has count sum zero and weighted value zero:

    10-11+1 = 0,
    10*10^i - 11*10^(i+1) + 10^(i+2) = 0.

It therefore gives a homogeneous lattice vector for **every modulus**.
If the weights have first been reduced modulo M, the weighted sum is an
integer multiple of M, removed by the modulus row. Its centered variable
coordinates are `(20,-22,2)`, and all modular, count, and embedding-height
coordinates are zero. Its squared Euclidean norm is

    20^2 + 22^2 + 2^2 = 888.                               (3)

A valid binary word with n variables and embedding height H has squared
norm `n+H^2`. Consequently, once `n+H^2 >= 888`, a proof that **every**
nonzero lattice vector is longer than a valid word is impossible for such
a profile: (3) is an explicit counterexample to that separation. This
does not construct an admissible digit word, since the vector's entries
are not centered binary coordinates. It shows why ignoring the digit
box and relying only on norm cannot directly give a uniform-length proof.

This barrier does not invalidate the finite certificates saved here,
whose target squared norms are at most 125.

## 3. Freeing all 3/7/9 choices introduces an even shorter relation

Consider the natural one-hot extension: three binary indicators at each
free position choose digit 3, 7, or 9, and an equation forces their sum to
one. Global equations fix the three digit counts. This more flexible
model would avoid fixing the positions of the nines in advance.

However, the coefficient triple `(-1,3,-2)` satisfies both

    -1+3-2 = 0,
    -3+3*7-2*9 = 0.

Place this triple at one free position and its negative at another.
Each local one-hot count and each local numeric value are unchanged, and
the global digit counts cancel between the two positions. Thus this too
is a homogeneous lattice vector for every modulus. Under the same
centering by a factor of two, its squared norm is

    2*( (-2)^2 + 6^2 + (-4)^2 ) = 112.                     (4)

As the number of free positions grows, the candidate norm again exceeds
this fixed extraneous norm. A shortest-vector separation in this direct
one-hot model therefore encounters a barrier earlier than the binary
model. This is a proved limitation of that particular norm argument,
not a proof that all lattice, bounded-coefficient, or integer-programming
methods must fail.

`lattice_barriers.py` verifies the integer identities, their norms, the
eight suffixes, and failure of the ninth extension. The arbitrary-length
and arbitrary-modulus statements follow from the identities above, not
from extrapolation of a finite search.
