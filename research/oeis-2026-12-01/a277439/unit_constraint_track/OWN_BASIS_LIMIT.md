# The own-prime shortcut also has limits in the integral prime basis

1 December 2026. **A277439 remains open.** The new square-coordinate
proof does not imply unrestricted own-prime survival after changing
basis. This note gives a conditional all-parameter cancellation and
two independently checked saved examples. Neither is an original
counterexample.

Use B_p and b_p(x)=B_p(c(x)) from `PRIME_BASIS_SQUARE.md`. These are
coordinates in the integral basis 2,c(r), not ordinary valuations.

## 1. A conditional larger-own cancellation family

Let q<p be odd primes with

    q^2=10p-1.

Then

    b_p(q^2)=-2,
    B_p(D(p*q^2))=0.                                   (1)

The argument below is independently accepted by the coordinating
researcher. No infinitude of prime parameter pairs is asserted.

First, the hypotheses force p>=11. For the smaller possibilities p=3,5,7,
the only odd primes q<p give q^2+1<10p. The affine-path argument for
B_p has exactly the support bound already proved in the square note:
x=Qt+B, p|t, |B|<=Q-1.

At R=10p-2, one has R<=p^2-1 for p>=11. If a proper child d=R/k
with k>2 had such a path, the square-size estimate would give kQ<=p,
and hence |kB|<=p-k<=p-3. The congruence kB=-2 (mod p) would then
force kB=-2, impossible for k>2. Thus only child 5p-1 can contribute.

At x=5p-1 any source path has x=ap+B, where a=Qt/p and |B|<=Q-1<=a-1.
The strict band a(p-1)<x<a(p+1) permits only a=5. A value a<=4 has
upper endpoint at most4p+4<x; a>=6 has lower endpoint at least6p-6>x
for p>=11. Since Q divides5, Q=1 or5. The first would have B=0 and
is impossible. Hence Q=5, terminal t=p, and B=-1.

Because 5 is prime, this path has one edge. A factor-prime edge has
composite affine multiplier hk with h,k>=2 and cannot occur. The
unique original edge is 5p-1=5*p-1, with coefficient -1. Its starting
index is even and composite, so it is not cut by a prime basis value.
Consequently

    b_p(5p-1)=-1,
    B_p(D(10p-2))=-1.                                  (2)

The proper divisors of 10p are2,5,10,p,2p,5p. The first three are below
p and have zero coordinate. Each of p,2p,5p has coordinate1: the source
weight is1, and the neighboring arguments of 2p and5p are congruent to
+/-1 modulo p and at most p^2-1, so the augmented closure lemma kills
their proper-divisor coordinates. Thus

    B_p(D(10p))=3.                                     (3)

Since q<p, B_p(q^2)=0 as an ordinary source integer. Applying the
canonical recurrence at q^2 to (2)-(3) gives b_p(q^2)=-2. The proper
divisors of p*q^2 are q,p,q^2,pq, and b_p(pq)=1 by the proved q<p
closure calculation. Their sum is0+1-2+1=0, proving (1).

The cancellation concerns the larger own coordinate. It says nothing
by itself about B_q or about either full neighboring product.

### The lower opposite neighbor has at least three prime factors

There is a further exact restriction relevant to the two-composite-child
frontier. With m=p*q^2, the same prime relation gives

    m-2=(2p-1)(5p+2)
       =(q-2)(q+2)(q^2+5)/10.                          (4)

The condition q<p forces q>9, while q^2=10p-1 implies q=+/-2 modulo5.
Since q is prime, these facts give q>=13. Exactly one of q-2 and q+2
is divisible by5. Divide that factor by5 and divide q^2+5 by2. The
resulting three integers are all greater than1 and have product m-2.
Thus Omega(m-2)>=3, and m-2 can never be a prime or semiprime opposite
branch in this conditional family. Only m+2 could meet that restriction.
This factorization conclusion needs no assertion that the three factors
are prime.

## 2. Simultaneous own-basis cancellation does occur for one branch

Take the already saved primes

    p=373649,       q=1933,       m=p*q^2=1396135378361.

The complete four-child table in the new basis is

| Child d | B_p(c(d)) | B_q(c(d)) |
| ---: | ---: | ---: |
| q | 0 | 1 |
| p | 1 | 0 |
| q^2 | -2 | 2 |
| pq | 1 | -3 |
| **D(m)** | **0** | **0** |

Thus the assertion that some prime dividing every odd composite m has
a nonzero **own prime-basis** coordinate in D(m) is false. This is the
same saved branch that defeated ordinary own-prime survival and the
own-prime local-square test, now checked in a different coordinate basis.

It is not a counterexample to A277439. Both m-2 and m+2 are composite,
as witnessed by m-2=3*465378459453 and m+2=11*126921398033,
and their additional proper-divisor products cannot be discarded when
forming an original S(m-1) or S(m+1). Nor is D(m) claimed to equal1.
More precisely, (4) gives three nontrivial factors
1931,387,1868247 of m-2, and

    m+2=11*3631*34954943.

Both opposite choices therefore have Omega at least three. This joint
zero does **not** refute a possible own-basis survival theorem under a
prime-or-semiprime opposite restriction. That more specific claim is
unproved; the present general counterexample must not be used to decide it.

## 3. The actual prime-opposite example is detected by the smaller basis coordinate

For the saved actual H2 case

    p=1622617,       q=6977,
    m=p*q^2=78986608690393,
    n=m-1,          n-1=m-2 prime,

the table is instead

| Child d | B_p(c(d)) | B_q(c(d)) |
| ---: | ---: | ---: |
| q | 0 | 1 |
| p | 1 | 0 |
| q^2 | -2 | 2 |
| pq | 1 | 1 |
| **D(m)=S(n)** | **0** | **4** |

All ordinary own-prime valuations had vanished at this original input.
The new B_q coordinate is4, so it independently detects nonunity once
the basis computation is certified. This does not establish a universal
statement for prime-opposite pairs: the first table shows why changing
basis alone cannot justify a generic own-coordinate argument.

The primality and H2 facts for this input are the earlier independently
certified facts in `../global_obstruction_track/README.md` and
`../principal_gap_review/LARGE_COUPLING_REVIEW.md`; no new prime search
was performed for this note.

## 4. Independent computation and exact scope

`saved_two_prime_basis.py` evaluates only these two fixed saved branches
by the contracted recurrence and saves `saved_two_prime_basis_checks.json`.
The independent script
`../squareclass_global_track/review_saved_two_prime_basis.py` imports
none of this track's implementation. It uses separate ordinary-source
weights and the canonical scalar recurrence, with only the elementary
index-below-target pruning, rather than the prime-cut implementation.
It certified73,390 distinct integer factorizations exactly and reproduced
every table entry. Its record is
`../squareclass_global_track/saved_two_prime_basis_independent_checks.json`.

These are exact coordinate certificates, not full reconstruction of the
two large rational numerators and denominators. The methods evaluate a
proved additive integer coordinate of the canonical rational recurrence.
No additional original inputs or parameter ranges were searched.
