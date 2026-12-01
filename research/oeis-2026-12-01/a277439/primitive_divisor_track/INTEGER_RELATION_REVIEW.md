# Independent review of the odd integer-relation lattice

1 December 2026. Reviewed `../integer_relation_track/README.md` in full.
**The integer-basis theorem, fixed-support circuit theorem, and universal
H2 embedding are accepted within their stated scopes.** None proves the
original A277439 statement.

## 1. Integral parametrization and the all-N basis

The source substitution matrix `A=I+B` is lower unitriangular because
every canonical child is strictly smaller than its parent. Retaining
both neighbor contributions correctly handles multiplicity. Therefore
`A^(-T)` is integral, and the transformed source exponents characterize
unit products exactly. The ordinary prime-factor matrix has an identity
submatrix on prime columns; consequently its displayed composite-column
relations are an integral basis, not merely a rational spanning set.

The alternative multiplicative basis `2,c(p)` for odd primes is also
integral: each `c(p)` has its own p-coordinate one and only smaller
prime coordinates elsewhere. Descending elimination therefore uses no
division and gives the unique integer coordinates `t(n),beta_p(n)`.
For odd composites, the bound on beta support follows from the source
prime factors being at most `n/3` and canonical children at most
`(n+1)/2`. The triangular recurrence defining the additive weights h
is well-founded and computes the same residual t.

The scalar equation and forced prime coordinates in (6) are necessary
and sufficient for an odd signed unit relation. The positivity and
binary inequalities remain genuine extra conditions; they are not lost
in the reformulation.

The exact normal forms give `t(9)=-2,t(45)=-7`. The composite-coordinate
vectors `(3,-1)` and `(7,-2)` have determinant one and t-values one
and zero. Hence the proposed change of basis is unimodular and (9)
is a Z-basis of the full odd relation lattice for every `N>=45`.
The explicit coefficient of w in (10) is correct: applying
`b_9+3b_45` to every other basis vector gives zero, and applying it
to w gives one. The resulting signed relation with coefficient one
at any composite maximum `M>45` does not imply a positive or binary
relation; the note maintains this distinction.

## 2. Independent exact circuit certificate

`review_other_tracks.py` rebuilds all 31 columns from a fresh literal
quotient-indexed canonical `Fraction` recurrence. It imports no evaluator
from the reviewed track. Dividing every numerator and denominator by
the 30 stated row primes leaves one, independently certifying that no
prime row has been omitted. The rebuilt columns agree with both the
older relation record and the new saved minor.

I computed the 30-by-30 determinant by ordinary rational Gaussian
elimination, independently of the originating Bareiss routine:

\[
\det V_{S\setminus\{99\}}=8906678027.
\]

All saved coefficients are positive, their gcd is one, and their exact
valuation-weighted sum vanishes in every row. Thus rank is 30 and the
integer kernel on this fixed support is exactly the multiples of the
saved primitive vector. Every proper subset is independent, and every
nonzero nonnegative unit relation on this support repeats 99 at least
8906678027 times. This conclusion concerns this fixed support and unit
products; it does not extend to additional columns or arbitrary
integer-valued products.

The four normal forms at 9,45,99,723, the signed expression for two,
and the coefficient-one relation at maximum 99 were separately verified
by exact rational multiplication.

## 3. Universal H2 embedding

The cubic identity is exact:

\[
L(2L-3)^2-2=(L-2)(2L-1)^2.
\]

For odd `L>=3`, the proposed root is even and both neighbors are
composite, including the boundary `L=3`, where the factor `L-2` is
one but the other neighbor is a nontrivial square. Every prime factor
of the plus neighbor is at most `2L-3`, whose square is strictly below
that neighbor. Every prime factor of the minus neighbor is at most
`2L-1`, whose square is at most the minus neighbor and therefore
strictly below the plus neighbor. These are precisely the required H2
inequalities for both composite sides.

Every prescribed odd index divides L and is a proper divisor of the
plus neighbor. Thus the embedding works for every finite odd support;
it does not require the factors in the displayed construction to be
prime. The independently recomputed lcm and 134-digit root agree with
the saved certificate, and every one of the 31 indices divides the
plus neighbor. No c-value at that huge root was evaluated or assumed.

The embedded relation retains its original multiplicities and zero
coefficients at all additional support indices. It refutes independence
or absence of positive integer unit subrelations inside every H2
support. It says nothing about whether the complete support, with every
coefficient exactly one, has product one. That remaining distinction is
stated accurately in the originating note.

The reproducible independent checks are `review_other_tracks.py` and
`other_tracks_review_results.json` in this directory.
