# Independent audit of divisor products near a prime square

Date: 1 December 2026. **Exact all-parameter identities and a partial
original-root criterion; no proof of unrestricted A277439.**

The coordinating track proposed the identities below. This independent
audit proves them directly from the reviewed global alias formula and
checks the stated boundaries using the canonical rational recurrence.
It does not rely on the unproved canonical `main` or on an unformalized
upper-strip theorem.

Write \(e_p(d)=v_p(c(d))\), and let \(E(a,t)=C(a,t-a)\) be the
natural-coordinate kernel. Define the endpoint function

\[
J(a)=E(a,1)=C(a,a-1)
=\begin{cases}(-1)^r,&a=2^r,\\0,&\text{otherwise},\end{cases}
\qquad a\ge1.
\]

The endpoint identity and the prime-square value of \(c(p^2)\) are
previous results, documented in
[`h2_formal_notes.md`](../h2_formal_notes.md) and
[`quadratic_family.md`](../independent-track/quadratic_family.md).
They are not being relabeled as new theorems here. The general identities
for the divisor products \(D(p^2\pm s)\) are the development audited
in this note.

## 1. Positive offsets

Let \(p\ge3\) be prime and \(1\le s\le p-2\). Then

\[
\boxed{
v_p(D(p^2+s))=
\sum_{\substack{k\mid\gcd(p+1,s+1)\\k\ge2}}
E\!\left(\frac{p+1}{k},\frac{s+1}{k}\right).
} \tag{1}
\]

### Proof

Put \(m=p^2+s\). A proper divisor \(d>1\) of \(m\) has quotient
\(k=m/d\ge2\) and satisfies

\[
d\le\frac m2\le\frac{p^2+p-2}{2}<p^2.
\]

Therefore its global valuation formula uses only the first prime-power
source. Every contributing alias has an integer \(a\ge1\) such that

\[
a(p-1)<d<a(p+1).
\]

Multiply by \(k\) and put \(A=ka\). The scaled band is

\[
A(p-1)<p^2+s<A(p+1).
\]

Its strict endpoints imply \(A\in\{p,p+1\}\): indeed

\[
\frac{p^2+s}{p+1}=p-1+\frac{s+1}{p+1}\in(p-1,p),
\]

while

\[
\frac{p^2+s}{p-1}=p+1+\frac{s+1}{p-1}\in(p+1,p+2].
\]

The possibility \(A=p\) is excluded. Since \(k\ge2\) divides the
prime \(p\), it would force \(k=p\), which cannot divide
\(m\equiv s\pmod p\).

Thus \(ka=p+1\). Since \(k\mid m\) and \(p\equiv-1\pmod k\),
one also has \(k\mid s+1\). Conversely, every \(k\ge2\) dividing
both \(p+1\) and \(s+1\) supplies a legitimate proper child
\(d=m/k\), and

\[
a=\frac{p+1}{k},\qquad
d-ap=\frac{s-p}{k}.
\]

Here \(|s-p|<p+1\), so the coefficient really is in its strict support
band. Its value is

\[
C\!\left(\frac{p+1}{k},\frac{s-p}{k}\right)
=E\!\left(\frac{p+1}{k},\frac{s+1}{k}\right).
\]

For a fixed child quotient \(k\), this is its only possible alias.
Summing over the proper divisors proves (1), including zero coefficients.
There are no discarded higher-power sources or branch multiplicities.

## 2. Negative offsets, including the boundary at one

Under the same prime and offset bounds, one has

\[
\boxed{v_p(D(p^2-1))=0,} \tag{2}
\]

and for \(2\le s\le p-2\),

\[
\boxed{
v_p(D(p^2-s))=
\sum_{\substack{k\mid\gcd(p-1,s-1)\\k\ge2}}
E\!\left(\frac{p-1}{k},\frac{s-1}{k}\right).
} \tag{3}
\]

For \(s\ge2\), the same scaled-band argument gives
\(A\in\{p-1,p\}\). The possibility \(A=p\) is again impossible,
because it would force \(p\mid s\). Thus \(A=p-1\), and the quotient
\(k\) divides \(p-1\) and \(s-1\). Conversely these conditions give
the legitimate alias

\[
a=\frac{p-1}{k},\qquad d-ap=\frac{p-s}{k}.
\]

The kernel's reflection symmetry gives

\[
C\!\left(\frac{p-1}{k},\frac{p-s}{k}\right)
=C\!\left(\frac{p-1}{k},\frac{s-p}{k}\right)
=E\!\left(\frac{p-1}{k},\frac{s-1}{k}\right),
\]

proving (3). This direct use of the unrestricted alias formula avoids
assuming an additional upper-strip identity.

For \(s=1\), the scaled strict band contains only \(A=p\), since
\(m=(p-1)(p+1)\). Both \(A=p-1\) and \(A=p+1\) lie on excluded
endpoints. The only possible \(A=p\) was just excluded by divisibility,
so every child has zero \(p\)-valuation. This proves (2).

The smallest prime boundary is \(p=3,s=1\). Formula (1) gives
\(v_3(D(10))=E(2,1)=-1\); formula (2) gives
\(v_3(D(8))=0\). Literal recurrence values agree.

## 3. Relation to the previously known prime-square identity

For \(s=1\) in (1), the common divisor is two, so

\[
v_p(D(p^2+1))=J((p+1)/2)=-J(p+1).
\]

Together with (2) this gives

\[
e_p(p^2)=2-v_p(D(p^2-1))-v_p(D(p^2+1))
=2+J(p+1).
\]

This recovers exactly the old prime-square identity. It is a consistency
check of the new divisor-product formula, not a new exclusion family.

Likewise, (3) at \(s=2\) gives \(v_p(D(p^2-2))=0\). Combined with
\(v_p(D(p^2))=1\), it recovers the already covered square-boundary
case \(e_p(p^2-1)=-1\), whose original-target exclusion is included in
the checked large-prime theorem.

## 4. Exact own-prime classification at the original root \(p^2+1\)

This special classification was already proved in section 1 of
[`theory/square_boundary_and_series.md`](../theory/square_boundary_and_series.md).
The argument below recovers it from the newer all-offset product identity;
the classification itself is not a new result of this track.

Let \(p\ge5\) be prime, and set \(n=p^2+1\). Define the full
denominator coordinate at this actual original root by

\[
S_p(n)=v_p(D(n-1)D(n+1)).
\]

The lower neighbor is \(p^2\), whose only proper divisor greater than
one is \(p\), so \(v_p(D(p^2))=1\). Applying (1) to \(s=2\), the
only possible quotient is three. Therefore

\[
\boxed{
S_p(p^2+1)=1+
\mathbf1_{3\mid p+1}J((p+1)/3).
} \tag{4}
\]

The second term is interpreted as zero when three does not divide
\(p+1\). The value is always one of zero, one, or two. Since \(p\nmid n\),
one has \(e_p(n)=-S_p(n)\), and

\[
\boxed{
S_p(p^2+1)=0
\quad\Longleftrightarrow\quad
p+1=3\cdot2^r\ \text{for an odd integer }r\ge1.
} \tag{5}
\]

The lower bound on \(r\) follows from \(p\ge5\). In every other case,
\(S_p(n)\) is positive, giving a negative \(p\)-valuation of \(c(n)\)
and proving \(c(n)\ne n\). At the exceptional primes, (5) asserts
only cancellation of this one coordinate. It does not assert equality
of rational values and does not control any other prime.

For example, \(p=5\) gives \(n=26\), where this coordinate is zero;
\(p=11\) gives \(n=122\), with \(S_{11}=2\); and \(p=23\) gives
\(n=530\), where the own-prime coordinate is again zero. No infinitude
of primes in either parameter class is claimed.

## 5. Independent exact checks and reproduction

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/cofactor_coupling_track/audit_square_offset_products.py
```

The script checks **506** divisor-product cases: every odd prime
\(3\le p\le43\), both signs, and every \(1\le s\le p-2\). Each
predicted kernel sum is compared with both literal `Fraction` evaluation
of \(D(m)\) and an independent scalar proper-divisor valuation recurrence.
It also verifies the exact scaled strict bands and the validity of every
retained child and strip parameter.

All cases passed, including:

- \(p=3,s=1\): \(v_3(D(10))=-1\), \(v_3(D(8))=0\).
- \(p=5,s=2\): \(v_5(D(27))=-1\).
- \(p=5,s=3\): \(v_5(D(22))=-1\).

There are also 13 consistency checks of the previously known square-index
identity and 12 exact root checks of (4), for \(5\le p\le43\). In that
fixed test the own-prime coordinate cancels precisely at \(p=5,23\), as
(5) predicts. Complete records are saved in
`square_offset_products_independent_audit.json`.

The fixed finite check audits the formulas and boundaries. The identities
and conditional exclusion rest on the all-parameter proofs above. These
written results are not new Lean certificates, an expanded interval scan,
or a resolution of the original H2 noncancellation gap.
