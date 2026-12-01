# Actual neighboring ideals: a maximum gap and a failed replacement bridge

Date: 1 December 2026. **A277439 remains unsolved.** This track uses the
actual neighboring proper-divisor sets, rather than arbitrary binary odd
sets. It proves a gap below their maximum, derives one unrestricted
structural exclusion, and gives an exact H2 counterexample to a concrete
integrality-preserving replacement rule. None is a complete descent.

For an even integer `n>2`, write

\[
A_n=\{d:1<d<n-1,\ d\mid n-1\}
\mathbin\cup
\{d:1<d<n+1,\ d\mid n+1\},\qquad
S(n)=\prod_{d\in A_n}c(d).
\]

The two branches are disjoint, because the odd neighbors are coprime.
All members of `A_n` are odd, and each is used once.

## 1. A gap imposed by the actual pair of principal ideals

Suppose `A_n` is nonempty and put `M=max A_n`. Exactly one neighbor of
`n` has the form `m=qM`. Then `q` is an odd prime, is the smallest prime
factor of `m`, and satisfies `q<=spf(M)`. Every other `d` in `A_n` obeys

\[
\boxed{d\le \frac{qM+2}{q+2}.}
\]

Thus the maximum is separated from every other selected index by at least

\[
\frac{2(M-1)}{q+2}.
\]

If `M` is composite, then `q<=sqrt(M)`. This gap uses both neighboring
ideals and is absent from the general binary formulation.

### Proof

If `q=m/M` were composite, a prime divisor `r<q` of `q` would give a
proper divisor `m/r>M`, impossible. The same argument with any prime
factor of `M` less than `q` shows `q<=spf(M)`.

For a different divisor of `m`, its cofactor is an odd integer greater
than `q`, hence at least `q+2`. For a proper divisor `d` of the opposite
neighbor `m+delta`, where `delta` is `2` or `-2`, put
`r=(m+delta)/d`. If `r<=q-2`, then

\[
d\ge\frac{qM-2}{q-2}>M.
\]

If `r=q`, the prime `q` would divide `delta`, impossible because `q` is
odd. Hence `r>=q+2` on this branch as well. The displayed upper bound
follows. No estimate of the rational values `c(d)` is used.

## 2. A necessary condition on the maximum of a unit counterexample

If `S(n)=1` and `A_n` is nonempty, its maximum `M` must be composite.
Indeed, if `M` were prime, then `v_M(c(M))=1`, whereas every smaller
term has zero `M`-valuation by the canonical support bound. Therefore
`v_M(S(n))=1`, a contradiction.

Moreover, if this composite maximum has

\[
M=2p-1\quad\hbox{or}\quad M=2p+1
\]

for an odd prime `p`, then `S(n)!=1`. Except at the separately evaluated
maximum `M=9`, its `p`-valuation is exactly `-1`, so it is nonintegral.

### Proof of the companion exclusion

Let `m=qM` be the owning neighbor supplied by section 1. For composite
`M>=15`, the prime `p` is at least 7 and

\[
q\le\sqrt M<p-2.
\]

Write `M=2p+epsilon`, `epsilon=1` or `-1`. The prime `p` cannot divide
`m`: it divides neither `M` nor `q`. It also cannot divide the other
neighbor, because that would require

\[
p\mid q\epsilon+\delta,\qquad \delta\in\{-2,2\},
\]

where the right-hand integer is nonzero and has absolute value below
`p`. Hence `p` is not selected in `A_n`.

Use the already proved upper-band identity, with `x_j` the indicator of
membership in `A_n`:

\[
v_p(S(n))=x_p-x_{2p-1}-x_{2p+1},\qquad M<3p.
\]

Exactly one of the two negative terms is the maximum. The other is
either larger than the maximum or only two below it; section 1 excludes
the latter because its gap is greater than two for composite `M>=9`.
Thus `v_p(S(n))=-1`.

The only smaller composite maximum is `M=9`. Then `q=3` and the owning
neighbor is 27, so the actual even roots are exactly 26 and 28. Directly,

\[
S(26)=\frac{27}{32},\qquad S(28)=\frac{81}{80}.
\]

Consequently a hypothetical even unit counterexample has composite
maximum `M` and neither `(M-1)/2` nor `(M+1)/2` is prime. These two
positive integers are then both composite. The smallest composite `M`
that meets this necessary condition is 49. This is a structural
condition, not a replacement for the existing finite verification.

The continuation in `quarter_band_exclusions.md` excludes all maxima of
the forms `4p+/-1` and `4p+/-3` for prime `p`, including every small-prime
exception explicitly. It strengthens the necessary lower bound to
`M>=99`. This uses the actual maximum gap and odd quotient parity; it
does not give a universal descent.

`UNIT_REDUCTION.md` proves two broader noncancellation statements under
explicit prime-band hypotheses. In the upper band, actual ideals cannot
select a prime together with a compensating `2p+/-1` companion. In the
five-band range `M<5p`, `n+1<p^2`, and `p>=11`, zero valuation forces
all eight possible contributing positions to be absent. These give
genuine consequences of an assumed unit product, but do not produce a
smaller unit root.

## 3. Exact failure of a monotone replacement rule at actual H2 roots

One possible way to exploit the principal-ideal structure would be the
following unconditional replacement bridge:

> For every actual even-root set `A_n` with composite maximum `M`, put
> `R=A_n\{M}`. There is another actual even-root set `A_k` which contains
> `R`, has maximum below `M`, and satisfies `S(k)/S(n)` in the positive
> integers.

Such a replacement would preserve integrality if it were available in
a minimal-integral-product argument. Requiring the replacement to remain
an actual neighboring pair is a substantial additional condition. The
bridge as stated is **false**, already at an H2 root with a prime opposite
neighbor. There is a short elementary obstruction at `n=28`, and a
second obstruction at `n=148` that also illustrates how the principal
sets restrict all possible replacements.

### An elementary obstruction at maximum 9

At `n=28`, the neighbors are `27=3^3` and the prime 29, so

\[
A_{28}=\{3,9\},\qquad S(28)=\frac{81}{80},\qquad v_3(S(28))=4.
\]

For the seven smaller indices, the canonical 3-valuations are

| `d` | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `v_3(c(d))` | 0 | 1 | 0 | -1 | 1 | -1 | -1 |

In any actual denominator product `S(k)` all of whose children are below
9, each of 3 and 6 can occur at most once: neither can divide both
neighbors, whose gcd divides 2. Hence `v_3(S(k))<=2`. In particular,

\[
v_3\left(\frac{S(k)}{S(28)}\right)\le -2<0.
\]

This rules out an integral ratio for **every** smaller-maximum actual
product, allowing either parity, discarding the retained-set condition,
and including an empty child multiset. No finite candidate search is
required. Again the starting product is not 1: this is an obstruction to
the unconditional replacement rule, not to an equality-dependent descent.

### The actual principal-set constraints at maximum 49

Take `n=148`. Its neighbors are `147=3*7^2` and the prime 149, giving

\[
A_{148}=\{3,7,21,49\},\qquad R=\{3,7,21\}.
\]

It is H2: the squares of 3 and 7 are both less than 149. The exact values
are

\[
c(49)=\frac{91}{307200},\qquad
S(148)=\frac{120393}{360448000}.
\]

Every possible replacement in the displayed bridge can be classified
without an index cutoff. If an actual `A_k` contains `R`, then 21 is a
proper divisor of one odd neighbor `u` of `k`. Since `3|u`, that same
neighbor contributes `u/3`, so `max A_k<49` implies `u<147`. The odd
multiple `u` of 21 is greater than 21; therefore `u` is 63 or 105. This
gives exactly

\[
k\in\{62,64,104,106\}.
\]

Their actual added terms and exact ratios are:

| `k` | `A_k\R` | `S(k)/S(148)` | 7-valuation of the ratio |
| ---: | --- | ---: | ---: |
| 62 | `{9}` | `207360/91` | -1 |
| 64 | `{5,9,13}` | `28800/49` | -2 |
| 104 | `{5,15,35}` | `400000/4641` | -1 |
| 106 | `{5,15,35}` | `400000/4641` | -1 |

Every ratio is nonintegral. Equivalently, `v_7(c(49))=1`, whereas the
added products have 7-valuations `0,-1,0,0`; none can replace that source
while keeping all the remaining terms.

### A stronger obstruction: retaining the remaining terms is unnecessary

In fact **no actual root of either parity whose denominator children are
all below 49 has an integral ratio `S(k)/S(148)`**. This includes the
empty child multiset. Thus even removing some or all of the retained
terms cannot repair a single-step integer-multiplier descent at this
root.

For this statement define `S(k)=D(k-1)D(k+1)` for every integer `k>2`,
retaining the multiplicity of an index that occurs in both branches.
The relevant coordinates of the original product are

\[
v_{13}(S(148))=1,\qquad v_7(S(148))=3.
\]

For every index `2<=d<=48`, the exact 13-coordinate of `c(d)` is

\[
v_{13}(c(d))=
\begin{cases}
1,&d\in\{13,26,39\},\\
-1,&d\in\{25,27,38,40\},\\
0,&\text{otherwise}.
\end{cases}
\]

Indeed, every denominator child is below 25. Among these smaller terms
only `c(13)` has a nonzero 13-coordinate. It is a direct child precisely
when a neighbor is 26 or 39; the three multiples of 13 supply the
positive source terms.

If a smaller-maximum product has 13-coordinate less than one, its ratio
to `S(148)` is already nonintegral. Otherwise one of 13, 26 or 39 must
be selected. Divisor closure forces 13 itself to be selected. Write its
owning neighbor as `u=13t`, with `t>=2`.

- If `u` is even, `u/2<49` forces `t` to be 2, 4 or 6.
- If `u` is odd, then `t` is an odd integer below 49. It is either an
  odd prime at most 47, or it is 9. To see the latter assertion, if `t`
  is composite and `r=spf(t)`, the proper divisor `13t/r<49` gives
  `t/r<=3`. Both `r` and `t/r` are odd integers at least three, so
  `t/r=3` and `r=3`, yielding `t=9`.

This leaves 18 possible owning neighbors: multiply 13 by

\[
2,3,4,5,6,7,9,11,13,17,19,23,29,31,37,41,43,47.
\]

For each, the only possible roots are `u-1` and `u+1`. Rejecting those
whose opposite branch has a child at least 49 leaves exactly the 24
roots below. Their exact 7-coordinates are grouped for compactness:

| `v_7(S(k))` | All surviving roots `k` with that value |
| ---: | --- |
| 1 | 27, 64, 77, 92, 118 |
| 0 | 51, 79, 90, 116, 402 |
| -1 | 25, 38, 40, 66, 142, 168, 222, 480, 612 |
| -2 | 53, 144, 300, 378 |
| -3 | 558 |

Every value is less than three. Consequently every proposed ratio has
a negative 13-coordinate or a negative 7-coordinate. This proves the
stronger assertion for all `k>2`; no arbitrary root cutoff is being used.
The small coordinate table is verified both from literal rational values
and from independently propagated integer prime exponents.

This is a counterexample to the **unconditional replacement bridge**,
even after dropping its retention and parity restrictions. It is not a
counterexample to A277439, to binary odd nonintegrality, or to a bridge
that assumes a genuine unit/integral product at its starting root. Here
`S(148)` is itself nonintegral. An equality-dependent operation or a
replacement by a product of several smaller-root quantities remains
possible in principle.

## 4. The next kernel band can cancel across the large maximum gap

The maximum gap is an index-set fact; it does not make all lower
valuation contributions disappear. An exact small example is `n=276`:

\[
275=5^2\cdot11,\quad277\text{ prime},\quad
A_{276}=\{5,11,25,55\}.
\]

The maximum is `M=55=4*13+3`, its owning cofactor is `q=5`, and its gap
to the next selected term is 30. Nevertheless

\[
v_{13}(c(55))=1,\qquad v_{13}(c(25))=-1,
\qquad v_{13}(S(276))=0.
\]

The other selected terms have zero 13-coordinate. Thus the protected
positive `4p+3` coefficient at the maximum can be cancelled by the lower
`2p-1` term in an actual H2 principal ideal, even with `p>q+2`. This
refutes the proposed extension that the half-prime condition and the
maximum gap automatically isolate that next-band coordinate. It does
not refute an estimate with stronger hypotheses. Here the 11-coordinate
of `S(276)` is 2, so this is not a unit product.

The arithmetic source of the additional requirement is explicit. If
`M=4p+t`, `t=3` or `-3`, and a potential lower negative term is
`d=2p+epsilon`, then

\[
m+\delta=2q d+q(t-2\epsilon)+\delta,
\qquad\delta\in\{0,-2,2\}.
\]

The quotient of an odd neighbor by odd `d` must be odd, whereas `2q` is
even. Consequently `2p-1>5q+2` rules out such a divisor, because the
absolute remainder is at most `5q+2<d`. The weaker condition `p>q+2`
does not suffice, as the example demonstrates.

## 5. Verification and the remaining issue

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/neighbor_descent_track/verify_neighbor_descent.py
```

The verifier computes the displayed terms by the literal positive
rational recurrence using `Fraction`, also computes prime-valuation
vectors independently from source factorizations, and checks the exact
replacement classifications, all four displayed ratios, and the 24-case
two-coordinate obstruction. It checks the gap
and the half-prime valuation formula on a small audit prefix; that finite
audit is not the proof of either unrestricted structural statement. No
original-conjecture interval bound is extended. The separate independent
audit in `../principal_gap_review/README.md`, sections 3 and 4, confirms
the complete maximum-49 replacement obstruction and the elementary
maximum-9 argument using forward scalar and full-vector canonical
propagation, without importing this implementation.

The unresolved point is still an equality-dependent operation that
preserves a usable invariant while reducing the maximum. The principal
sets supply a strong gap and precise divisibility constraints, but they
also restrict possible completions enough to invalidate the concrete
monotone rule above. None of these results closes the composite-maximum
case.
