# The highest dyadic source in the exceptional square family

Date: 1 December 2026. **The exceptional family and A277439 remain open.**

This note proves an all-parameter identity and a source cutoff for

\[
n=(3\cdot2^r-1)^2+1,\qquad r\equiv3\pmod4.
\]

The identity also covers the remaining prime parameter at \(r=1\),
after a separate exact calculation. It gives a uniformly positive
contribution from the highest possible dyadic source. The sum of the
lower sources is not controlled here, so this does **not** prove that
the 2-adic valuation survives at every exceptional input.

The identity uses the already checked source-modulus alias formula in
[`GlobalValuation.lean`](../GlobalValuation.lean). This new family
deduction is a written proof with exact computational checks, not a new
Lean module.

## 1. Setup and exact scope

Write

\[
c(k)=\frac{k}{D(k-1)D(k+1)},\qquad
D(m)=\prod_{\substack{d\mid m\\1<d<m}}c(d),
\]

with the canonical initial values. For any integer \(Q\ge2\), define
the **source response** \(F_Q\), for \(k\ge2\), by

\[
F_Q(k)=\mathbf1_{Q\mid k}
 -\sum_{\substack{d\mid k-1\\1<d<k-1}}F_Q(d)
 -\sum_{\substack{d\mid k+1\\1<d<k+1}}F_Q(d),
\qquad F_Q(0)=F_Q(1)=0.
\tag{1}
\]

The two branches retain their multiplicities. In particular,

\[
v_2(c(k))=\sum_{j\ge1}F_{2^j}(k).
\tag{2}
\]

A single \(F_{2^j}\) is not a prime valuation. Positivity of one source
does not imply positivity or nonvanishing of (2).

Let \(C(a,b)\) be the centered kernel. The source version of the checked
global formula is

\[
F_Q(k)=
\sum_{a(Q-1)<k<a(Q+1)}C(a,k-aQ).
\tag{3}
\]

The exact integer alias interval is

\[
\left\lfloor\frac{k}{Q+1}\right\rfloor+1
\ \le a\le\
\left\lfloor\frac{k-1}{Q-1}\right\rfloor.
\tag{4}
\]

We use the established kernel facts

\[
\begin{aligned}
C(a,b)&=C(a,-b),\\
C(a,b)&=0\quad\text{if }|b|>h(a),\\
h(a)&\le a-1,\\
h(u)&\le (u-1)/2\quad(u\text{ odd}),\\
h(2u)&=u+h(u)\quad(u\text{ odd}),\\
C(u,1)&=1-\tau(u)\quad(u\text{ odd}).
\end{aligned}
\tag{5}
\]

The support statements are proved in
[`coefficient_bridge.md`](../kernel_polynomial_track/coefficient_bridge.md).
The final identity in (5) also follows immediately from the defining
kernel recurrence.

The reviewed near-square calculation proves that, for prime \(p\ge5\),
the own-prime denominator coordinate at \(p^2+1\) vanishes exactly when

\[
p=3\cdot2^r-1,\qquad r\text{ positive and odd}.
\]

If such a prime is greater than 5, then \(r\equiv3\pmod4\): for
\(r\equiv1\pmod4\), the proposed \(p\) is divisible by 5. Thus the
theorem below and the separate \(r=1\) calculation cover every prime
parameter in the exceptional family. The theorem itself does not
assume that \(3\cdot2^r-1\) is prime.

## 2. A uniform highest-source identity and cutoff

**Theorem.** Suppose \(r\equiv3\pmod4\), and put

\[
t=2^r,\qquad n=9t^2-6t+2,\qquad w=\frac{3t}{2}-1.
\]

Then

\[
\boxed{F_{2t}(n)=\tau(w)-1\ge1,}
\qquad
\boxed{F_{2^j}(n)=0\quad(j\ge r+2).}
\tag{6}
\]

Consequently

\[
\boxed{
v_2(c(n))=\tau(w)-1+\sum_{j=1}^{r}F_{2^j}(n).
}
\tag{7}
\]

### 2.1 The source at \(Q=2t\)

Set

\[
A=\frac{9t}{2}-3=3w,\qquad n=AQ+2.
\]

Since \(t\ge8\), the strict alias interval is contained in
\(A-2,\ldots,A+2\). Indeed, for \(a\le A-3\),

\[
a(Q+1)\le(A-3)(Q+1)<AQ+2=n,
\]

and for \(a\ge A+3\),

\[
a(Q-1)\ge(A+3)(Q-1)>AQ+2=n.
\]

The first displayed difference is positive because
\(3Q+5-A=3t/2+8>0\); the second because
\(3Q-A-5=3t/2-2>0\).

Both outer aliases \(a=A\pm2\) are odd. Their offsets have magnitudes
at least \(4t-2\), exceeding \((a-1)/2\), so (5) kills both.

The central coefficient is particularly simple. Since
\(\gcd(A,1)=1\) and \(\gcd(A,3)=3\), the kernel recurrence gives

\[
C(A,2)=-C(w,1)=\tau(w)-1.
\tag{8}
\]

Here \(w\) is odd and \(w\ge11\).

For the lower adjacent alias, write

\[
a=A-1=\frac{9t-8}{2},\qquad b=2t+2.
\]

The two gcds in the kernel recurrence satisfy

\[
\gcd(a,2t+1)\mid25,
\qquad
\gcd(a,2t+3)\mid43,
\tag{9}
\]

as follows from
\(9(2t+1)-4a=25\) and \(9(2t+3)-4a=43\).
Because \(r\equiv3\pmod4\), one has \(t\equiv3\pmod5\), so
\(5\nmid2t+1\). The first gcd is therefore 1. For the second, a
multiple of 43 would require \(t\equiv20\pmod{43}\). This is impossible
for a power of 2, since

\[
2^{14}\equiv1\pmod{43},\qquad20^{14}\equiv36\not\equiv1\pmod{43}.
\]

Thus both recurrence branches are empty and \(C(A-1,2t+2)=0\).

For the upper adjacent alias use reflection symmetry, so its offset is
\(2t-2\), and write \(a=A+1=(9t-4)/2\). Now

\[
\gcd(a,2t-1)=1,
\qquad
\gcd(a,2t-3)\mid19,
\tag{10}
\]

because \(9(2t-1)-4a=-1\) and \(9(2t-3)-4a=-19\).
The possible factor 19 would require \(t\equiv11\pmod{19}\). But

\[
2^9\equiv-1\pmod{19},\qquad11^9\equiv1\pmod{19},
\]

and \(r\) is odd, so \(t^9\equiv-1\pmod{19}\). This contradiction
kills the last adjacent coefficient. Equation (8) is therefore the
whole sum in (3), proving the first part of (6).

### 2.2 The source at \(Q=4t\)

Put

\[
a_0=\frac{9t}{4}-2,\qquad n=a_0Q+(2t+2).
\]

The strict alias interval is contained in \(\{a_0,a_0+1\}\). For the
next lower and upper indices, respectively, the differences excluding
the strict bands are \(15t/4+5>0\) and \(15t/4-2>0\).

The index \(a_0+1\) is odd, with offset \(2-2t\); its magnitude
\(2t-2\) exceeds \(a_0/2\), so its coefficient is zero by (5).

At \(r=3\), the remaining index and offset are \((a_0,b)=(16,18)\),
outside support. For \(r\ge7\), write

\[
a_0=2u,\qquad u=\frac{9t}{8}-1\text{ odd}.
\]

Then

\[
h(a_0)=u+h(u)\le\frac{3u-1}{2}
=\frac{27t}{16}-2<2t+2.
\]

This kills the other coefficient. Hence \(F_{4t}(n)=0\).

### 2.3 Every higher power of 2

First suppose \(8t\le Q=2^j\le t^2\). An eligible alias would satisfy

\[
a\le\frac{n-1}{Q-1}
\le\frac{9t^2-6t+1}{8t-1}<\frac{9t}{8}.
\tag{11}
\]

Since \(Q\mid t^2\), the remainder of \(n\) modulo \(Q\) is
\(Q-6t+2\). Its distance from either neighboring multiple of \(Q\)
is at least \(2t+2\). Thus every integer \(a\) satisfies
\(|n-aQ|\ge2t+2>9t/8\), contradicting the required \(|n-aQ|<a\).
There is no alias.

If \(t^2<Q\le n\), the only powers of 2 to consider are
\(2t^2,4t^2,8t^2\). In all three cases the remainder is

\[
t^2-6t+2\ge18.
\]

It is the smaller distance to the two adjacent multiples, while (4)
would require \(a<5\). Again there is no alias. Finally, \(Q>n\)
has no alias at all. Together with section 2.2, this proves the cutoff.

## 3. The parameter \(r=1\)

Here \(p=5\), \(n=26\), \(t=2\), and \(w=2\). Formula (4) at
\(Q=4\) gives the three coefficients

\[
C(6,2)=1,\qquad C(7,-2)=0,\qquad C(8,-6)=0.
\]

Thus \(F_4(26)=1=\tau(2)-1\). At \(Q=8\), the only alias is
\(C(3,2)=0\); at \(Q=16\) the alias interval is empty; and \(Q>26\)
has no source. Therefore the identity and cutoff in (6) also hold at
this exceptional prime parameter.

The lower source is \(F_2(26)=5\), and the literal rational recurrence
gives

\[
c(26)=\frac{832}{27},\qquad v_2(c(26))=6\ne v_2(26)=1.
\]

This handles \(r=1\) completely.

## 4. The remaining grouped-source obstruction

Every root in the family satisfies \(n\equiv2\pmod8\), hence
\(v_2(n)=1\). Define the **lower aggregate**

\[
L_r=\sum_{j=1}^{r}F_{2^j}(n).
\]

The 2-adic coordinate excludes the original equality exactly when

\[
\boxed{L_r\ne2-\tau(3\cdot2^{r-1}-1).}
\tag{12}
\]

In particular, the sufficient family-specific inequality
\(L_r\ge1\) would give \(v_2(c(n))\ge\tau(w)\ge2\), and would
settle the whole exceptional family using the prime 2. This inequality
is **not proved**. It need only be established for the prime parameters;
the source identity itself holds for every \(r\equiv3\pmod4\).

A more flexible grouped statement could control tail sums
\(T_j(n)=\sum_{k\ge j}F_{2^k}(n)\). These satisfy the exact recurrence
(1) with source \(\max(v_2(n)-j+1,0)\), by linearity. That is an exact
reformulation, not a positivity result. Even for an odd-prime square
plus one, such tails can be negative. For example,

\[
167^2+1=27890,
\]

and the nonzero dyadic responses, in ascending source order, are

\[
(F_2,F_4,F_8,F_{16},F_{32},F_{64})
=(175,42,15,2,-4,-2).
\]

Thus \(T_4=-4\), \(T_5=-6\), and \(T_6=-2\), although 167 is prime
and \(167\equiv-1\pmod8\). This refutes positivity of all grouped
dyadic tails on the broader class of prime-square successors with that
congruence. It does not refute the special dyadic parameter family.

Even the smaller congruence condition \(n\equiv2\pmod{24}\) does not
force a positive full 2-adic valuation. The exact input

\[
n=47450\equiv2\pmod{24}
\]

has nonzero source responses

\[
(-51,-15,-2,-6,-1,-2,-1)
\]

at sources \(2,4,8,16,32,64,128\), respectively, and all higher
responses zero. Consequently \(v_2(c(47450))=-78\) and
\(v_2(D(47449)D(47451))=79\). The congruence agrees with every
exceptional root beyond \(r=1\); the special square and dyadic
structure cannot be replaced by that congruence alone.

The separate [parity follow-up](PARITY_FOLLOWUP.md) proves that the top
source is odd, so an odd lower aggregate would suffice. It also gives a
single exact counterexample to inferring that lower parity from the
exponent congruence without retaining primality of the proposed parameter.
The prime-parameter-only parity question remains open.

## 5. Exact checks and the known H2 parameter

The complete source vectors at the four small prime parameters are:

| r | p | n | Nonzero responses \(F_{2^j}(n)\), starting at j=1 | \(v_2(c(n))\) | \(L_r\) |
| ---: | ---: | ---: | --- | ---: | ---: |
| 1 | 5 | 26 | 5, 1 | 6 | 5 |
| 3 | 23 | 530 | 23, 9, 2, 1 | 35 | 34 |
| 7 | 383 | 146690 | 788, 251, 100, 36, 9, 4, 3, 1 | 1192 | 1191 |
| 11 | 6143 | 37736450 | 21861, 6562, 2096, 606, 253, 100, 63, 30, 16, 12, 4, 3 | 31606 | 31603 |

These are exact canonical recurrence checks of the stated identities,
not a parameter-prefix proof. They illustrate the unresolved lower
aggregate rather than establish its sign in general.

At the already audited H2 parameter \(r=43\), one has

\[
w=13194139533311=11\cdot2389\cdot502079209.
\]

The three factors are distinct primes, as the attached script checks
by trial division. Thus the uniform theorem gives

\[
F_{2^{44}}(696341272097973628072624130)=7,
\qquad F_{2^j}(n)=0\quad(j\ge45).
\]

No complete 2-adic source vector or lower aggregate at \(r=43\) is
claimed. The earlier independent prime witness at that input is recorded
in [`EXCEPTIONAL_SQUARE_FAMILY.md`](../binary_carry_track/EXCEPTIONAL_SQUARE_FAMILY.md);
this note does not replace that individual exclusion by a family proof.

## 6. Reproduction and review status

From the repository root:

```sh
python research/oeis-2026-12-01/a277439/exceptional_square_continuation/verify_sources.py
```

The script uses only the Python standard library. It computes the
selected complete vectors directly from the canonical neighboring-divisor
recurrence, compares their sums with an independent scalar recurrence,
checks the displayed kernel aliases and modular identities, and checks
the \(r=43\) top source without expanding its enormous dependency graph.
It writes `source_checks.json` alongside the script.

No general prime-factor-existence assertion is used or obtained. The
new theorem is (6); the remaining mathematical bridge is (12), or a
different uniformly surviving prime coordinate. The
[coordinating review](COORDINATING_REVIEW.md) independently checked every
general inequality and gcd exclusion, all parameter guards, the cutoff,
and the exact \(r=1\) handling, and reran the audit successfully. It
approves the source identity and its stated scope, not the unproved
lower-source bound.
