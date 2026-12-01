# Approaches tested and exact limits of the results

This file records mathematical reductions and failed directions. It must
not be read as a solution of the original conjecture.

## 1. No digit 7 reduces the mixed branch to digits 3 and 9

Assume a counterexample contains 3 or 9 but no 7. A number using only
3,5,9 cannot be divisible by 25: its last two allowed digits give no suffix
25,75,00,50. Hence at most one 5 occurs. The established necessary condition
`9 | S` implies, modulo 3, that the number of 5s is divisible by 3. Therefore
there are no 5s at all, and the word uses only 3 and 9.

This reduction is proved. Excluding all words over `{3,9}` remains unproved.
The stronger candidate claim that no multi-digit `{3,9}` word is divisible
by its digit product is consistent with the recorded tests, but is not a
lemma proved by this work.

## 2. Separate prime-adic conditions do not suffice

Exact witnesses show why an argument has to couple the conditions.

For `N=33777`, the product is `P=3087=3^2*7^3` and the sum is `S=27`.
The required complete 3-adic condition holds:

    v_3(N) = 5 = v_3(P*S).

But `7` does not divide `N`, so the 7-adic condition fails. This is not a
counterexample.

For `N=97335`, the product is `P=2835=3^4*5*7` and the sum is `S=27`.
The complete 5-adic and 7-adic conditions hold, and `S` itself divides `N`:

    N = 5*7*27*103.

However `v_3(N)=3`, whereas `v_3(P*S)=7`. This too is not a counterexample.
These identities are checked by `verify_obstructions.py` using Python
integer arithmetic.

The root research file gives a stronger obstruction to a fixed-modulus
strategy: admissible odd words can satisfy any prescribed finite powers
of 3 and 7 simultaneously. Such examples do not supply the exponents that
grow with their digit counts.

## 3. A useful modular exclusion for smooth constructions

There is no number of at least two digits over `{3,7,9}` of the form
`3^a*7^b`. Indeed, its final two digits are both odd, so its residue modulo
20 is one of `13,17,19`. In contrast, every `3^a*7^b` has residue modulo 20
in the multiplicative subgroup `{1,3,7,9}`. The two sets are disjoint.

Consequently, if a no-5 word of at least two digits is divisible by its
digit product `P`, its quotient `N/P` must have a prime factor other than
3 and 7. This helps reject some smooth-number constructions; it does not
exclude arbitrary quotients. In particular, it is not a proof of the
mixed branch.

## 4. Sparse 7-adic exponential estimates

The expression

    F(L,j)=7*10^L-18*10^j-25

in the two-5 branch has high-valuation solutions modulo fixed powers of 7;
a bound for one fixed modulus is not an unrestricted argument. A direct
application of the p-adic Subspace Theorem does show that only finitely
many pairs can satisfy `7^(L-2) | F(L,j)`. The detailed proof is in
`sparse_branch_finiteness.md`.

The finiteness theorem is ineffective. It neither locates all possible
exceptions nor puts them below the ten-million-digit range already
searched. Treating that finite search as a proof after invoking an
ineffective finiteness theorem would be a logical error.

## 5. Moment expansion at the prime 3

Writing `10=1+9` gives the exact identity

    N = sum_(r=0)^(L-1) 9^r * T_r,
    T_r = sum_(i=r)^(L-1) digit_i * binom(i,r).

This turns divisibility by a large power of 3 into successive carry
congruences among the nonnegative moments `T_r`. For example, when the
required power includes 9, `T_0=S` must be divisible by 9. If `9^R | N`,
the carries can be written

    c_0=0,
    c_(r+1)=(c_r+T_r)/9,   r=0,...,R-1,

where `T_r=0` for `r>=L`, and every displayed quotient must be an integer.
All these statements
are identities or necessary conditions, not an exclusion theorem.

The obstacle is that the moments grow with both position and length, and
no monotone or contracting quantity was established that makes this carry
system impossible when the required exponent is tied to digit counts.
The analogous 7-adic constraints still have to be imposed. No unsupported
claim that the carries must eventually fail is made here.

## 6. The rotation argument's remaining gap

The proved rotation-spacing theorem gives at most two offsets divisible
by `9P`, or at most one when `P^2 >= L^2*10^L`. The primitivity theorem
excludes all proper repeated words. Neither theorem excludes a single
primitive good word. No implication from `P*S | N` to the existence of
additional good rotations was found or assumed.

## 7. An additional excluded factor in the sparse branch

The upstream reduction excludes factors 11 and 13 from the digit sum of a
two-5/all-other-7 candidate. The same congruence argument excludes 37.
If `j=3 (mod 6)` and `L` is odd, then

    25+18*10^j = 6 (mod 37),
    7*10^L is one of 33,7,34 (mod 37).

The identity `9N+25+18*10^j=7*10^L` therefore makes `37 | N` impossible.
Since the digit sum `7L-4` must divide `N`, it too is not divisible by 37.
Equivalently, `L` cannot be `27 (mod 37)`.

This argument is kernel-checked in `SparseFilters.lean`; its two theorems
have only the standard axioms `propext` and `Quot.sound`, as recorded in
`sparse-filters-compile.log`. It provides a modular filter, not a covering
of all possible lengths.
