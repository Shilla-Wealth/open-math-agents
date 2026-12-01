# Arithmetic source removal and the six-step transfer

1 December 2026. **A277439 remains unsolved.** This note gives an exact
Möbius reduction of the actual neighboring-divisor products, an exact
six-step transfer, and a limitation on eliminating its correction by a
fixed multiplicative invariant. Two explicit even H2 inputs refute the
natural Eisenstein-norm shortcuts. These are written arguments with exact
checks, not a new Lean module or a counterexample to the original target.

The older dyadic and ternary conjugations, factorial cumulation, and
scalar-gauge obstruction are in `../global_operator_second_track/` and
`../theory/square_boundary_and_series.md`. They are not used as new
results here. In particular, the failed integrality of the old weighted
product Q is not assumed.

## 1. An exact source-reduced recurrence for D

Use the canonical positive rationals

    c(n)=n/[D(n-1)D(n+1)],
    D(m)=product_{1<d<m, d|m} c(d),

and put D(0)=D(1)=c(1)=1. Define, for m>=1,

    B(m)=product_{d|m} c(d)=c(m)D(m),
    R(m)=B(m)/m=D(m)/[D(m-1)D(m+1)].                 (1)

Both expressions for R(1) are 1. Define the integer atom

    ell(m)=p if m=p^a with p prime and a>=1,
           1 otherwise,
    rho(m)=m/ell(m).

Thus rho(1)=1; rho(m)=1 for primes; and rho(m)>1 for every composite m.
Ordinary multiplicative Möbius inversion gives

    product_{d|m} B(d)^mu(m/d)=c(m),
    product_{d|m} d^mu(m/d)=ell(m).

The second identity follows prime by prime, or from the familiar
Möbius transform of log m. Consequently

    product_{d|m} R(d)^mu(m/d)=c(m)/ell(m).          (2)

Separate the d=m factor and use (1) and the canonical recurrence. The
neighbor product cancels on the two sides, leaving

    D(m)=rho(m) product_{1<d<m, d|m} R(d)^[-mu(m/d)]
        =rho(m) product_{1<d<m, d|m}
          [D(d-1)D(d+1)/D(d)]^mu(m/d).             (3)

Equation (2) transforms the log m source into its von Mangoldt atom;
the subsequent cancellation in (3) leaves the complementary integer
rho(m). It retains all Möbius signs. For m>=3 every displayed
d+1 is smaller than m; at m=1,2 the product is empty. The d=1 factor
was omitted because R(1)=1. Thus (3) is a valid triangular rational
recursion, including its small boundaries.

## 2. The exact reduction for an actual root

For n>2 let S(n)=D(n-1)D(n+1), the original denominator whose equality
to 1 is at issue. Set

    G(n)=rho(n-1)rho(n+1),
    w_n(d)=indicator(1<d<n-1 and d|n-1) mu((n-1)/d)
          +indicator(1<d<n+1 and d|n+1) mu((n+1)/d).

The two summands are both retained if a divisor occurs on both sides.
In particular no inappropriate disjointness assumption is made for odd
n. Applying (3) to the two actual neighbors gives

    S(n)=G(n) product_d R(d)^[-w_n(d)].             (4)

All d in this product are at most floor((n+1)/2). Moreover G(n) is an
integer and is strictly greater than 1 precisely when at least one
neighbor is composite. It is tempting, but invalid, to discard the
correction in (4) merely because this source is positive.

Write

    X(m)=D(m)/rho(m),
    C(n)=S(n)/G(n).

The actual correction has the particularly simple exact form

    C(n)=X(n-1)X(n+1).                             (5)

Equivalently, (4) is a product of D(t) with integer charge

    k_n(t)=w_n(t-1)+w_n(t+1)-w_n(t).

If W_n(x)=sum_d w_n(d)x^d, its charge polynomial is

    sum_t k_n(t)x^t=(x+x^(-1)-1)W_n(x)
                   =x^(-1)Phi_6(x)W_n(x).         (6)

There is no negative power because w_n is supported at d>=2. For n>=4
every relevant D(t) has t<n; n=3 is directly S(3)=2. This is a genuine
neighbor-specific reduction, but it does not turn S(n)=1 into a smaller
equality S(t)=1.

## 3. What the six-step factor actually proves

Apply any additive valuation to the positive rationals, and write
d_m for its value on D(m) and r_m for its value on R(m). The same
algebra also holds for ordinary real logarithms. Equation (1) becomes

    r_m=d_m-d_(m-1)-d_(m+1),
    [d_(m+1),d_m]^T = T[d_m,d_(m-1)]^T - [r_m,0]^T,
    T=[[1,-1],[1,0]].

Here T^3=-I and T^6=I. The determinant of T is always 1; it is not a
determinant depending on whether an original root is a twin-prime center.
Keeping the forcing terms gives the exact identities, for n>=0,

    D(n)D(n+3)=1/[R(n+1)R(n+2)],                  (7)
    D(n+6)/D(n)=R(n+1)R(n+2)/[R(n+4)R(n+5)].      (8)

For example (7) follows by adding the equations for r_(n+1) and
r_(n+2), and (8) follows by dividing two copies of (7).

There is an exact finite Green formula as well. Let h(k), k>=0, have
period six with values

    1, 1, 0, -1, -1, 0.

Since d_0=d_1=0, induction in the forced transfer gives

    d_m=-sum_{j=1}^{m-1} h(m-1-j) r_j,
    D(m)=product_{j=1}^{m-1} R(j)^[-h(m-1-j)].      (9)

Combining (3) and (9) does give a genuine integer identity. For every
m>=1,

    product_{j=1}^{m-1} R(j)^[indicator(j|m)mu(m/j)-h(m-1-j)]
      =rho(m)=m/ell(m).                            (9a)

The exponent involving mu is defined as zero when j does not divide m.
Thus (9a) is 1 at primes and a strictly larger integer at composites.
It concerns a full signed initial-interval product of R values. Equality
S(n)=1 does not make that product 1, so it is not itself a test deciding
the original neighboring product.

The six-periodicity does not erase the R terms. Evaluating the formal
charge polynomial (6) at a primitive sixth root makes it zero, but
specializing its index variables to the actual D(t) values does not
annihilate the correction: their Helmholtz defect is precisely R(t).
Already R(3)=1/2.

### The homogeneous quadratic form is not monotone under forcing

The matrix T preserves Q(x,y)=x^2-xy+y^2. The forced step instead obeys

    Q(x-y-r,x)-Q(x,y)=r^2-r(x-2y).                 (10)

For the actual 2-valuations, at m=3 the triple (d_m,d_(m-1),r_m)
is (0,0,-1), so the change is +1. At m=5 it is (0,1,-1), so the
change is -1. Thus the usual positive quadratic form of the six-step
matrix supplies neither an unforced conservation law nor a monotonic
energy for the canonical sequence.

## 4. Actual even-root corrections generate all positive rationals

There is a universal limitation on dropping the correction in (4).

**Proposition.** The multiplicative subgroup generated by the actual
numbers C(n), for even n>=4, is all of Q_(>0).

**Proof.** By (5), X(3)=1 and, for each odd m>=5,

    X(m)=C(m-1)/X(m-2).

Thus every odd-indexed X(m) lies in the subgroup generated by the even
root corrections. We show that these odd X(m) already generate every
prime.

The first two cases are

    X(9)=1/2,
    X(15)=1/12.

They generate 2 and 3. For a prime p>3, take

    m=6p-3=3(2p-1),     k=2p-1.

Because m is odd and divisible by 3, its largest proper divisor is k.
Every other proper divisor is below k. At an index d<2p-1, all canonical
children are below p, so v_p(c(d))=v_p(d). Since p does not divide m,
none of those children contributes a p-source. At k=2p-1, the upper
neighbor 2p contributes its proper child p, and the lower neighbor has
no p-contribution. Hence v_p(c(k))=-1. It follows that

    v_p(X(6p-3))=-1.                               (11)

For a prime r>p, every proper divisor d of m is below 2r-1. Thus
v_r(c(d))=v_r(d), with no induced r-contribution. If r divides m, it
divides k; since k<2r, this forces k=r and m=3r. Its single r-source
in D(m) is canceled by the r-source of rho(m)=m. If r does not divide
m, both coordinates are zero. Thus

    v_r(X(6p-3))=0 for every prime r>p.             (12)

Equations (11)-(12) say that X(6p-3) is p^(-1) times a rational supported
only at smaller primes. Induction therefore obtains p from the previously
obtained smaller primes and this X-value. Every positive rational is a
product of integral powers of primes, proving the proposition.

In particular, no nontrivial homomorphism from positive rationals to an
abelian group can annihilate all actual even-root corrections C(n). This
includes a fixed norm quotient if the proposed argument would send every
correction to its identity class. The proposition does **not** prove the
same assertion after restricting all n to H2; it does not prohibit a
field or invariant depending on n; and it does not prove or disprove
S(n)!=1 at an individual root.

There is a smaller explicit consequence entirely within H2. The following
five even H2 corrections were checked directly; this is a fixed list,
not an additional range search:

| n | Neighbor factorizations | C(n) |
| ---: | :--- | :--- |
| 10 | 3^2; 11 | 1/2 |
| 26 | 5^2; 3^3 | 3/160 |
| 28 | 3^3; 29 | 9/80 |
| 44 | 43; 3^2*5 | 81/7168 |
| 74 | 73; 3*5^2 | 75/851968 |

These corrections generate 2,3,5,7,13: first recover 2 from C(10),
then 3 from C(28)/C(26)=6, then 5 from C(26), 7 from C(44), and
13 from C(74). Therefore a homomorphism annihilating **all H2 corrections**
must at least annihilate these five primes. This is only an explicit
subgroup inclusion; no generation of every prime by H2 corrections is
claimed. The list and the distinction from the universal even-root
proposition were independently checked by the coordinating research
agent.

## 5. The natural sixth-root norm obstruction fails inside H2

Let zeta satisfy zeta^2-zeta+1=0. In Q(zeta)=Q(sqrt(-3)),

    N(a+b zeta)=a^2+ab+b^2.

### An actual even H2 denominator can already be a norm

At n=74 the neighbors are the prime 73 and 75=3*5^2. Every prime of
the composite neighbor has square below n+1=75, so this is H2. Exact
canonical arithmetic gives

    S(74)=5625/851968=(75/256)^2/13,
    c(74)=63045632/5625.

Since N(4-zeta)=13,

    S(74)=N(75/[256(4-zeta)])
         =N(225/3328+(75/3328)zeta).               (13)

This is not 1, but it is a norm. Thus universal non-normness in the field
suggested by the six-step factor cannot prove the original target, even
after restriction to even H2 inputs.

### A non-norm Möbius source can be canceled by the actual correction

At n=606 the neighbors are 605=5*11^2 and the prime 607. Both 5^2 and
11^2 are below 607, so this is another genuine even H2 input. Its source
in (4) is

    G(606)=605=5*11^2.

Every rational norm a^2+ab+b^2 has even 5-valuation: after scaling a,b
to 5-adic units or integers, the quadratic form has no nonzero zero
modulo 5. Indeed its discriminant -3 is 2 modulo 5, a nonsquare.
Thus G(606), with 5-valuation one, is not a norm.

Nevertheless the literal canonical product is

    S(606)=76704199/10915931848637310566400
          =11^4*13^2*31 / (2^38*3^12*5^2*7^2*61).  (14)

Put q=11^2*13/(2^19*3^6*5*7). Since N(5+zeta)=31 and
N(5+4zeta)=61, an explicit norm witness is

    S(606)=N(q(5+zeta)/(5+4zeta))
          =N((49q/61)-(15q/61)zeta).               (15)

The actual sparse correction in this instance is

    C(606)=R(55)R(121)/R(11),
    v_5(C(606))=-3.

It cancels the source norm class: v_5(G)=1 while v_5(S)=-2. Thus not
only the unconditional non-norm statement but also the attempted
inheritance of a non-norm source through (4) is false. No assertion here
is an original counterexample: both rational S-values are nonunit.

## 6. Reproduction, review, and remaining gap

Run from the repository root:

    python research/oeis-2026-12-01/a277439/six_step_track/exact_checks.py

The implementation imports no saved kernel or valuation data. It evaluates
the canonical recurrence by memoized proper-divisor products of exact
Fractions. `exact_checks.json` contains the complete fractions, root
weights and correction factors for (13)-(15), explicit quadratic norm
witnesses, the two energy changes, and ten triangular generator checks.

The declared identity checks are 128 Möbius-atom identities, 128 source
reductions, 126 actual root-pair/charge identities, 129 three-step and
129 six-step identities, and 128 finite Green products. These audit
boundaries and implementation; the universal claims rest on the proofs
above, not the finite prefix. The generator statement is checked at the
ten primes from 2 through 29. The fixed norm failures are at 74 and 606;
no original-conjecture interval extension is claimed.

The independent all-parameter algebra and norm review is saved in
`../primitive_divisor_track/SIX_STEP_REVIEW.md`. Its separate
`review_other_tracks.py` uses a fresh literal quotient-indexed Fraction
recurrence and reproduces both norm failures, the sparse correction at
606, selected triangular generators, and transfer boundaries. The
coordinating research agent separately checked all displayed identities,
the generator proof, both norm witnesses, and the five fixed H2 subgroup
values. These are internal independent mathematical reviews, not external
peer review or Lean verification.

The unresolved step is still a nontriviality theorem for the specific
product in (4), after the full arithmetic correction is retained. The
source G>1, formal cyclotomic divisibility of the charge polynomial,
unimodular transfer, and homogeneous norm each fail to supply that step.
