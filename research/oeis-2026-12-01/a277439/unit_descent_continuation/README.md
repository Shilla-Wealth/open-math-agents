# All-band residue grouping and failures of maximum-level inheritance

Date: 1 December 2026. Continued from the checked nine-module checkpoint.
**A277439 remains unsolved.** This track obtains an exact negative
zero-residue contribution across arbitrarily many coefficient bands and
prime-power sources. It also gives two actual H2 counterexamples to
extending the maximum-child obstruction below the root square threshold.
The remaining correction is explicit but does not give a smaller unit
root. No new Lean theorem is claimed.

Throughout, use the canonical recurrence

\[
c(n)=\frac{n}{D(n-1)D(n+1)},\qquad
D(m)=\prod_{1<d<m,\ d\mid m}c(d),\qquad e_p(d)=v_p(c(d)).
\]

For an even root, its denominator children are distinct odd indices.
Write its maximum as `M`, the owning neighbor as `m=qM`, and the other
neighbor as `R=m+2epsilon`, `epsilon=+/-1`. Maximality makes `q` an odd
prime. Every cofactor in the opposite branch is at least `q+2`.

## 1. The proposed extension fails even with a prime opposite neighbor

The reviewed root-square theorem proves a negative coordinate if an
odd prime `p` divides `M-1` or `M+1` and `p^2>=n+1`. The tempting
extension replaces that bound by the weaker `p^2>=M+1`, while retaining
`p>q+2`. Neither negativity nor bare nonvanishing survives that change.

### Complete cancellation at an actual H2 root

Take

\[
n=25440,\quad n-1=25439\text{ prime},\quad
n+1=13\cdot19\cdot103=25441.
\]

All three factors of the composite neighbor have square below 25441.
Its full child set and maximum are

\[
A_n=\{13,19,103,247,1339,1957\},\qquad M=1957=19\cdot103.
\]

Use `p=89` and `q=13`. Then

\[
M=22\cdot89-1,\qquad
M+1<89^2=7921<n+1,\qquad89>13+2.
\]

The complete 89-coordinate table is

| Child `d` | 13 | 19 | 103 | 247 | 1339 | 1957 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `e_89(d)` | 0 | 0 | 0 | 0 | 2 | -2 |

Thus

\[
\boxed{e_{89}(M)=-2,\qquad v_{89}(S(25440))=0.}
\]

The direct proper divisors of `M` are 19 and 103, both with zero
89-coordinate as the divisor-closure theorem predicts. The repair
comes from the additional child `1339=13*103`, not from a proper divisor
of `M` or from the opposite branch.

This is not an original counterexample: literal canonical arithmetic gives
`v_2(S(25440))=-116`. The full positive rational product is saved in
`all_band_checks.json`; its numerator and denominator have 164 and 375
bits respectively.

### A strict sign reversal at another actual H2 root

Take

\[
n=18258,\quad n-1=18257\text{ prime},\quad
n+1=19\cdot31^2=18259.
\]

Here `M=961=31^2`, `q=19`, and `p=37` satisfy

\[
M=26\cdot37-1,\qquad M+1<37^2<n+1,\qquad37>19+2.
\]

The full child set is `{19,31,589,961}`. Its 37-coordinates are
`0,0,3,-2`, respectively. Consequently

\[
\boxed{e_{37}(M)=-2,\qquad v_{37}(S(18258))=1.}
\]

Again, the opposite neighbor is prime and all own-prime squares satisfy
H2. The sign reversal already occurs within the single principal
proper-divisor ideal. Its 2-coordinate is -166, so it is nonunit.

These examples refute only the stated weaker inheritance claims. They
do not refute a step conditional on a genuine unit equality at every
prime simultaneously.

## 2. The cancellations involve only the first prime-power source

The complete nonzero global kernel terms are particularly short:

| Root, prime | All nonzero terms in `v_p(c(n))` | Sum |
| --- | --- | ---: |
| `25440,89` | `C(285,75)=-2`, `C(286,-14)=2` | 0 |
| `18258,37` | `C(494,-20)=2`, `C(496,-94)=-3` | -1 |

The exact global formula retains every eligible coefficient and every
prime-power source. In these two cases there are no higher-power
contributions; in fact no higher-power band is eligible. The first case
cancels an even central coefficient with its neighboring odd coefficient.
The second case is an even-coefficient sign reversal. Consequently a
repair directed only at higher prime-power sources would not address
these failures.

The four nonzero root coefficients reduce to small child coefficients:

\[
\begin{aligned}
C(285,75)&=-C(15,4)=-2,\\
C(286,-14)&=-C(22,-1)=2,\\
C(494,-20)&=-C(26,-1)=2,\\
C(496,-94)&=-C(16,-3)=-3.
\end{aligned}
\]

Each displayed equality has a single nonempty gcd branch. The small
values follow directly from the centered-kernel recurrence. All other
eligible coefficients are independently evaluated as zero by the exact
verifier, rather than silently discarded.

The cancellation example also meets the smooth-coefficient hypotheses
of the structural kernel calculation in `max_band_rigidity_track`:
`a=22` is `q=13`-smooth and `gcd(a,-1)=1`. It fails the required
large-prime/alias bounds. Thus those bounds cannot simply be removed
while keeping the central coefficient nonzero.

### The exact wrap that source closure no longer forbids

The smaller child in the first example has the two source paths

\[
1339\longrightarrow446\longrightarrow89,
\qquad
1339\longrightarrow268\longrightarrow89.
\]

Their quotient sequences are `(3,5)` and `(5,3)`, and both give
`1339=15*89+4`. They contribute positively. Multiplying by the actual
cofactor 19 gives

\[
25441=285\cdot89+76,
\qquad76=-13+89.
\]

The cofactor 19 is greater than the original residue magnitude 13,
but the residue has wrapped once modulo 89. The root-square closure
proof excludes such a wrapped representative by its size bound. The
maximum-square condition does not.

In the reversal example the corresponding relation is

\[
18259=496\cdot37-93,
\qquad-93=-19-2\cdot37.
\]

Here the correcting term has wrapped twice.

## 3. Collapse every prime-power source before grouping the actual cofactors

Let `C(A,b)` be the existing centered kernel, understood to be zero
outside `|b|<A`. For an odd prime `p`, define

\[
\boxed{K_p(A,b)=\sum_{j=0}^{v_p(A)} C(A/p^j,b),\qquad A\ge1.}
\]

This absorbs every prime-power source into the coefficient of `p`.
The checked global valuation identity immediately gives the exact finite
reindexing

\[
\boxed{e_p(d)=\sum_{A\ge1}K_p(A,d-Ap).}                 \tag{1}
\]

To see the reindexing explicitly, a term with source `p^(j+1)` and
coefficient `a` is assigned `A=a*p^j`. Its offset remains `d-Ap`.
Conversely each divisor power `p^j|A` reconstructs exactly that term.
A nonzero term requires `A(p-1)<d<A(p+1)`, so the sum is finite.
No square threshold, fixed-band cutoff, or first-source-only assumption
is used in (1).

Assume now

\[
M=ap+s,\quad a\text{ even},\quad s\in\{-1,1\},
\quad p>q+2.
\]

Put `A0=qa`, and for the two root neighbors put

\[
R_0=m=A_0p+sq,\qquad
R_1=R=A_0p+sq+2\epsilon.
\]

For a child with cofactor `k`, group (1) by the integer wrap `t`
defined by `kA=A0-t`. The exact contribution at wrap `t` from a branch
`R_i=A0*p+r_i` is

\[
\boxed{
W_i(t)=
\sum_{\substack{k\mid\gcd(R_i,A_0-t)\\ k>1}}
K_p\!\left(\frac{A_0-t}{k},\frac{r_i+tp}{k}\right).
}                                                        \tag{2}
\]

Only positive `A0-t` need be included. For every nonzero summand the
cofactor is proper automatically, because strict support gives
`A0-t<R_i/(p-1)<R_i`. Thus the associated child is greater than one.
Equation (2) retains both complete neighboring ideals and every
prime-power source.

The full coordinate is

\[
\boxed{v_p(S(n))=\sum_{t\in\mathbb Z}(W_0(t)+W_1(t)).} \tag{3}
\]

For branch `i`, the only possibly nonzero wraps satisfy the explicit
open interval

\[
-\frac{A_0+r_i}{p-1}<t<\frac{A_0-r_i}{p+1}.             \tag{4}
\]

This is obtained by substituting `A0-t` into the strict source-
`p` band for `R_i`. Equations (1)-(4) are an exact all-band grouping,
not a new claim that the wrapped terms have a common sign.

## 4. The complete zero-wrap contribution is strictly negative

The actual maximum controls `t=0` in (2) without any size bound on
`M`, `n`, or the number of eligible bands.

In the owning branch,

\[
\gcd(m,A_0)=\gcd(qa p+sq,qa)=q.
\]

Since `q` is prime, its unique cofactor greater than one is `q`.
Therefore

\[
W_0(0)=K_p(a,s).
\]

Every opposite-branch cofactor is at least `q+2`. It must also divide
`sq+2epsilon`. If `epsilon=-s`, the absolute residue is `q-2`, so
there is no zero-wrap term. If `epsilon=s`, the sole possible cofactor
is `q+2`; when present it gives offset `s`. Hence

\[
\boxed{
W_0(0)+W_1(0)
=K_p(a,s)
 +{\bf1}_{\epsilon=s,\ q+2\mid a}
 K_p\!\left(\frac{qa}{q+2},s\right).
}                                                        \tag{5}
\]

The divisibility indicator is equivalent to `q+2|R`, because
`p>q+2` and `gcd(q,q+2)=1`. Under actual maximality it also ensures
the displayed cofactor corresponds to a genuine child.

Every term on the right of (5) is strictly negative. There is an exact
closed form including all prime powers. Write

\[
a=2^v p^e w,\qquad v\ge1,\quad w\text{ odd},\quad p\nmid w.
\]

The reviewed offset-one formula and the divisor count of prime powers
give

\[
\boxed{
K_p(a,\pm1)
=(e+1){\bf1}_{v\text{ even}}
-\left(\left\lfloor\frac v2\right\rfloor+1\right)
 \tau(w)\frac{(e+1)(e+2)}2<0.
}                                                        \tag{6}
\]

Indeed `v_2(a/p^j)=v`, and
`tau(p^(e-j)w)=(e-j+1)tau(w)`. Summing the known formula for
`C(a/p^j,+/-1)` proves the equality. If `v` is odd, the first term
vanishes. If `v` is even, then `v>=2` and the coefficient in parentheses
is at least two, making the difference strictly negative.

Thus the protected negative zero-wrap sector is valid for an unbounded
number of coefficient bands and prime-power sources. The difficulty
lies entirely in the nonzero wraps.

## 5. The exact consequence of a unit hypothesis—and its limit

Define the positive integer `B` as minus the right side of (5), and
define the full wrapped correction by

\[
W=\sum_{t\ne0}(W_0(t)+W_1(t)).
\]

Equations (3)-(6) give

\[
\boxed{v_p(S(n))=W-B,\qquad S(n)=1\Longrightarrow W=B>0.} \tag{7}
\]

The two exact failures show that `W=B` and `W>B` are both realizable
at actual H2 roots with a prime opposite neighbor:

| Root, prime | `B` | `W` | Full coordinate |
| --- | ---: | ---: | ---: |
| `25440,89` | 2 | 2 | 0 |
| `18258,37` | 2 | 3 | 1 |

The equality in the first row is only a **single-coordinate** equality.
The product is not a unit. A global argument would need simultaneous
constraints on (7) at different primes, or a transformation preserving
the complete unit equality. None was obtained here.

When `M<p^2`, the top offset-one coordinate is its sole nonzero central
term, so these examples describe a genuine repair by smaller children.
This does not require a singleton strict alias interval: at
`M=(p-1)p+1`, the adjacent eligible coefficient `A=p` vanishes by the
odd support bound.
Without that bound, the wrapped correction can also contain other
aliases of the maximum itself. In either case (7) is not an induction:
it is an additive integer balance, and its positive side is not proved
to be a denominator product at a smaller actual root.

The accompanying `ORDER_CONE_ATTEMPT.md` records a failed simple
lexicographic interpretation of the new divisor-monotone finite dual.
The finite dual may contain useful structure, but its validity at one
cutoff does not provide a uniform version of (7).

## 6. Exact verification

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/unit_descent_continuation/verify_all_band.py
```

The fixed cases are the two H2 failures, the previously established
two-child boundary example `934,31`, and the three small cases
`728,11`, `1466,7`, and `590,7` chosen to exercise higher prime-power
sources and the opposite zero-wrap term. The verifier reconstructs
literal canonical fractions, exact scalar valuations, every kernel
alias, the collapsed kernel, and the complete cofactor/wrap grouping.
It checks the closed form independently and saves full fractions and
all nonzero components. No original-conjecture interval or new maximal
search bound is claimed.
