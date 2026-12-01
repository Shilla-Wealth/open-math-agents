# Further attempts on the remaining H2 cases

Date: 2026-12-01.

**Updated status:** the verified H1 proof in `LargePrime.lean` is unchanged.
The universal **lower-strip identity** in Section 1 and its noncentral
obstruction are now proved in `ValuationKernel.lean`, independently compiled,
and audited with only the standard Lean axioms. The odd-coefficient sign
and noncancellation results are proved separately in `KernelParity.lean`.
The endpoint recurrence and bounds, the prime-square valuation formula,
and the prime-cube-neighbor obstruction are now formalized in the separately
checked `PrimeSquareValuation.lean`. The upper-strip identity, further
endpoint closed forms, and remaining prime-power arguments below retain
their written mathematical status; not all have been formalized in Lean. None of these results
proves the complete remaining H2 proposition or supplies a counterexample
to the original conjecture.

Write

\[
e_p(n)=v_p(c(n)),\qquad
D(m)=\prod_{\substack{d\mid m\\1<d<m}}c(d).
\]

Then `c(n)=n/[D(n-1)D(n+1)]`. The support theorem already checked in Lean says that `e_p(d) != 0` implies an integer `b>0` with

\[
b(p-1)<d<b(p+1).
\]

## 1. A universal valuation strip

Let `p` be prime, and let `a,t` be positive integers satisfying

\[
1\le t<p,\qquad 2a\le p+t+1.
\]

Set

\[
n=a(p-1)+t.
\]

There is an integer-valued kernel `E(a,t)`, independent of `p`, for which

\[
e_p(n)=E(a,t).
\]

It is defined recursively in the first argument by

\[
E(a,t)=\mathbf1_{a=t}
-\sum_{\substack{q\mid a,\ q\mid t+1\\q\ge2}}
 E\left(a/q,(t+1)/q\right)
-\sum_{\substack{q\mid a,\ q\mid t-1\\q\ge2,\ t>1}}
 E\left(a/q,(t-1)/q\right).
\]

The second sum is absent at `t=1`. This is a finite recursion because every first argument on the right is smaller than `a`. One can also define `E(a,t)=0` for `t<=0` without affecting these formulas.

### Why the coefficient is forced

Suppose a denominator child `d` contributes, and write its edge as `n=q d +/-1`, where `q>=2`. Choose its support coefficient `b`, and put `A=qb`. The integer support bounds give the stronger inequalities

\[
n\ge A(p-1)+q-1,\qquad
n\le A(p+1)-q+1.
\]

If `A>=a+1`, the first inequality gives `t>=p`, contrary to `t<p`. If `A<=a-1`, the second gives

\[
t\le2a-p-2\le t-1,
\]

a contradiction. Hence **every contributing child has `qb=a`**.

For the `n+1` branch this implies `q|(t+1)` and

\[
d=(a/q)(p-1)+(t+1)/q.
\]

The `n-1` branch similarly has `q|(t-1)` and the corresponding minus expression. When `t=1`, its candidate offset is zero, lying on the excluded support endpoint, so the entire branch contributes zero.

Conversely each displayed divisor with a positive new offset produces a legitimate smaller child. The new parameters still satisfy the strip hypotheses: the new offset is positive and less than `p`, and multiplying its required inequality by `q` reduces it to the original inequality plus a nonnegative term. Thus induction applies.

The hypotheses imply `a<=p`, `n<p^2`, and `-p<t-a<p`. Consequently `p|n` precisely when `a=t`; then `a<p` and `v_p(n)=1`. This establishes the source term `1_{a=t}` and completes the recurrence proof.

### Upper strip

The same kernel describes

\[
n=a(p+1)-t>0
\]

under

\[
1\le t\le p+1,\qquad 2a\le p+t-1.
\]

The proof is the reflected version of the preceding argument. If `A<=a-1`, the upper support bound forces `t>=p+2`. If `A>=a+1`, the lower bound forces `2a>=p+t`, contradicting the stated hypothesis. Again `A=a`, and the two divisor sums exchange roles.

### Centered coordinates and polynomial form

Put `b=t-a` and `F(a,b)=E(a,a+b)`. Then `n=ap+b`, and

\[
F(a,b)=\mathbf1_{b=0}
-\sum_{\substack{q\mid a,\ q\mid b+1\\q\ge2}}F(a/q,(b+1)/q)
-\sum_{\substack{q\mid a,\ q\mid b-1\\q\ge2}}F(a/q,(b-1)/q),
\]

with the zero-valued outside-support terms omitted. This is the kernel independently identified during the sparse large-prime witness search. The lower-strip conditions in these coordinates are

\[
a+b>0,\qquad a+b<p,\qquad a-b\le p+1.
\]

For a finite polynomial

\[
P_a(x)=\sum_{t\ge1}E(a,t)x^t,
\]

the recursion becomes

\[
P_a(x)=x^a-(x+x^{-1})\sum_{\substack{q\mid a\\q\ge2}}P_{a/q}(x^q).
\]

Its support is in `1<=t<=2a-1`, and its coefficients are symmetric under `t -> 2a-t`. The centered coefficient is always 1. This is a local kernel indexed by `a`, distinct from a generating function for all `n` at one fixed prime.

## 2. Exact endpoint and small-offset families

At the lower endpoint `t=1`, the only possible divisor is `q=2`. Therefore

\[
E(a,1)=
\begin{cases}
(-1)^r,&a=2^r,\\
0,&\text{otherwise}.
\end{cases}
\]

Thus, whenever `1<=a<=(p+2)/2`,

\[
v_p\bigl(c(a(p-1)+1)\bigr)
=\begin{cases}(-1)^r,&a=2^r,\\0,&\text{otherwise}.\end{cases}
\]

The upper-endpoint analogue is valid for `2a<=p`:

\[
v_p\bigl(c(a(p+1)-1)\bigr)=E(a,1).
\]

The bounds matter. For example `p=5,a=3` is outside the upper-endpoint range; `c(17)=85/2592` has 5-adic valuation 1, whereas the unrestricted endpoint rule would incorrectly predict zero. For the lower endpoint, `p=3,a=3,n=7` is outside its range and has valuation -1 although 3 is not a power of two.

For the next offset,

\[
E(a,2)=\mathbf1_{a=2}-\mathbf1_{3\mid a}E(a/3,1).
\]

Therefore the only nonzero cases are `a=2`, with value 1, and `a=3*2^r`, with value `(-1)^(r+1)`. The lower-strip hypotheses here are `p>2` and `p>=2a-3`; the upper-strip hypotheses are `p>=2a-1`.

For noncentral parameters (`a != t`), a nonzero kernel value differs from `v_p(n)=0` and excludes equality. The central cases such as `a=t=1` or `a=t=2` are not obstructions: their value 1 merely matches the valuation of the index. Certain noncentral parameters give witnesses at primes dividing neither immediate neighbor and therefore add cases beyond H1. Some exact examples from the recurrence vectors are:

| n | p | Representation | e_p(n) |
| --- | --- | --- | --- |
| 49 | 13 | `4*(13-1)+1` | 1 |
| 62 | 11 | `6*(11-1)+2` | 1 |
| 74 | 13 | `6*(13-1)+2` | 1 |
| 161 | 41 | `4*(41-1)+1` | 1 |
| 209 | 53 | `4*(53-1)+1` | 1 |
| 242 | 41 | `6*(41-1)+2` | 1 |
| 314 | 53 | `6*(53-1)+2` | 1 |

Each example satisfies the residual H2 smooth-neighbor condition, and none of these witness primes divides `n`. Thus each nonzero valuation excludes `c(n)=n`.

The already computed full valuation vectors through 50,000 give the following supplementary checks:

- Every lower-strip case for prime `2<=p<=101`: **56,411 cases**, zero discrepancies.
- Every positive-index upper-strip case in the same prime range: **57,546 cases**, zero discrepancies.
- Lower endpoints in that prime range: **594 cases**, zero discrepancies.

These checks used the displayed recursive kernel, not the closed endpoint formulas as a substitute for the recurrence values.

## 3. An obstruction at prime squares, and a family at prime cubes

The following deduction goes beyond a fixed `n/p^2` strip when used at a neighboring cube.

For every prime `p`,

\[
e_p(p^2)=
\begin{cases}
2+(-1)^r,&p+1=2^r,\\
2,&\text{otherwise}.
\end{cases}
\]

### Proof

Expand the valuation recurrence over its finite signed divisor paths. A nonempty path from `p^2` to a terminal multiple `jp` has

\[
p^2=Qjp+B,\qquad 0<|B|\le Q-1.
\]

Every terminal index on a nonempty path is below `p^2`, so its source valuation is 1. The lower bound `p^2>=Q(p-1)+1` gives `Q<=p+1`. Since `B` is a nonzero multiple of `p`, necessarily `B=+p` or `B=-p`.

The positive choice gives `Qj=p-1`, contradicting `p<=Q-1`. The negative choice gives `Qj=p+1` and `Q>=p+1`, hence `Q=p+1,j=1`, and the offset is exactly `B=-(Q-1)`.

Equality in the mixed-radix offset bound forces every multiplier to be 2 and every sign to be -1. Such a path exists precisely when `p+1=2^r`; it is unique and contributes `(-1)^r`. The length-zero source contributes `v_p(p^2)=2`. This proves the formula, including `p=2`.

### Prime-cube neighbor corollary

Suppose `n>2`, one of `n-1,n+1` equals `p^3`, and the other is prime. Then

\[
D(p^3)=c(p)c(p^2),
\]

and the prime neighbor contributes 1 to the denominator product. Hence

\[
v_p(c(n))=-\bigl(1+e_p(p^2)\bigr)
\in\{-2,-3,-4\}<0,
\]

while `p` does not divide `n`. Therefore **`c(n) != n`** for this entire family.

This covers the residual example `n=50652`, whose neighbors are the prime 50651 and `37^3=50653`: the denominator has 37-adic valuation 3. The corresponding prime-square-neighbor/other-prime family is even simpler because `D(p^2)=c(p)` has p-adic valuation 1.

The prime-square valuation formula was checked against all **48 primes with `p^2<=50000`**, with no discrepancies.

## 4. Why these deductions do not yet close H2

The full vectors through 50,000 contain **5,679 non-twin H2 indices** after applying the original H1 condition. Of these, 5,647 have an obstruction at some external prime `p` satisfying `p^2>=n+1`; **32 do not**. The small-offset families above (`t=1,2`, either endpoint) cover 1,336 of those H2 indices. This is finite evidence about coverage, not a proof that any fixed strip family covers all remaining indices.

The first cases with no such large-prime obstruction are

```text
10, 26, 28, 199, 276, 384, 458, 460, 540, 968, 970,
2400, 3516, 4200, 4902, 4920, 5688, 6480, 6720, 8040,
10090, 14640, 15318, 16548, 16812, 19572, 25182, 28032,
28560, 31488, 37182, 42438.
```

The prime-square/prime-cube corollaries address some of these without requiring a large external prime. They do not address all of them.

Several potential global descent shortcuts fail:

1. **The neighboring prime need not remain an obstruction for higher prime powers.** At `n=2400`, the composite neighbor is `7^4` and the other neighbor, 2399, is prime. But

   \[
   e_7(7)=1,\quad e_7(49)=1,\quad e_7(343)=-2,
   \]

   so the total 7-adic denominator contribution is zero. The exact value instead has negative valuations at primes 13, 17, and 23:

   \[
   c(2400)=\frac{2^{42}3^{13}19^3 43^2}{13^2 17^3 23}.
   \]

2. **Prime-power valuations are not monotone or always positive.** Besides `e_7(343)=-2`, the exact recurrence gives `e_11(1331)=-5` and `e_3(6561)=-16`. The bounded prime-square formula must not be extrapolated to arbitrary powers.

3. **A unit product of smaller recurrence terms need not contain a smaller fixed point.** There is an exact relation

   \[
   c(13)c(16)c(24)c(25)=1,
   \]

   using

   \[
   c(13)=13/42,\quad c(16)=64/5,\quad c(24)=144/5,\quad c(25)=175/19968.
   \]

   None of these four terms equals its index. A successful descent must preserve the very special union of the two neighboring divisor sets; it cannot rely only on a positive product equalling 1. The separate `theory/structural_probes.json` also records a divisor-closed unit relation, so divisor-closedness alone does not repair the argument.

4. **A negative valuation at a prime dividing a neighbor is not guaranteed.** The example `n=2400` has zero valuation at both neighboring primes 7 and 2399. Any global witness rule must permit primes introduced deeper in the recurrence.

The finite data also show that every non-twin term through 50,000 has a denominator prime not dividing its index. This stronger integrality pattern is unproved; it supplies no valid descent argument by itself.

As an independent check on the explicit failed-descent examples, a fresh direct Python `Fraction` implementation of both proper-divisor products reproduced all terms through 2,400 and verified the four-term unit relation and the displayed exact value of `c(2400)`. The primality of 50651 and the equality `37^3=50653` were also checked exactly.

## 5. Current global bottleneck

The support theorem rigorously certifies the absence of many branches, and the universal kernel compresses numerous surviving branches into small divisor computations. It does not establish that every non-twin index has a nonzero coefficient at some prime. The missing global statement is precisely a noncancellation theorem for the union of the two neighboring divisor trees, including instances where all relevant primes are small relative to the root.

No equality-to-smaller-equality descent preserving that structure has been established here. A claim of the full conjecture would therefore be premature.
