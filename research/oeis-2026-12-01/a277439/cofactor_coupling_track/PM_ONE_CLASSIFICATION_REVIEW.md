# Independent proof audit: cancellation at cofactors one away from a multiple

Date: 1 December 2026. **A conditional cancellation classification, not a
proof of A277439.** The coordinating research track proposed the
classification below; this separate audit derives it from the canonical
recurrence and verifies its boundary cases by fresh exact computations.

## 1. General theorem and automatic isolation

Let \(p\) be an odd prime. Let \(t>1\) be odd and composite, with every
proper positive divisor of \(t\) smaller than \(p\). Suppose

\[
t=ap+\epsilon,\qquad \epsilon\in\{-1,1\}.
\]

Then \(a\ge2\) is even. Write \(a=2^r u\), where \(u\) is odd and
\(r\ge1\). The exact valuation is

\[
\boxed{
v_p(D(pt))=\tau(t)-1+
\mathbf1_{r\text{ even}}-
\left(\left\lfloor\frac r2\right\rfloor+1\right)\tau(u).
} \tag{1}
\]

Thus the valuation vanishes exactly when

\[
\left(\left\lfloor\frac r2\right\rfloor+1\right)\tau(u)
=\tau(t)-1+\mathbf1_{r\text{ even}}. \tag{2}
\]

No additional isolation hypothesis is needed. To see this, choose a
factorization \(t=vw\) with \(1<v\le w<t\). Both factors are odd and
smaller than the odd prime \(p\), so \(v,w\le p-2\). In particular
\(p\ge5\) and

\[
t\le(p-2)^2<p^2,
\qquad
a\le\frac{(p-2)^2+1}{p}=p-4+\frac5p\le p-3.
\]

Hence \(a+1<p\), including the smallest case \(p=5,t=9,a=2\).

The global alias identity has only the first prime-power source, because
\(t<p^2\). The coefficient \(a\) is eligible since
\(|t-ap|=1<a\). A smaller coefficient \(b\le a-1\) has upper band
endpoint

\[
b(p+1)\le(a-1)(p+1)=ap+a-p-1<ap-1\le t,
\]

and a larger coefficient \(b\ge a+1\) has lower band endpoint

\[
b(p-1)\ge(a+1)(p-1)=ap+p-a-1>ap+1\ge t.
\]

Both bounds use \(a\le p-3\). Therefore the only alias is
\(C(a,\epsilon)=C(a,1)\). Also \(p\nmid t\), so the exact cofactor
reduction gives

\[
v_p(D(pt))=\tau(t)-1+C(a,1). \tag{3}
\]

## 2. Closed form at offset one

For every positive integer \(a\),

\[
C(a,1)=1-\tau(a)-\mathbf1_{2\mid a}C(a/2,1). \tag{4}
\]

Indeed, the offset-zero branch contains every nontrivial divisor of
\(a\), each with central coefficient one. In the offset-two branch,
the only possible quotient is two. Formula (4) also holds at \(a=1\),
where both sides vanish.

Fix odd \(u\) and put \(T=\tau(u)\). Since
\(\tau(2^r u)=(r+1)T\), induction in (4) gives

\[
C(2^{2k}u,1)=1-(k+1)T,
\qquad
C(2^{2k+1}u,1)=-(k+1)T.
\]

This is the coefficient formula in (1). Substitution into (3) proves
the general valuation and cancellation criterion.

## 3. Complete square-cofactor classification within this subcase

Let \(q<p\) be odd primes and suppose \(q^2=ap\pm1\). Then

\[
\boxed{
v_p(D(pq^2))=0
\quad\Longleftrightarrow\quad
q^2=ap-1\ \text{ and }\ a=2\ell
\text{ for an odd prime }\ell.
} \tag{5}
\]

Whenever the right side occurs, both \(p\equiv1\pmod4\) and
\(\ell\equiv1\pmod4\).

### Solving the coefficient equation

Here \(\tau(q^2)=3\), so cancellation means \(C(a,1)=-2\). Since
\(a\) is even, there are two parity cases for \(r=v_2(a)\).

- If \(r=2k+1\), then \((k+1)\tau(u)=2\). This gives either
  \(r=1,\tau(u)=2\), hence \(a=2\ell\) for odd prime \(\ell\), or
  \(r=3,u=1\), hence \(a=8\).
- If \(r=2k\) with \(k\ge1\), then \((k+1)\tau(u)=3\). The only
  possibility is \(k=2,u=1\), hence \(a=16\).

Thus the complete algebraic list is \(a\in\{2\ell,8,16\}\).

### Arithmetic restrictions imposed by a square

The plus sign is impossible: \(q^2=ap+1\) would imply
\(p\mid(q-1)(q+1)\). Primality forces \(p\) to divide one factor,
but both positive factors are smaller than \(p\), since distinct odd
primes \(q<p\) satisfy \(q+1<p\).

For the minus sign,

\[
q^2+1=ap\equiv2\pmod8.
\]

Because \(p\) is odd, this forces \(v_2(a)=1\), eliminating 8 and
16. The remaining form \(a=2\ell\) is sufficient by (1), proving (5).

Finally, each of the odd primes \(p,\ell\) divides \(q^2+1\), and
neither divides \(q\). If either were three modulo four, Fermat's
theorem applied to \(q^2\equiv-1\) at that prime would give
\(1=-1\), a contradiction. Both are therefore one modulo four.

The small case \(p=5,q=3\) has \(a=2\), which is not twice an odd
prime. Its valuation is one, as (1) predicts. A cancellation already
occurs at \(p=17,q=13,a=10\); the older ten-band note's restriction
\(p\ge23\) should not be carried into this separate classification.

## 4. Complete distinct-prime cofactor classification within this subcase

Let \(q,s<p\) be distinct odd primes and suppose \(qs=ap\pm1\).
Then

\[
\boxed{
v_p(D(pqs))=0
\quad\Longleftrightarrow\quad
a\in\{2\ell^2,\ 4\ell,\ 32,\ 64\}
\text{ for an odd prime }\ell,
} \tag{6}
\]

where the two constants do not involve \(\ell\).

Here \(\tau(qs)=4\), so cancellation means \(C(a,1)=-3\).

- If \(r=2k+1\), then \((k+1)\tau(u)=3\). The possibilities are
  \(r=1,\tau(u)=3\), giving \(u=\ell^2\), and \(r=5,u=1\), giving
  32.
- If \(r=2k\), \(k\ge1\), then \((k+1)\tau(u)=4\). The possibilities
  are \(r=2,\tau(u)=2\), giving \(u=\ell\), and \(r=6,u=1\), giving
  64.

These lists exhaust all positive integer factorizations of three and
four consistent with \(k\)'s stated range. Conversely every listed
form gives coefficient \(-3\), proving (6). Both signs are permitted;
no extra sign assertion is used.

The four forms are represented by these exact parameter instances:

| Form | \(p\) | \(q,s\) | Relation |
|---|---:|---|---|
| \(2\ell^2\) | 37 | 29,23 | \(29\cdot23=18\cdot37+1\) |
| \(4\ell\) | 41 | 29,17 | \(29\cdot17=12\cdot41+1\) |
| 32 | 101 | 61,53 | \(61\cdot53=32\cdot101+1\) |
| 64 | 131 | 101,83 | \(101\cdot83=64\cdot131-1\) |

## 5. Independent finite checks

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/cofactor_coupling_track/audit_pm_one_classification.py
```

The new check performs:

- **1,024** comparisons of the closed form with the recursive kernel,
  for \(1\le a\le1024\), also checking both algebraic classifications
  at every even \(a\).
- **256** independent whole-polynomial comparisons at offset one.
- **237** qualifying cofactor instances with odd primes
  \(3\le s\le q<p<200\) and \(qs\equiv\pm1\pmod p\): 9 square
  instances and 228 distinct-prime instances. Each instance verifies
  the strict alias interval, automatic isolation, cofactor valuation,
  full \(D(pt)\) valuation, and the appropriate classification.

Scalar proper-divisor recursion, literal `Fraction` evaluation, and
the alias formula agree in every instance. There are five square-case
zeros and 41 distinct-prime-case zeros in this fixed test. All four
forms in (6) occur. Complete exact records are in
`pm_one_classification_independent_audit.json`.

These computations audit the formulas and boundaries; the unrestricted
conditional classifications rest on the proofs above. No infinitude of
admissible prime parameters is claimed. In particular, classification
of \(v_p(D(pt))=0\) in this \(t=ap\pm1\) subcase is neither a
classification of all possible cancellations nor a noncancellation
theorem for the original neighboring-divisor products. The original
A277439 theorem remains unproved.
