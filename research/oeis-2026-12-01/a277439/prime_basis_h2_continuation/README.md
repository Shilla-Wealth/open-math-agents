# Own prime-basis cancellation survives a prime opposite neighbor in H2

2 December 2026. **A277439 remains open.** This continuation proves a
conditional family of exact basis-coordinate cancellations, generalizing
the earlier auxiliary-prime value five. It then gives an independently
verified actual H2 root with a prime opposite neighbor at which **both
own prime-basis coordinates of the composite neighbor vanish**.
The full rational denominator is nevertheless not one: a certified
external prime has valuation minus two.

This is a counterexample to a proposed detector, not to A277439. It
removes the remaining prime-opposite qualification of the own-basis
shortcut in `../unit_constraint_track/OWN_BASIS_LIMIT.md`. No new Lean
module or proof of the unrestricted conjecture is claimed.

## 1. Definitions and the contracted path facts being used

The canonical recurrence is

\[
 c(1)=1,\qquad c(n)=\frac{n}{D(n-1)D(n+1)},\qquad
 D(m)=\prod_{\substack{1<d<m\\d\mid m}}c(d).
\]

The existing integral multiplicative basis is `2,c(s)` over odd primes
`s`. Write `B_p` for the additive coordinate satisfying

\[
 B_p(2)=0,\qquad B_p(c(s))=\mathbf 1_{s=p},
 \qquad b_p(x)=B_p(c(x)).
\]

In particular, `B_p(p)=1` and `B_p(s)=0` for every prime `s<p`.
The reviewed contracted recurrence from
`../unit_constraint_track/PRIME_BASIS_SQUARE.md` expands composite-index
values into paths terminating at a multiple `t` of `p`. A complete path
has

\[
 x=Qt+B,\qquad |B|\le Q-1.
 \tag{1}
\]

Its original edges have coefficient minus one and multiplier at least
two. A positive edge induced by factoring an ordinary source has
multiplier `hk`, with both `h,k>=2`, and therefore has composite
multiplier. Prime-index columns other than `p` stop with value zero.

We use the already reviewed consequence of (1): if

\[
 R\le p^2-1,\qquad R\equiv\pm1\pmod p,
\]

then every proper divisor of `R` has zero `b_p` coordinate. This closure
statement is proved by writing `R=k(Qt+B)`, obtaining `kQ<=p` and
`|kB|<=p-2`, and observing that `kB=±1` is impossible for `k>=2`.

## 2. General auxiliary-prime cancellation theorem

**Theorem.** Let `r,p,q` be odd primes with `q<p` and

\[
 q^2=2rp-1.
 \tag{2}
\]

Then

\[
 b_p(q^2)=-2,
 \qquad B_p(D(pq^2))=0.
 \tag{3}
\]

No infinitude of prime triples satisfying (2) is asserted. The prior
`q²=10p−1` result is the special case `r=5`.

### Proof

First `q>2r`, hence `p>2r`. Otherwise `q²+1=2rp` together with `p>q`
would be impossible. In particular all of `2,r,2r` are below `p`.

Consider `R=2rp−2`, which is at most `p²−1`. If a path from a proper
child `d=R/k`, `k>=2`, reaches a multiple of `p`, (1) gives

\[
 kQ\le p,\qquad |kB|\le p-k,
 \qquad kB\equiv-2\pmod p.
\]

For `k>2`, the only representative of minus two in this permitted
range is `-2` itself, which cannot be divisible by `k>2`. Thus only
`d=rp−1`, the quotient-two child, can contribute.

At `x=rp−1`, put `a=Qt/p`. Equation (1) implies the strict support
band `a(p−1)<x<a(p+1)`. Since `p>r`, the unique possible value is
`a=r`. As `r` is prime, either `Q=1`, which would require offset zero
and is impossible, or `Q=r` and `t=p`. The product of edge multipliers
is prime, so the path has a single edge. It cannot be a positive
factor-prime edge, whose multiplier is composite. It is exactly

\[
 rp-1=r\,p-1,
\]

with coefficient minus one. Its starting node is even and greater than
two, so no prime-index stop removes it. Therefore

\[
 b_p(rp-1)=-1,
 \qquad B_p(D(2rp-2))=-1.
 \tag{4}
\]

The proper divisors greater than one of `2rp` are

\[
 2,\ r,\ 2r,\ p,\ 2p,\ rp.
\]

The first three have zero coordinate. Each of `p,2p,rp` has coordinate
one: its source has coordinate one, and the adjacent proper-divisor
coordinates vanish by the closure statement, since their arguments are
congruent to `±1` modulo `p` and are at most `p²−1`. Consequently

\[
 B_p(D(2rp))=3.
 \tag{5}
\]

The source integer `q²` has coordinate zero because `q<p`. Applying the
canonical recurrence at `q²=2rp−1` to (4) and (5) proves

\[
 b_p(q²)=0-(-1)-3=-2.
\]

Likewise `pq±1<=p²−1`, so the closure statement and the source
coordinate give `b_p(pq)=1`. The four proper children of `pq²` are
`q,p,q²,pq`, with coordinates `0,1,−2,1`. Their sum is zero, proving (3).

### A small restriction on the opposite neighbors

Equation (2) forces `r=1 (mod4)`. If `r=2` or `13 (mod15)`, neither
`pq²−2` nor `pq²+2` can be prime, and neither can be a prime square.
Indeed `p,q>2r>5`, so modulo five the primality of `p` forces `q²=1`;
then `p=r^(-1) (mod5)`. Modulo three, `q²=1` and `p=r^(-1)` also.
For `r=2 (mod15)`, three divides the lower neighbor and five divides
the upper; for `r=13 (mod15)`, five divides the lower and three divides
the upper. Their sizes rule out equality with the corresponding prime
or its square. Thus an actual H2 pair in these residue subfamilies must
have an additional composite-bearing opposite branch. This observation
does not rule out that larger support.

## 3. A certified actual H2 root with both own coordinates zero

Take

\[
 r=89,\qquad q=103651,\qquad p=60356909,
\]

and define

\[
\begin{aligned}
 m&=pq²=648446250537745109,\\
 n&=m+1=648446250537745110,\\
 Q&=m+2=648446250537745111.
\end{aligned}
\]

All of `r,p,q,Q` are prime. The certificate in section 5 verifies this
with exact integer modular powers and gcd operations. The identities

\[
 q²=10743529801=178p-1,
 \qquad p²=3642956464034281<Q
\]

show that this is an even **H2** root: every prime factor of its composite
lower neighbor has square below `n+1`. The upper neighbor `Q` is prime,
so its `D` product is empty. Therefore

\[
 S(n)=D(n-1)D(n+1)=D(m)
     =c(q)c(p)c(q²)c(pq).
\]

The exact prime-basis table is

| Child | `B_p(c(child))` | `B_q(c(child))` |
| ---: | ---: | ---: |
| 103651 | 0 | 1 |
| 60356909 | 1 | 0 |
| 10743529801 | -2 | 2 |
| 6256053974759 | 1 | -3 |
| **Sum** | **0** | **0** |

The opposite prime also has `B_Q(S(n))=0`, because all four selected
indices are below `Q`. Thus every prime dividing either original
neighbor has zero coordinate in this basis.

The first column follows from the all-parameter theorem above. The
second column is an exact finite certificate independently recomputed
from the canonical recurrence. Thus the following proposed assertion is
false even with a prime opposite neighbor in H2:

> Some prime dividing the composite neighbor must have a nonzero
> coordinate of its own prime-index basis element in the full denominator.

This is distinct from earlier ordinary-own-valuation failures and from
the earlier basis failure where both opposite choices were composite.

## 4. A surviving external coordinate excludes this root

The integer

\[
 R=446860998197
\]

is prime, and

\[
 pq-1=14R,
 \qquad pq=6256053974759.
\]

The first three children `q,p,q²` are below `R`, so their ordinary
`R`-valuations are zero. Exact canonical evaluation gives

\[
 v_R(c(pq))=-2,
 \qquad v_R(S(n))=-2.
 \tag{6}
\]

This can also be checked through the existing large-prime recurrence:
at `14R+1` the `14R` branch contributes three, while the opposite branch
contributes `v_R(c(7R+1))=-1`. Every other child in that branch has zero
coordinate by the strict source-path bound; `R` exceeds all the fixed
coefficients involved. Thus the total is `-3-(-1)=-2`.

Finally

\[
 n\bmod R=103652\ne0.
\]

Hence `v_R(c(n))=2`, while `v_R(n)=0`. In particular `c(n)!=n`, and
`S(n)!=1`. The zero own coordinates are not a counterexample to the
original conjecture. The ordinary own `q` coordinate also detects this example: its child
values are `1,0,2,-5`, summing to minus two. Thus this example does not
refute a detector allowed to combine ordinary and prime-basis own
coordinates. The external coordinate in (6) is even, so it alone does
not settle the full squareclass-span candidate either.

## 5. Independent exact verification

`prime_certificate.json` contains complete recursive Lucas certificates
for `89,103651,60356909,R,Q`. There are 29 certificate nodes in total.
The verifier requires a complete factorization of `N−1` into recursively
proved primes, a base `a` with `a^(N−1)=1 (mod N)`, and

\[
 \gcd(a^{(N-1)/s}-1,N)=1
\]

for every distinct prime `s` dividing `N−1`. This proves that `a` has
order exactly `N−1` modulo `N`, which forces `N` to be prime. The
verifier uses only the Python standard library; it does not trust a
probable-prime test or a symbolic package. The certificate generator
uses SymPy only to propose factorizations and witnesses.

`independent_audit.py` separately recomputes both basis columns. It
factors every needed integer by exact trial division through an
Eratosthenes table, up to 2,501,210. Its only coordinate cutoff is
triangularity below the target prime. It uses neither the discovery
program's affine-band pruning nor its contracted prime-index stop:
ordinary-prime source weights are evaluated, then the full canonical
child sum is subtracted. All intermediate integer factorizations are
therefore independently certified by trial division.

The audit visits 57,662 value states for the `p` column, 424,155 for the
`q` column, and 401 for the external ordinary coordinate, sharing a
cache of 616,730 factorizations. These counts describe this fixed audit,
not new coverage of a consecutive original-conjecture interval.

Run from this directory:

```sh
python verify_prime_certificate.py
python independent_audit.py
```

The latter also invokes the primality verifier and writes
`independent_audit.json`. Discovery scripts are retained separately;
the exact conclusion concerns the certified root above. The
unrestricted H2 obstruction and the original Lean target remain open.
