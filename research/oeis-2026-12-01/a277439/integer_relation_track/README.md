# An exact integer description of odd multiplicative relations

Date: 1 December 2026. **A277439 remains unproved.** This pass replaces
the previously inadequate continuous relaxation by an explicit integer
relation lattice. It proves a complete parametrization of signed odd
unit relations and determines the exact lattice on the saved 31-term
positive relation's support. It does not characterize which parameters
produce nonnegative or binary coefficients on arbitrary supports.

The main new limitations are precise. On the saved support every nonzero
nonnegative unit relation repeats index 99 at least 8906678027 times.
However, in the unrestricted signed lattice, every odd composite maximum
M>45 can have coefficient one. Thus repetition at a composite maximum
cannot follow from lattice divisibility alone; positivity and the actual
neighboring divisor sets still have to be used.

A subsequent [actual-support argument](ACTUAL_SUPPORT_DESCENT.md) does
use those two neighboring sets. If their largest child M has a prime
ell dividing M-1 or M+1 with ell^2>=n+1, the full denominator has
strictly negative ell-coordinate; at most two children contribute.
The exact H2 input 311468 has no such prime, so availability remains
unproved. A separate tighter band/cofactor condition handles composite
maxima M=2ell+/-1 for ell>=7 and gives v_ell(c(6ell+delta))=1 for
delta in {-4,-2,2,4}. These are conditional obstructions and written
infinite-family theorems, not a general descent.

## 1. Source back-substitution has an integral inverse

Fix N>=2 and index vectors by 2,...,N. Put

    B[n,d] = 1_(1<d<n-1 and d divides n-1)
           + 1_(1<d<n+1 and d divides n+1),
    A = I+B.

The two summands in B retain multiplicity: an even divisor can occur
in both neighbors of an odd n. Every nonzero B[n,d] has d<n, so A is
lower unitriangular over the integers. The canonical recurrence is

    log c = A^(-1) log(source),     source(n)=n.

For integer c-exponents a, let z=A^(-T)a. Then z is an integer vector
and

\[
\prod_{n=2}^N c(n)^{a_n}=\prod_{n=2}^N n^{z_n}.
\tag{1}
\]

Let F[p,n]=v_p(n), with p ranging over the primes at most N. The source
product in (1) is one exactly when Fz=0. Since the prime columns of F
are the coordinate unit vectors, its integer kernel has the explicit
basis

\[
r_m=e_m-\sum_{p\mid m}v_p(m)e_p,
\qquad m\le N\text{ composite}.
\tag{2}
\]

Indeed the composite coordinates z_m are arbitrary integers, and each
prime coordinate is forced to be -sum_(m composite) v_p(m)z_m. Thus
every c-unit relation has the unique integral expansion

\[
a=\sum_{m\text{ composite}} z_m A^T r_m.
\tag{3}
\]

This assertion uses neither a numerical rank calculation nor a conjecture
about prime-factor independence. Odd-only relations are exactly those
expansions for which every even coordinate of a is zero. The following
elimination solves those constraints in a more useful basis.

## 2. Eliminate the odd-prime c-values first

The positive rational numbers

    2, c(p) for odd primes p<=N

form an integer multiplicative basis of the positive rationals supported
on primes at most N. Their prime-exponent matrix is triangular with
diagonal entries one: c(p) has p-valuation one, and its remaining prime
support is below p. Thus every c(n), n<=N, has a unique representation

\[
c(n)=2^{t(n)}\prod_{p\text{ odd prime}\le N}c(p)^{\beta_p(n)},
\qquad t(n),\beta_p(n)\in\mathbb Z.
\tag{4}
\]

The representation is computed by clearing the largest remaining odd
prime coordinate with the corresponding c(p), then descending. It
requires integer additions and subtractions, with no division. In
particular t(2)=1, and for odd prime p one has t(p)=0 and beta_q(p)=1_(q=p).
For odd composite m, beta_p(m)=0 when p>(m+1)/2: its original source
has prime factors at most m/3, its denominator children are at most
(m+1)/2, and clearing a prime cannot introduce a larger one.

### A triangular scalar recurrence for t

There is a direct arithmetic version of the same elimination. Define
integer prime weights h(2)=1. For each odd prime p, after all smaller
indices have been computed, set

\[
h(p)=\sum_d B[p,d]t(d).
\]

Extend h completely additively to positive integers:
h(n)=sum_p v_p(n)h(p). Then

\[
t(n)=h(n)-\sum_d B[n,d]t(d).
\tag{5}
\]

At an odd prime the right side is zero by the definition of h(p); at a
composite n every prime factor and every dependency index is smaller
than n. Together with t(1)=0 and t(2)=1, this gives a well-founded exact
integer recurrence. Equivalently, h is the additive homomorphism on
rational prime exponents that takes 2 to one and every odd-prime c(p)
to zero. Formula (5) follows from the original recurrence, so the scalar
description and descending prime elimination coincide.

### Positive and binary relations after elimination

Let C_N be the odd composite indices at most N. If a has only odd
coordinates, the unit condition is equivalent to

\[
\sum_{m\in C_N}t(m)a_m=0,
\qquad
a_p=-\sum_{m\in C_N}\beta_p(m)a_m
\quad(p\text{ odd prime}).
\tag{6}
\]

Consequently all nonnegative integer unit relations are parametrized
exactly by integer a_m>=0 satisfying the first equation and making
every forced prime coefficient in the second equation nonnegative.
For a binary relation one additionally requires a_m in {0,1} and every
forced a_p in {0,1}. A unit relation with no composite term is necessarily
zero. This is a complete elimination description, not a proof that its
Boolean feasible set is empty.

## 3. An explicit integer basis for every N>=45

Two small exact normal forms are

\[
c(9)=2^{-2}c(3)^2c(5)^{-1},
\qquad
c(45)=2^{-7}c(3)^2c(7)c(11)^{-2}c(23)^{-1}.
\tag{7}
\]

For an odd composite m define its exponent vector

    alpha_m = e_m - sum_p beta_p(m)e_p.

Its c-product is 2^t(m). Put

    lambda = 3 alpha_9 - alpha_45,
    w      = 7 alpha_9 - 2 alpha_45.

Their c-products are respectively two and one. Explicitly,

\[
2=\frac{c(9)^3c(5)^3c(7)}
        {c(45)c(3)^4c(11)^2c(23)}.
\tag{8}
\]

Thus odd c-values through 45 already generate the source factor two
with integer signed exponents. For every N>=45 the map from all odd
c-exponents through N onto all prime-exponent vectors through N is
surjective. There is no missing congruence class in this unrestricted
integer image.

**Integer-basis theorem.** For N>=45, the following vectors form a
Z-basis of all odd c-unit relations through N:

\[
w,\qquad
u_m=\alpha_m-t(m)\lambda
\quad(m\in C_N\setminus\{9,45\}).
\tag{9}
\]

Each is a unit relation by construction. To prove completeness and
integral uniqueness, first use (6) to identify a unit relation with its
composite-coordinate vector b satisfying sum_m t(m)b_m=0. In the 9,45
coordinates the two vectors

    v=(3,-1),       w_comp=(7,-2)

have determinant one. Their scalar t-values are one and zero. They
therefore give an integral change of basis, after which the kernel of
the scalar equation has basis w_comp and e_m-t(m)v for the other
composites. Lifting with alpha proves (9).

More explicitly, a relation a has the unique expansion

\[
a=(a_9+3a_{45})w
  +\sum_{m\in C_N\setminus\{9,45\}} a_m u_m.
\tag{10}
\]

This also gives the rank: the number of odd composite indices through
N minus one. The rank is proved structurally, rather than inferred from
finite matrix experiments.

### What this says about a composite maximum

For every odd composite M>45, u_M has coefficient one at M and no
index larger than M. The other composite coordinates it can introduce
are only 9 and 45; its other coordinates are smaller primes. Hence a
unit relation with a coefficient-one composite maximum always exists
in the **signed** lattice. Positivity cannot be discarded in an attempt
to prove a repetition obstruction at that maximum.

For example,

\[
c(99)c(3)^5c(11)^3c(23)^2c(45)^2
  =c(9)^6c(5)^3c(17).
\tag{11}
\]

The maximal index 99 occurs once. This is a signed relation, with terms
on both sides; it is not a nonnegative product equaling one. Also the
residuals themselves have mixed signs: t(9)=-2, t(45)=-7, t(99)=2 and
t(723)=24. In particular a universal even-residual congruence already
fails at 45, and a fixed negative sign fails at 99.

## 4. The saved 31-term support is exactly a primitive circuit

Let S be the 31 indices in ../independent-track/odd_unit_relation.json,
and let a* be its saved positive coefficient vector. This section uses
exact arithmetic on that fixed support; it does not consider all odd
indices at most 723.

The canonical valuation matrix V_S has 30 prime rows and 31 columns.
After deleting column 99, the resulting 30-by-30 integer matrix has

\[
\det(V_{S\setminus\{99\}})=8906678027=a^*_{99}\ne0.
\tag{12}
\]

Rows and columns are ordered increasingly in the saved certificate.
The coefficient gcd of a* is one. The exact canonical recurrence gives
V_S a*=0, independently agreeing with literal rational computation of
every column. Equation (12) proves rank 30. Therefore the rational
kernel is one-dimensional and spanned by a*. Its integer kernel is
exactly Z a*: if a rational multiple of this primitive integer vector
is integral, its denominator divides every entry and hence equals one.

It follows that:

- Every proper subset of S is multiplicatively independent. Any
  nonzero relation would otherwise extend by zeros to a nonzero
  multiple of a*, whose coordinates are all nonzero.
- Every nonzero nonnegative integer unit relation supported in S is
  k a* for an integer k>=1.
- In particular its coefficient at 99 is at least 8906678027. No
  nonempty binary subset of S has product one.

This settles the exact integer-relation question on the particular
support that produced the fractional feasible point in the previous
run. Adding other odd indices can introduce new relations; the large
coefficient requirement must not be transferred to those larger supports.
It also concerns unit products, not arbitrary integer-valued products.

## 5. Relation to the original neighboring-divisor supports

For an even non-twin root n, its denominator support A_n consists of
the proper divisors greater than one of n-1 and n+1. These sets are odd,
disjoint and divisor-closed. A hypothetical equality S(n)=1 would have
the specific composite parameters

    a_m = 1_(m in A_n),    m odd composite,

and the forced prime coefficients in (6) would have to be exactly
1_(p in A_n), not merely arbitrary nonnegative numbers. Thus (6) is an
exact integer reformulation retaining an explicit place for the paired
divisor structure.

No proof was obtained that these specific parameters violate (6), or
force a coefficient above one. The circuit result in section 4 concerns
one fixed support, and the general basis in section 3 includes signed
relations with coefficient-one composite maxima. Neither closes this
remaining step. In particular there is no justification for assuming
that the saved relation is the only positive relation in the full
ambient prefix, or for ignoring new columns when a divisor closure is
taken.

### Every finite odd support embeds in an actual H2 support

The paired H2 structure does not prohibit unit relations somewhere inside
its support. In fact there is an explicit uniform embedding.

**H2 embedding theorem.** Given any finite set S of odd indices at least
three, choose an odd integer L>=3 divisible by every element of S and set

\[
n=L(2L-3)^2-1.
\tag{13}
\]

Then n is even, both neighbors are composite, the root lies in H2,
and every element of S is a proper divisor of n+1. The proof is the
elementary identity

\[
n+1=L(2L-3)^2,\qquad
n-1=(L-2)(2L-1)^2.
\tag{14}
\]

Both factors 2L-3 and 2L-1 exceed one, so both neighbors are composite.
Every prime factor of n+1 is at most 2L-3, since L<=2L-3. Its square is
therefore less than n+1. Every prime factor of n-1 is at most 2L-1, and
(2L-1)^2<=n-1<n+1. Thus every own-prime square satisfies the strict H2
bound. Finally s divides L and L<n+1 for each s in S, proving proper
divisibility. This proof uses neither a conjecture about prime values
nor a factorization of the constructed neighbors.

Apply (13) with L=lcm(S) for the saved 31-term relation. The exact value
is

    L=277561053892855787571473879184274938412161675.

It gives a 134-digit H2 root whose actual denominator support contains
that entire positive unit relation. The audited factorization pattern
and exact root are saved in the JSON file. The relation's multiplicities
remain the original large ones, and all other denominator indices have
coefficient zero in this subrelation. **No value for the complete
denominator product at that root is claimed.**

Consequently neither multiplicative independence of actual H2 supports
nor absence of a nonzero nonnegative integer unit subrelation can be a
valid general shortcut. Any such property that only excludes a bad
sub-support already fails inside this explicit family. The original
question requires the full support with every coefficient exactly one;
the embedding theorem makes that distinction unavoidable.

## 6. Reproduction and verification scope

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/integer_relation_track/audit_integer_relations.py
```

The script imports no earlier valuation evaluator. It computes the
canonical rational recurrence with `Fraction` and independently with
integer prime vectors, and verifies that the columns agree at the four
declared indices and all 31 saved relation terms. It checks (7), (8)
and (11) by exact rational arithmetic; verifies the saved huge relation
by complete integer valuation sums; reconstructs that relation by (10);
and computes (12) by fraction-free Bareiss elimination, checking each
integer division. It also checks the single prescribed H2 embedding of
the saved support by exact integer factor identities and size bounds,
without computing c at the large root. The output includes the entire
minor and its ordering in `integer_relation_audit.json`.

There is no optimizer, new prefix search, numerical rank assumption,
Lean certificate, or claim of an original counterexample. The general
statements are the written integer-linear arguments above; the finite
arithmetic certificate is limited to the specified matrix and identities.

An independent review accepted the integer-basis proof, primitive-circuit
argument and H2 embedding, and recomputed the determinant with rational
Gaussian elimination rather than Bareiss elimination. It rebuilt all 31
columns from literal Fractions. See
`../primitive_divisor_track/INTEGER_RELATION_REVIEW.md`,
`review_other_tracks.py`, and `other_tracks_review_results.json` in that
same directory. The subsequent actual-support criteria have their own
review linked from ACTUAL_SUPPORT_DESCENT.md.
