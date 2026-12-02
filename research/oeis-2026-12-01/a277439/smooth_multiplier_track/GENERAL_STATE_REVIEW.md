# Independent review: finite rational systems for every primitive kernel ray

2 December 2026. **I accept the proposed generalization.** It applies to
all positive multipliers, not only odd multipliers, and to every fixed
pair `a>=2`, `0<b<a`, `gcd(a,b)=1`. The gcd eligibility condition and the
primitive-offset filter are essential. No original A277439 theorem or
all-input cancellation obstruction follows from this result alone.

## 1. Kernel and state definitions

Use the canonical centered kernel

\[
 C(A,B)=\mathbf1_{B=0}
 -\sum_{\varepsilon=\pm1}\sum_{\substack{k\mid A\\k\ge2\\k\mid B-\varepsilon}}
 C(A/k,(B-\varepsilon)/k).
\]

Its first coordinate is positive, and every child has smaller first
coordinate. The state set is

\[
 \mathcal S_a=\{(u,z):u\mid a,\ |z|<u,\ \gcd(z,u)=1\}.
\]

At `u=1`, the only state is `(1,0)`. For `u>1` there are exactly
`2 phi(u)` states, one for each positive or negative reduced residue
strictly inside the interval. Thus

\[
 |\mathcal S_a|=1+2\sum_{\substack{u\mid a\\u>1}}\varphi(u)
 =2a-1.
\]

For every positive integer `y`, define

\[
 f_{u,z}(y)=
 \begin{cases}
 C((a/u)y,(by-z)/u),&\gcd(y,u)=1,\quad by\equiv z\pmod u,\\
 0,&\text{otherwise}.
 \end{cases}
\]

The initial state gives exactly `f_(1,0)(y)=C(ay,by)` for every positive
y, including even y.

## 2. Every original quotient gives exactly one proposed transition

Fix an eligible parent state and multiplier. Write

\[
 A=(a/u)y,\qquad B=(by-z)/u.
\]

For an original quotient/sign pair `k>=2`, `k|A`, `k|B−epsilon`, define

\[
 r=\gcd(y,k),\quad v=k/r,\quad y'=y/r.
\]

Then `gcd(y',v)=1`. Since `rv|(a/u)r y'`, Euclid's lemma gives
`v|a/u`. The shifted-offset divisibility is

\[
 uk\mid by-z-\varepsilon u.
\]

Since `r|y`, it implies `r|z+epsilon*u`. Dividing gives the exact
congruence

\[
 by'\equiv z'\pmod{uv},\qquad
 z'=(z+\varepsilon u)/r.
\]

Parent eligibility also gives `gcd(y',u)=1`. Together with
`gcd(y',v)=1`, this proves `gcd(y',uv)=1`. As `uv|a` and `gcd(a,b)=1`,
the congruence forces

\[
 \gcd(z',uv)=1.
\]

The transformed child is therefore precisely the state `(uv,z')` at
multiplier `y'`, and its kernel arguments equal the original child:

\[
 (a/(uv))y'=A/k,\qquad
 (by'-z')/(uv)=(B-\varepsilon)/k.
\]

The split is unique because `r` was defined to be `gcd(y,k)`. It is
not an arbitrary factorization of the original quotient.

## 3. The converse restores all eligibility conditions

Consider a proposed transition with

\[
 r\mid|z+\varepsilon u|,\qquad
 v\mid a/u,\qquad rv\ge2,\qquad
 (u',z')=(uv,(z+\varepsilon u)/r),\qquad
 \gcd(z',uv)=1.
\]

Suppose the target is eligible at `y'>=1`; put `y=r y'` and `k=rv`.
The frequently missed parent gcd condition follows automatically:

\[
 \gcd(r,u)=1,
\]

because `r|z+epsilon*u` and `gcd(z,u)=1`. Since target eligibility gives
`gcd(y',u)=1`, one obtains `gcd(y,u)=1`.

Multiplying the target congruence by `r` gives

\[
 by-z=r(by'-z')+\varepsilon u,
\]

so the parent is eligible and `k|B−epsilon`. Also `v|a/u` implies
`k|A`. Finally,

\[
 \gcd(y,k)=\gcd(r y',r v)=r,
\]

because target eligibility includes `gcd(y',v)=1`. Thus the forward
and reverse constructions are inverse and preserve the original sign.

This also explains the recurrence at an **ineligible** parent multiplier:
no target multiplier can be eligible, because that would imply parent
eligibility by the converse. Every right-hand transition term therefore
vanishes individually. No compensating cancellation is assumed.

## 4. State closure, sources, and transition weights

The integer `z+epsilon*u` is nonzero, since `|z|<u`. Its magnitude is
at most `2u−1`. If `v>=2`, then

\[
 |z'|\le2u-1<uv.
\]

If `v=1`, the condition `rv>=2` forces `r>=2`, giving

\[
 |z'|\le(2u-1)/2<u.
\]

Thus every retained target lies within the declared finite state set.
Unlike the odd-multiplier dyadic construction, the `v=1` case permits
`r=2`; the weaker bound still suffices.

The source term occurs exactly at `y=z/b` when this is a positive
integer. No extra source eligibility condition is needed: `z=by` and
`gcd(z,u)=1` imply `gcd(y,u)=1`, and the congruence is automatic. At
this source the canonical kernel inhomogeneity is exactly one. All
source multipliers obey `y<a`.

With `X(y)=prod_l x_l^(v_l(y))`, the exact coefficient identity is

\[
 f_{u,z}(y)=s_{u,z}(y)
 -\sum_{\substack{(\varepsilon,r,v)\text{ retained}\\r\mid y}}
 f_{uv,(z+\varepsilon u)/r}(y/r).
\]

Consequently the formal series transition has weight `−X(r)`.
Different original quotient/sign pairs retain their multiplicities;
parallel state edges must be added, not deduplicated.

## 5. Rationality and the finite prime alphabet

Every edge multiplier satisfies

\[
 1\le r\le2u-1<2a.
\]

Every source multiplier is below `a`. Thus only primes below `2a`
appear in source or transition monomials. Constant-weight edges have
`r=1`, hence `v>=2`, so they strictly increase `u`. Ordered by increasing
`u`, the constant transition matrix is strictly upper triangular.
Therefore the matrix `I+T` has determinant with constant term one,
and its formal inverse exists and is rational.

One can justify the finite alphabet before writing a finite-variable
power-series ring. In a coefficient recurrence, every transition reduces

\[
 (a/u)y\quad\text{to}\quad(a/(uv))(y/r)
 =((a/u)y)/(rv),
\]

strictly. If a multiplier has a prime factor at least `2a`, no edge
multiplier can remove it and no source multiplier contains it. Induction
on this positive first coordinate makes every such coefficient zero.
This applies to all states, not just the initial state.

It follows that

\[
 \boxed{\sum_{d\ge1}C(ad,bd)X(d)
 \text{ is a rational formal series in the primes }\ell<2a.}
\]

The identity is formal; no analytic convergence is asserted. The
restriction `b!=0` matters: the central ray `C(ad,0)=1` has a different,
infinite-prime generating series. The hypotheses `0<b<a` and
`gcd(a,b)=1` are retained throughout this review.

## 6. A complete non-dyadic worked consequence

For `a=3`, the states are `(1,0)` and `(3,±1),(3,±2)`. Put
`x=x_2`, `y=x_5`, and denote the last four series by `A_+,A_-,E_+,E_-`.
The transition equations are

\[
\begin{aligned}
 (1+x²)A_++xA_-+xE_+&=s_{3,1},\\
 xA_++(1+x²)A_-+xE_-&=s_{3,-1},\\
 E_+&=s_{3,2}-yA_+,\\
 E_-&=s_{3,-2}-yA_-.
\end{aligned}
\]

The initial series is `−A_+−A_-`. For `b=1`, the source tuple is
`(1,0,x,0)`; for `b=2`, it is `(0,0,1,0)`. Summing the first two
state equations and substituting the last two proves the exact identities

\[
\boxed{
 \sum_{d\ge1}C(3d,d)X(d)
 =\frac{x²-1}{1+x+x²-xy},
 \qquad
 \sum_{d\ge1}C(3d,2d)X(d)
 =\frac{x}{1+x+x²-xy}.
}
\]

In particular these two rays have support only at multipliers made from
primes two and five; the possible alphabet prime three drops out.
These formulas are derived from the general exact equations, rather
than fitted to the finite tests.

## 7. Independent fixed verification

`verify_general_state_system.py` imports none of the author's kernel or
state code. It builds its kernel directly by divisor enumeration of
`gcd(A,|B−epsilon|)`. It then checks every state and every multiplier
`1<=y<=128` for `a=3,5,6`, using every reduced `b` in each case.

The exact tests cover:

- 8,704 full state coefficient identities;
- 2,720 original quotient/sign pairs, checking the two-way bijection
  with exact multiplicity;
- ineligible parent multipliers, both edge signs, even multiplier
  factors, and every source boundary.

All checks passed. The recorded results are in
`general_state_review_checks.json`. They verify the implementation at
the stated parameters; the unrestricted finite-state theorem rests on
the proof above. This review ran no original-conjecture interval scan.
