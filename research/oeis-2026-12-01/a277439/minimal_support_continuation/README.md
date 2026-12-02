# Minimal composite support: a new size exclusion and a failed quartic scalar

2 December 2026. **A277439 remains open.** This pass proves a uniform
exclusion when a remaining branch has the form \(pq^2\), \(q<p\),
and \(q^2<10p-1\). It also disproves the proposed fourth-power scalar
lemma \(B_p(D(p^4))\ne0\), at \(p=269\). That cancellation survives
an actual semiprime opposite neighbor, but the example is H1 and
does **not** refute the prime-opposite or H2 versions.

A separate exact near-multiple formula retains the prime-index stops
in the integral basis. Its inheritance consequence refines a previously
saved ordinary-coordinate result; it adds no new H2 quartic coverage.

## 1. Definitions and the new size exclusion

Use the canonical recurrence

\[
c(n)=\frac{n}{S(n)},\qquad S(n)=D(n-1)D(n+1),\qquad
D(m)=\prod_{\substack{d\mid m\\1<d<m}}c(d).
\]

The integral multiplicative basis is \(2,c(r)\) for odd primes \(r\).
Let \(B_r\) be its additive coordinate at \(c(r)\), and write
\(b_r(x)=B_r(c(x))\). Prime-index columns obey
\(b_r(s)=\mathbf1_{s=r}\), and \(B_r(2)=0\).
These are not ordinary valuations.

### Sharp sufficient size bound

**Theorem.** Let \(q<p\) be odd primes with \(q^2<10p-1\). Then

\[
\boxed{b_p(q^2)\ge-1,\qquad B_p(D(pq^2))=2+b_p(q^2)\ge1.}
\tag{S1}
\]

If one neighbor of an even root is \(pq^2\) and the opposite neighbor
is prime or semiprime, then \(c(n)\ne n\).

The useful structural fact is a complete small-index classification.
Write \(\chi_{\mathrm c}(z)=1\) if \(z\) is composite, and 0 otherwise.
For \(p\ge5\) and **composite** \(x<5p\), all nonzero possibilities
occur in the following rows; elsewhere \(b_p(x)=0\).

| Composite index \(x<5p\) | \(b_p(x)\) |
|---|---:|
| \(2p,3p,4p\) | 1 |
| \(2p\pm1,\ 3p\pm1,\ 5p-1\) | \(-1\) |
| \(4p\pm1\) | \(-2+\chi_{\mathrm c}(2p\pm1)\) |
| \(4p\pm2\) | \(1-\chi_{\mathrm c}(2p\pm1)\) |
| \(4p\pm3\) | \(\chi_{\mathrm c}(2p\pm1)\) |

The signs within each row are matched. At prime indices the separate
basis rule applies: \(b_p(p)=1\), and all other prime columns are zero.
In particular the \(4p\pm3\) row requires its **outer** index to be
composite as well. This includes the endpoint \(5p-1\), with negative
coefficient, and does not omit a positive source-prime correction.

**Proof of the table.** First, below \(5p/2\) the only possibly
nonzero \(b_p\) columns are \(p,2p,2p-1,2p+1\), with values
\(1,1,-\chi_{\mathrm c}(2p-1),-\chi_{\mathrm c}(2p+1)\).
This follows directly from the recurrence: the only proper neighboring
divisor at or above \(p\) that can contribute is \(p\), and below
\(2p-1\) only its own prime column survives.

For composite \(x<5p\), every ordinary prime factor \(s\) is below
\(5p/2\). Besides \(s=p\), its ordinary source weight \(B_p(s)\)
can be nonzero only if \(s=2p\pm1\) is prime, because the proper
neighboring divisors of \(s\) are below \(5p/4+1/2<2p-1\);
only the column \(p\) can contribute. In that case \(B_p(s)=1\).
Since \(p^2\ge5p\), the integer source \(x\) therefore has coordinate
one precisely at \(2p,3p,4p\), or at \(x=4p\pm2\) when \(2p\pm1\)
is prime, and zero otherwise.

The children of \(x\) are at most \(5p/2\), so use the four possible
nonzero columns from the first paragraph. A child \(p\) occurs at
\(x=kp\pm1\), \(k=2,3,4\), and at \(x=5p-1\). A child \(2p\)
occurs only at \(4p\pm1\). A child \(2p-1\) occurs only at
\(4p-3,4p-1\), and a child \(2p+1\) only at \(4p+1,4p+3\).
A larger cofactor for these latter children would exceed the
\(x<5p\) bound. Subtracting those child coordinates from the integer
source proves the table. Prime-index columns are stopped separately.

**Proof of (S1).** Since \(q<p\), the integer source \(q^2\) has
coordinate zero. Every selected child of \(q^2\pm1\) is strictly
below \(5p\). The table shows that each positive child coefficient
is one. There can be at most one such child:

- A child among \(p,2p,3p,4p\) requires \(p\mid q^2+1\):
  divisibility of \(q^2-1\) is impossible because \(q+1<p\).
  Write \(q^2+1=Kp<10p\). The quotient \(K\) is even; modulo 4
  it is 2 or 6 among the possibilities below 10. The value 6
  would give \(q^2\equiv2\pmod3\), impossible. Thus \(K=2\),
  and the only proper divisor among these four is \(p\).
- A child \(4p\pm2\) can only have cofactor two: a cofactor at
  least three gives \(3(4p-2)>10p\). But then the neighboring
  integer is \(8p\pm4\equiv4\pmod8\), whereas \(q^2\pm1\)
  is 0 or 2 modulo 8. Thus neither can occur.
- Likewise a child \(4p\pm3\) can only have cofactor two, since
  \(3(4p-3)>10p\) for \(p\ge5\). The plus sign gives residue
  6 modulo 8 and is impossible. The minus sign requires
  \(q^2+1=8p-6\), or \(q^2=8p-7\), and gives at most the
  single positive child \(4p-3\).

The first and last possibilities cannot coexist. Thus the sum of
all selected child coordinates is at most one; negative terms only
decrease it. Its negative, \(b_p(q^2)\), is at least \(-1\).
The saved closure result gives \(b_p(pq)=1\), so summing the
four children \(p,q,q^2,pq\) proves (S1). A prime or semiprime
opposite branch has only prime-index children distinct from \(p\),
and consequently adds zero to this coordinate.

The threshold is sharp for this unrestricted branch-coordinate
bound. The already proved relation \(q^2=10p-1\) gives
\(B_p(D(pq^2))=0\); \(q=13,p=17\) is one exact instance.
See [OWN_BASIS_LIMIT.md](../unit_constraint_track/OWN_BASIS_LIMIT.md).
This endpoint is not claimed to be an original unit root, or to
settle the endpoint with a prime opposite neighbor.

The proof and endpoint were separately reviewed in
[SHARP_SUPPORT_REVIEW.md](../ray_independent_continuation/SHARP_SUPPORT_REVIEW.md).

### Exact formula in the smaller range

**Corollary.** Let \(q<p\) be odd primes with \(q^2<4p\). Then

\[
\boxed{B_p(D(pq^2))\in\{1,2,3\}.}
\tag{1}
\]

Consequently, if one neighbor of an even root is \(pq^2\) and the
opposite neighbor is prime or semiprime, the root cannot satisfy
\(c(n)=n\).

**Proof.** The saved square/closure argument gives \(b_p(pq)=1\).
The proper divisors of \(pq^2\) are \(p,q,q^2,pq\), so

\[
B_p(D(pq^2))=2+b_p(q^2).
\tag{2}
\]

Since \(q<p\), the integer source \(q^2\) has \(B_p\) coordinate zero.
For composite \(d<2p-1\), every prime factor of \(d\) and every
neighboring proper-divisor index are below \(p\), so \(b_p(d)=0\).
The only nonzero column below \(2p-1\) is therefore the prime \(p\),
whose coefficient is one. At \(d=2p-1\), the coefficient is \(-1\)
if \(d\) is composite, and zero if it is prime: in the composite
case its only contributing child is \(p\), coming from \(d+1=2p\).

Because \(q^2\equiv1\pmod8\) and \(p\) is odd, \(q^2<4p\) implies
\(q^2\le4p-3\). Every proper divisor of \(q^2\pm1\) is thus at most
\(2p-1\), so only the columns \(p\) and \(2p-1\) can contribute.

The prime \(p\) never divides \(q^2-1=(q-1)(q+1)\), because
\(q+1<p\). If it divides \(q^2+1\), the quotient is even, positive,
and at most three; hence \(q^2+1=2p\). The divisor \(2p-1\) can
occur only when \(q^2+1=2(2p-1)\); the alternative
\(q^2-1=2(2p-1)\) would give \(q^2=4p-1\equiv3\pmod8\).

Applying the canonical recurrence gives the exact formula

\[
\boxed{
b_p(q^2)=
-\mathbf1_{q^2=2p-1}
+\mathbf1_{\substack{q^2=4p-3\\2p-1\ {\rm composite}}}.
}
\tag{3}
\]

The cases are mutually exclusive, proving (1).
The other branch has only prime-index children, all different from
\(p\) since the two odd neighbors are coprime. Its \(B_p\) coordinate
is zero, so (1) also gives a positive coordinate of the full \(S(n)\).

This is an all-parameter exclusion, not an inference from a prefix.
For example, \(q=5,p=13\) realizes the negative correction in (3),
and \(q=7,p=13\) realizes the positive correction. Prime stops are
necessary: \(q=3,p=3\) is outside the distinct-prime hypothesis, and
the coefficient at a prime index must not be expanded as composite.

## 2. Exact failure of the unrestricted fourth-power scalar lemma

The sufficient scalar proposed by the fourth-power track was

\[
F(p)=B_p(D(p^4))=1+b_p(p^2)+b_p(p^3)\ne0.
\]

For a prime or semiprime opposite neighbor its coordinate is also
the full denominator coordinate. Its nonvanishing would therefore
settle that family. Its vanishing does not say the denominator is a unit.

At \(p=269\),

\[
\boxed{b_{269}(269)=1,\qquad b_{269}(269^2)=2,\qquad
b_{269}(269^3)=-3,\qquad F(269)=0.}
\]

The powers are \(269^2=72361\), \(269^3=19465109\), and
\(269^4=5236114321\). The exact cubic-side data are:

| Integer \(R\) | Prime factorization | \(B_{269}(D(R))\) |
|---|---|---:|
| \(19465108\) | \(2^2\cdot13\cdot37\cdot67\cdot151\) | 17 |
| \(19465110\) | \(2\cdot3^4\cdot5\cdot7\cdot3433\) | \(-11\) |

Their sum is 6, so \(b_{269}(269^3)=3-6=-3\).
Every prime in the table has square below \(269^3+1\); the cubic
large-prime inheritance criterion is unavailable here.

The actual lower root has

\[
n=5236114320,\qquad n-1=71\cdot73748089,\qquad n+1=269^4.
\]

Both factors of \(n-1\) are prime. The full child set is
\(\{71,269,72361,19465109,73748089\}\), with \(B_{269}\) values
\(0,1,2,-3,0\). The cancellation therefore survives an
**actual semiprime opposite neighbor**.

This is H1: \(73748089^2>n+1\), and all other selected indices are
below \(73748089\). Hence \(v_{73748089}(S(n))=1\), which already
excludes a unit. The other orientation has
\(269^4+2=3\cdot11\cdot158670131\), so it has neither a prime nor a
semiprime opposite neighbor.

The branch \(D(269^4)\) has ordinary \(269\)-valuation \(-4\)
and coordinate \(-32173\) at the basis generator 2.
Changing to the prime-\(c\) basis can thus lose an existing ordinary
witness. This example does **not** settle the H2-only or
prime-opposite scalar question.

## 3. Affine support with the prime stops retained

The contracted recurrence and path proof are in
[PRIME_BASIS_SQUARE.md](../unit_constraint_track/PRIME_BASIS_SQUARE.md).
They are applied at composite indices only. Every contributing path
to a terminal multiple \(t\) of the target prime \(r\) obeys

\[
x=Qt+B,\qquad |B|\le Q-1.
\tag{4}
\]

The length-zero path has \(Q=1,B=0\).
Ordinary neighboring-divisor edges and positive factor-prime edges
both obey this bound. Prime-index columns other than \(r\) stop at
zero; they are never expanded as composite columns.

For an odd prime \(s\), put \(h_r(s)=B_r(s)\). Then

\[
h_r(s)=\mathbf1_{s=r}+\sum_{d\in A_s}b_r(d),
\tag{5}
\]

where \(A_s\) is the multiset of proper divisors of \(s-1,s+1\).
A nonzero term in (5) gives the same affine path after prepending
the edge from \(s\) to its divisor. Thus the path bound also controls
the ordinary prime source weights.

**Closure.** If \(R\le r^2-1\) and \(R\equiv\pm1\pmod r\), no path
from a proper divisor \(d=R/k>1\), \(k\ge2\), reaches a multiple
of \(r\).

Indeed,

\[
R=k(Qt+B)\ge kQ(r-1)+k.
\]

The bound on \(R\) forces \(kQ\le r\), hence
\(|kB|\le r-k\le r-2\). But \(kB\equiv\pm1\pmod r\) then forces
\(kB=\pm1\), impossible since \(k\ge2\). In particular every proper
divisor has zero \(b_r\), and every prime factor \(s\) of such a
composite \(R\) has zero \(h_r(s)\).

## 4. Near-multiple formula and strict negativity

**Lemma.** Let \(r\) be an odd prime, \(1\le a<r\), and
\(\epsilon=\pm1\). If \(a=1\), or if \(ar+\epsilon\) is prime,
then its \(b_r\) coordinate is zero. If \(a\ge2\) and
\(ar+\epsilon\) is composite, then

\[
\boxed{
b_r(ar+\epsilon)=-(\tau(a)-1)
-\mathbf1_{2\mid a}\,b_r((a/2)r+\epsilon),
}
\tag{6}
\]

and

\[
\boxed{-(\tau(a)-1)\le b_r(ar+\epsilon)\le-1.}
\tag{7}
\]

Here \(\tau\) counts positive divisors. Formula (6) is not applied
at prime indices.

**Proof.** The \(a=1\) case follows from support. Now assume
\(x=ar+\epsilon\) is composite and \(a\ge2\). Closure applied to
the prime factors of \(x\) gives a zero integer source \(B_r(x)\).

For the neighbor \(ar\), a source path from a proper divisor satisfies
\(ar\ge kQ(r-1)+k\). Since \(ar\le r^2-r\), this gives
\(kQ\le r-1\). The congruence \(kB\equiv0\pmod r\) and
\(|kB|<r\) force \(B=0\). Only divisor indices \(rj\), with
\(j\mid a\) and \(j<a\), can contribute.

For every \(1\le j<r\), \(b_r(rj)=1\): at \(j=1\) this is a
basis value, and otherwise the integer source has coordinate one
while closure kills the neighboring divisor products \(D(rj\pm1)\).
It follows that

\[
B_r(D(ar))=\tau(a)-1.
\tag{8}
\]

For the other neighbor \(R=ar+2\epsilon\le r^2-1\), a source path
with cofactor \(k\ge3\) would satisfy
\(|kB|\le r-k\le r-3\) and \(kB\equiv2\epsilon\pmod r\).
The only possible representative in that range is \(2\epsilon\),
if any, and \(k\ge3\) cannot divide it. Thus only cofactor 2 can
contribute, exactly when \(a\) is even, at child \((a/2)r+\epsilon\).
The canonical recurrence proves (6).

Induct on \(a\). For odd \(a\), (6) is \(-(\tau(a)-1)\).
For even \(a\), the smaller coordinate lies in
\([-(\tau(a/2)-1),0]\), including a prime stop and \(a/2=1\).
Therefore the upper bound is
\(-(\tau(a)-\tau(a/2))\le-1\), since
\(\tau(a)>\tau(a/2)\); the lower bound is immediate. This proves (7).

## 5. Prime-power inheritance in this basis

**Theorem.** If \(q,r\) are odd primes, \(j\ge3\),
\(r\mid q^j-1\) or \(r\mid q^j+1\), and \(r^2\ge q^j+1\), then

\[
\boxed{B_r(D(q^{j+1}))=b_r(q^j)<0.}
\tag{9}
\]

If \(n=q^{j+1}\pm1\) has a prime or semiprime opposite neighbor,
then \(B_r(S(n))<0\), so \(c(n)\ne n\).

**Proof.** Put \(M=q^j\le r^2-1\). All lower powers are proper
divisors of \(M\equiv\pm1\pmod r\), so closure gives zero for
their \(b_r\) coordinates. Write \(M=ar+\epsilon\). The multiplier
\(a\) is positive and even. The square threshold gives \(a\le r\),
and parity excludes equality, so \(2\le a<r\). Lemma (7) now proves
(9).

Also \(r^2\ge q^j+1\ge q^3+1>(q+2)^2\), hence \(r>q+2\).
The opposite neighbor is \(\epsilon q\pm2\pmod r\), a nonzero
integer of absolute value below \(r\). It is not divisible by \(r\).
If prime or semiprime, its proper-divisor columns are therefore
prime-index columns different from \(r\), all with coordinate zero.

The \(j\ge3\) guard is meaningful: at \(j=2,q=3,r=5\), the other
neighbor can be 25 and select \(c(5)\).

### Scope relative to existing work

DivisorClosure.lean and the
[primitive-divisor track](../primitive_divisor_track/README.md)
already prove ordinary-coordinate inheritance under this square
threshold and the required composite-neighbor guard. Their theorem
already settles the prime-opposite original inputs. The new part
here is the exact formula with prime stops and the resulting
semiprime-opposite consequence in the prime-\(c\) basis.

For \(j=3\), this adds **no H2 quartic coverage**: the prime-opposite
case was already covered, and a semiprime opposite a fourth power
is H1. This refinement is not an exclusion of the entire remaining
fourth-power configuration.

## 6. The resulting H2 frontier with exactly two composite children

The saved classification leaves only a \(p^4\) or \(pq^2\) branch,
with odd primes \(q<p\), opposite a prime or semiprime.

In fact an H2 root in these remaining forms cannot have a semiprime
opposite neighbor. The following elementary sharpening was supplied
by the coordinator and independently checked by the ray reviewer in
[MINIMAL_SEMIPRIME_REVIEW.md](../ray_independent_continuation/MINIMAL_SEMIPRIME_REVIEW.md).

A distinct-prime semiprime \(uv\), \(u<v\), is H1 in either orientation,
since \(v^2-uv=v(v-u)\ge2v>2\). An upper prime-square neighbor is
also H1, since its prime factor has square equal to \(n+1\).
Thus a semiprime opposite could only be the lower neighbor \(r^2\).

A fourth power cannot differ by two from an odd square, modulo 8.
For the other form one would have \(pq^2=r^2+2\). The case \(r=3\)
gives \(pq^2=11\), impossible. If neither \(q\) nor \(r\) is 3,
reduction modulo 3 gives \(p=3\), contradicting \(q<p\).
Hence \(q=3\). H2 at the upper neighbor \(9p\) requires \(p^2<9p\),
so \(3<p<9\). But modulo 8 the same equation forces
\(p\equiv3\pmod8\), impossible for the remaining primes 5 and 7.

Consequently both remaining H2 configurations have a **prime opposite
neighbor**. The sharp theorem in section 1 removes all the \(pq^2\) configurations with
\(p>(q^2+1)/10\). The remaining mixed branch must satisfy

\[
\boxed{q<p\le(q^2+1)/10,\qquad\text{opposite neighbor prime}.}
\tag{10}
\]

For a quartic branch, after the already excluded \(p=3\) cases,
\(p^4+2\) is composite modulo 3. The remaining necessary conditions are

\[
\boxed{
p\ge5,\quad n=p^4-1,\quad p^4-2\text{ prime},\quad
\ell^2<p^3+1\ \text{for every prime }\ell\mid(p^3-1)(p^3+1).
}
\tag{11}
\]

The last condition follows from the existing inheritance, or from
(9). No contradiction among (11) has been established. The \(p=269\)
example satisfies the cubic square bounds but not quartic primality.

The unrestricted conjecture is not reduced only to these two forms:
roots with more than two composite children remain as well.

## 7. Exact audits and bounded discovery

The quartic scalar falsification declared an odd-prime cap 500,
skipped all saved parameters, and stopped at its first zero.
It evaluated 33 of the 69 eligible new parameters, stopping at 269.
The cap was not raised. This was a test of a sufficient lemma,
not an original-conjecture interval scan.

Run from the repository root:

~~~sh
python research/oeis-2026-12-01/a277439/minimal_support_continuation/falsify_fourth_scalar.py
python research/oeis-2026-12-01/a277439/minimal_support_continuation/audit_minimal_support.py
~~~

The discovery script reproduces its saved rows using the frozen
fourth-power evaluator. The independent audit does not import it.
It uses two exact methods: a recursive prime-source coordinate
recurrence with only the trivial below-target pruning, and a full
descending composite-column rewrite that does not call that recurrence.

Every factorization in that audit is at most \(269^4+2\), certified
by trial division through a complete prime sieve to its square-root
bound. Products are reconstructed exactly. The full fourth-power
basis vector, cubic-side contributions, actual root factorizations,
and ordinary witness are saved in minimal_support_checks.json.

The fixed near-multiple, inheritance, and size-boundary examples
audit the implementations and prime-stop boundaries. The uniform
results rest on the written proofs, not the finite examples.
The independent review of the near-multiple proof and full quartic basis
reconstruction is recorded in
[MINIMAL_SUPPORT_REVIEW.md](../ray_independent_continuation/MINIMAL_SUPPORT_REVIEW.md).
No new Lean theorem or counterexample to A277439 is claimed.
