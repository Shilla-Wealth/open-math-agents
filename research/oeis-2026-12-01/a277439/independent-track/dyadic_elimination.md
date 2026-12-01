# Eliminating quotient-2 paths

Date: 2026-12-01. This is an exact internal reformulation of the canonical recurrence, not a nonvanishing theorem or a solution of A277439. No Lean verification is claimed here.

## 1. Operators and an exact composition identity

Let `f` be any function on the nonnegative integers, with `f(0)=f(1)=0`. Define

\[
(B_q f)(n)=
\sum_{\substack{\varepsilon=\pm1\\q\mid n-\varepsilon\\(n-\varepsilon)/q\ge2}}
f((n-\varepsilon)/q),\qquad q\ge2,
\]

and

\[
(A_q f)(n)=
\sum_{\substack{\varepsilon=\pm1\\2q\mid n-3\varepsilon\\(n-3\varepsilon)/(2q)\ge2}}
f((n-3\varepsilon)/(2q)),\qquad q\ge2.
\]

The conditions on the quotient are explicit, including when `n−3` is nonpositive. Sums preserve separate branch multiplicities.

For every `q≥2`,

\[
\boxed{B_2 B_q=B_{2q}+A_q.}
\]

A path on the left has

\[
n=2(qd+\varepsilon_2)+\varepsilon_1
=2qd+2\varepsilon_2+\varepsilon_1.
\]

Its four sign choices give the four offsets `−3,−1,1,3`, each once. The offsets `±1` are exactly the terms in `B_{2q}`, and the offsets `±3` are exactly the terms in `A_q`.

Conversely, reconstructing from any displayed right-side terminal `d≥2` gives the intermediate `qd+ε₂≥3`, so neither the intermediate nor the terminal is an excluded index. The backward steps strictly increase the index. Thus this algebraic pairing retains precisely the canonical proper-divisor edges and has no boundary correction.

## 2. The transformed valuation recurrence

Put

\[
e_p(n)=v_p(c(n)),\qquad w_p(n)=v_p(n),\qquad n\ge1,
\]

and extend both functions by 0 at index 0. Set

\[
B=\sum_{q\ge2}B_q,\quad
B_{\rm odd}=\sum_{\substack{q\ge3\\q\text{ odd}}}B_q,
\quad A=\sum_{q\ge2}A_q.
\]

These sums are coefficientwise finite. The canonical recurrence is `e_p=w_p−B e_p`. Summing the composition identity gives

\[
\sum_{q\ge2}B_{2q}e_p=B_2B e_p-Ae_p
=B_2(w_p-e_p)-Ae_p.
\]

Substituting this for the even quotients at least 4 cancels the original `B₂e_p` term and yields

\[
\boxed{
e_p=w_p-B_2w_p-B_{\rm odd}e_p+Ae_p.
}
\]

The new recurrence remains triangular. An `A_q` child `d≥2` has parent `n=2qd±3≥4d−3>d`; odd-quotient children have the original strict decrease.

At **even** indices, both `B₂w_p` and `Ae_p` vanish by parity. The transformed equation therefore agrees with the original odd-quotient equation and supplies no new even-index reduction by itself.

## 3. Explicit new sources at primes 2 and 3

For odd `n≥3`,

\[
g_p(n):=w_p(n)-(B_2w_p)(n)
=v_p(n)-v_p((n-1)/2)-v_p((n+1)/2).
\]

Thus

\[
g_2(n)=2-v_2(n^2-1)<0,
\]

and

\[
g_3(n)=v_3(n)-v_3(n^2-1).
\]

The three-adic source is positive when `3∣n`, and negative when `3∤n`. At even indices the source is simply `w_p(n)`.

The source signs are not signs of the final valuations. For example, at `n=35,p=2`, the transformed terms are

\[
g_2(35)=-1,\quad
(B_{\rm odd}e_2)(35)=5,\quad
(Ae_2)(35)=7,
\]

giving `e₂(35)=−1−5+7=1`, consistent with `c(35)=70/1377`.

## 4. The gcd observation and its limitation

### Cancelling shared direct children

The formalization track observed a useful refinement, independently checked here. A child `d≥2` that occurs in both the odd-quotient and offset-3 terms satisfies

\[
n=q_1d+\varepsilon_1=2q_2d+3\varepsilon_2,
\]

with `q₁` odd. Hence an odd integer times `d` is one of `±2,±4`, forcing `d=2` or `d=4`. Their valuations vanish for every odd prime.

For odd `n≥13`, the multiplicities also match: child 2 occurs once in each term, and child 4 occurs once in each precisely when `n≡3` or `5 (mod 8)`. The latter follows directly from the quotient divisibility and lower-bound conditions. At `n=11`, child 4 occurs only in the odd-quotient term, so that smaller index cannot be included in this cancellation statement.

Thus the children 2 and 4 may be removed from both sums for odd `n≥13`, leaving disjoint direct child-index sets. Disjoint child indices still do not imply disjoint prime support of their rational values.

### Coprime odd source factors do not control descendants

The source integers behind the odd-quotient and offset-3 branches satisfy

\[
\gcd(n^2-1,n^2-9)\mid8.
\]

For odd `n`, the gcd is exactly 8, because both integers are divisible by 8 and their difference is 8. Therefore their odd prime supports are disjoint.

This does **not** make the prime supports of the rational descendant values disjoint. A concrete example already inside H2 is `n=17`:

- The original neighbors are 16 and 18. The prime 3 divides `n²−1` but not `n²−9=280`.
- The offset-3 children with index at least 2 are 2 and 5.
- Their rational product is `c(2)c(5)=2·(5/6)=5/3`, with nonzero three-adic valuation −1.

Thus a prime of the original neighbors reappears through the descendants of an auxiliary child whose own index is coprime to that prime. In this example it reappears inside `c(5)`, through its neighboring divisor products. The exact transformed three-adic equation is

\[
e_3(17)=-2-1+(-1)=-4.
\]

Consequently the gcd relation cannot be promoted to a claim that the auxiliary product is coprime to the original neighboring primes.

Even the new source can cancel exactly in H2. At `n=99,p=2`,

\[
g_2(99)=-1,\qquad
(B_{\rm odd}e_2)(99)=12,\qquad
(Ae_2)(99)=13,
\]

so `e₂(99)=0=v₂(99)`. This is not a counterexample to A277439: `e₃(99)=3`, whereas `v₃(99)=2`.

## 5. What happens to a prospective descent

Write an odd index as `n=2m+1`, with `m≥2`. The auxiliary term becomes

\[
(Ae_p)(2m+1)=v_p(D(m-1))+v_p(D(m+2)).
\]

The odd-quotient term is

\[
\sum_{\substack{q\mid m\\q\ge3\text{ odd}}}e_p(2m/q)
+\sum_{\substack{q\mid m+1\\q\ge3\text{ odd}}}e_p(2(m+1)/q).
\]

Multiplicatively, this gives the exact rational identity

\[
c(2m+1)=\frac{2m+1}{m(m+1)}
\frac{D(m-1)D(m+2)}{
\displaystyle
\prod_{\substack{q\mid m\\q\ge3\text{ odd}}}c(2m/q)
\prod_{\substack{q\mid m+1\\q\ge3\text{ odd}}}c(2(m+1)/q)}.
\]

All indices are smaller, but the two new divisor products have arguments three apart, rather than the two-apart pair in the original target. Extra products of even-indexed `c` values remain. Therefore equality at `2m+1` has not been turned into a smaller equality of the original form. The smaller-index property alone is insufficient to invoke a minimal-counterexample descent.

No preserved invariant or weighted divisibility inequality has been established that repairs this gap. The counterexample to the naive prime-support inference at `n=17` must be respected by any proposed repair.

## 6. Exact checks and reproduction

Run:

```bash
python research/oeis-2026-12-01/a277439/independent-track/verify_dyadic_elimination.py
```

The script compares the complete terminal-index multiplicity maps for `B₂B_q` and `B_{2q}+A_q`, not just their action on one selected function. All **19,800** instances with `1≤n≤200` and `2≤q≤100` match.

It then computes prime valuations independently from the original proper-divisor sieve and verifies the transformed recurrence for every `1≤n≤500` and `p∈{2,3,5,7,11}`: **2,500 comparisons**, all matching. This includes the empty small-index cases and the explicit quotient guards. The examples above and source-sign checks are preserved in `dyadic_elimination_checks.json`.

The shared-child identities were also checked at all **244 odd indices from 13 through 499**, with the exceptional child-4 multiplicity at 11 verified separately.

The infinite operator identity follows from its four-offset bijection; the checks audit the implementation and boundaries. They do not establish a new interval of the original conjecture or its unrestricted nonvanishing claim.
