# An affine-path lift and the failure of a real-variable descent

Date: 2026-12-01. **A277439 remains unsolved.**

This pass preserves both neighboring proper-divisor sets in a rational
function lift. It proves an exact, unrestricted formula for two protected
root multiplicities after all descendant cancellations. It does not prove
that the original rational value is nonunit. An explicit H2 example shows
why formal nonconstancy and a real-variable argument are insufficient.

No consecutive verification bound was extended. The only prototype
calculation below uses graphs with original root index at most 100.

## 1. Preserve the complete affine edge data

For `n>=2`, define a rational function recursively by

\[
\mathcal C_n(t)=
\frac{n+t}{
\displaystyle\prod_{m=n-1,n+1}
\prod_{\substack{d\mid m\\1<d<m}}
\mathcal C_d(t/q)},\qquad q=m/d.
\]

Every child index is smaller than `n`. Both branches and all multiplicities
are retained. Define

\[
\mathcal H_n(t)=\frac{n+t}{\mathcal C_n(t)}.
\]

Then `C_n(0)=c(n)` and `H_n(0)=S(n)=D(n-1)D(n+1)` for the canonical
recurrence. All these rational functions are positive and finite for
`t>=0`, by induction. The construction freezes the original dependency
graph; it does not silently replace that graph with the divisor graph of
the shifted root.

For a path of length `l`, write each edge as

\[
n_{i-1}=q_i n_i+\epsilon_i,
\qquad q_i\ge2,\quad\epsilon_i\in\{-1,1\}.
\]

Let `Q` be the product of its quotients and `m>=2` its terminal index. Then

\[
n=Qm+B,\qquad |B|\le Q-1.
\]

The terminal source in the lifted recurrence is

\[
m+t/Q=(t+Qm)/Q=(t+n-B)/Q.
\]

It appears in `H_n` with exponent `(-1)^(l-1)` for nonempty paths.
Consequently every nonconstant factor of `H_n` is a linear factor `t+A`
with integer `A=Qm>0`, multiplied by a positive rational constant. In fact

\[
\frac{2(n+1)}3\le A\le2(n-1).
\]

This follows from `m>=2` and `|B|<=Q-1`. Thus all its zeros and poles are
negative real numbers. This property by itself does not prevent its value
from being 1 at a positive argument.

## 2. Exact protected multiplicities at the two first offsets

Let `h(A)` denote the exponent of `t+A` in `H_n(t)` when `A=n-1` or
`A=n+1`. Write

\[
A=2^r u,\qquad u\text{ odd}.
\]

Then the complete exponent, including all descendant cancellations, is

\[
h(A)=
\begin{cases}
\lfloor r/2\rfloor,&u=1,\\[2mm]
(\lfloor r/2\rfloor+1)\tau(u)
 -2\mathbf1_{r\text{ even}},&u>1.
\end{cases}
\]

In particular, `h(A)>=0`, and it is positive exactly when `A` is
composite. If at least one neighboring integer is composite, the affine
denominator function is therefore nonconstant. This is a formal
nonconstancy theorem for every non-twin root, not a theorem that its value
at zero is nonunit.

### Proof

The factor `t+n-1` corresponds to paths with offset `B=1`. A nonempty
path can never have offset zero: its offset is congruent to its first
sign `+1` or `-1` modulo its first quotient, which is at least two.

If a path with offset 1 starts with sign `+1`, its remaining offset is
zero, so the path stops after that edge. If it starts with sign `-1`,
then its first quotient must be 2 and its remaining offset is again 1.
Therefore every such path has the unique form

- `j>=0` edges of quotient 2 and sign `-1`;
- one final edge of arbitrary quotient `q>=2` and sign `+1`.

Its total quotient is `2^j q`, and its terminal index is
`A/(2^j q)>=2`. Conversely each such factorization of `A` reconstructs
a valid canonical path: reversing a step `x -> qx +/-1` from `x>=2`
strictly increases the index and makes `x` a proper divisor of the
appropriate neighbor. No extra divisibility assumption is required.

Put

\[
\theta(a)=\#\{q:q\mid a,\ 1<q<a\}
          =\tau(a)-2+\mathbf1_{a=1}.
\]

The path signs give the exact finite sum

\[
h(A)=\sum_{j=0}^r(-1)^j\theta(A/2^j).
\]

When `u>1`, substitute
`tau(A/2^j)=(r-j+1)tau(u)` and evaluate the two alternating sums. When
`u=1`, the last summand's `a=1` correction gives `floor(r/2)`.
Reflecting every edge sign gives the identical formula for offset `-1`,
which is the factor `t+n+1`.

This proof uses all the affine paths from both branches, including paths
that begin in the opposite branch and cancel some direct contributions.
An independent mathematical review confirmed the path classification,
the alternating sum, the `A=1` and pure-power-of-two boundary cases, and
the equivalence between positive multiplicity and compositeness.

## 3. A precise failed lemma, already in H2

The following tempting strengthening is false:

> A non-twin H2 dependency graph, kept intact under the affine lift, cannot
> have denominator value 1 at a nonnegative real shift.

At `n=28`, the neighbors are `27=3^3` and the prime 29. This is H2 because
`3^2<29`. Direct substitution in the affine recurrence gives

\[
\mathcal H_{28}(t)=
\frac{40(t+27)^2(t+36)}{(t+24)(t+30)^2(t+48)}.
\]

The protected multiplicity at `t=-27` is two, precisely as the formula
above predicts. Nevertheless,

\[
\mathcal H_{28}(0)=\frac{81}{80}>1,
\qquad
\mathcal H_{28}(1)=\frac{4736}{4805}<1.
\]

The equation `H_28(t)=1` is exactly

\[
t^4+92t^3+2772t^2+27000t-12960=0.
\]

This polynomial is strictly increasing on the nonnegative real axis,
is negative at zero, and is positive at one. Hence it has a unique root
`alpha` in `(0,1)`, and `H_28(alpha)=1`. Since the polynomial is monic
with integer coefficients, a rational root would be an integer; this
particular positive unit shift is irrational.

This is not a counterexample to A277439. The original value is at shift
zero, where `S(28)=81/80`. It shows that the preserved affine graph,
negative-real zeros and poles, and the two protected root multiplicities
do not support the proposed real-variable nonunit argument.

A second example at `n=14` has

\[
\mathcal H_{14}(t)=
\frac{18(t+15)^2(t+24)}{(t+20)(t+12)(t+18)^2},
\]

and a unit crossing between shifts three and four. The H2 example above
is the relevant stronger obstruction.

## 4. A bounded exact attempt at structural candidates

`affine_path_probe.py` constructs each rational function as
`K*product(t+A)^e_A`, collecting all equal linear factors exactly with
Python rational arithmetic. A separate direct recursive evaluator checks
the four displayed prototype functions at four shifts each. The protected
multiplicity formula was checked at both first offsets for every
`2<=n<=100`, giving 198 comparisons.

For the nontrivial frozen graphs with `3<=n<=100`, the script constructs
the exact integer polynomial for `H_n(t)=1` and extracts its rational
roots with SymPy. All 90 nontrivial prototypes fell below the specified
degree cap of 60. There were no positive rational unit shifts. This is a
small exact prototype calculation, not evidence of an unrestricted
rational-root theorem and not a larger verification of A277439.

Had an integer shift been found, an original-recurrence counterexample
would still require every shifted path node to be integral and every
shifted proper-divisor set to match the frozen graph. The affine identity
preserves its original edges; it does not forbid new divisor edges.
No candidate reached that stage.

To reproduce the saved exact results from the repository root:

```sh
python research/oeis-2026-12-01/a277439/affine_descent_track/affine_path_probe.py
```

Results are in `affine_path_probe_results.json`. The required new step
remains an arithmetic restriction at the original specialization `t=0`;
the formal root multiplicity theorem does not supply it. No full proof,
counterexample, or minimal-counterexample descent is claimed.
