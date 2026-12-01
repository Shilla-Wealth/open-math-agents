# Independent reconstruction and audit of the cofactor-band claims

Date: 1 December 2026. Base remote checkpoint:
`91917bab958cdf644b38dc0aff040cf431f9594e`.

**Verdict:** the cofactor reduction, the stated bounded-band theorem, the
repeated-largest-prime theorem, and the example at 789330 are valid. This
review supplies the missing reproducible code and independently rebuilds
all reported finite checks. The original A277439 conjecture remains open.

The earlier conversation referred to `cofactor_band_track.md`, but that
file is absent from the base remote checkpoint. No previous computation
log or script was available for that claim. The proofs below reconstruct
the claims from the conversation, and `audit_cofactor.py` performs new
calculations from the definition. Previous reported counts are not used
as evidence. This is a separate agent's mathematical and exact-arithmetic
audit, not external peer review or a new Lean formalization.

## 1. Definitions and the two elementary valuation facts

Use the original positive rational recurrence

\[
c(n)=\frac{n}{D(n-1)D(n+1)},\qquad
D(m)=\prod_{\substack{d\mid m\\1<d<m}}c(d),\qquad
e_p(n)=v_p(c(n)).
\]

For a prime \(p\) and integer \(1\le h<p\),

\[
e_p(ph)=1. \tag{1}
\]

Also, for \(1\le x<2p-1\),

\[
e_p(x)=\mathbf1_{x=p}. \tag{2}
\]

Here is a self-contained verification using the already reviewed divisor
paths. A nonempty contributing path to a positive multiple \(y\) of \(p\)
has

\[
x=Qy+B,\quad Q\ge2,\quad |B|\le Q-1.
\]

If the first quotient is \(q\), then \(B\equiv\pm1\pmod q\), so \(B\ne0\).
For \(x=ph\), one has \(p\mid B\), hence \(Q\ge p+1\) and

\[
x\ge Qp-(Q-1)=Q(p-1)+1\ge p^2,
\]

contradicting \(h<p\). Thus only the source valuation of \(ph\) remains,
and it is one. For a general nonempty contributing path,
\(x\ge Q(p-1)+1\ge2p-1\). Below that bound the source is therefore the
entire answer, and its only nonzero occurrence is \(x=p\). Both arguments
include \(p=2\). They agree with the previously checked small-multiple
and support results; no canonical unproved `main` theorem is invoked.

## 2. Exact cofactor reduction

Let \(p\) be prime and \(t>1\), with \(p\nmid t\), and suppose every
proper positive divisor of \(t\) is smaller than \(p\). Then

\[
\boxed{v_p(D(pt))=\tau(t)-1+e_p(t).} \tag{3}
\]

Because \(p\nmid t\), the proper divisors greater than one of \(pt\)
are the following disjoint lists:

- \(d\mid t\), \(d>1\), including \(d=t\);
- \(ph\) with \(h\mid t\), \(h<t\), including \(h=1\).

There are \(\tau(t)-1\) terms in the second list. Every one contributes
one by (1). In the first list, all terms except \(t\) are smaller than
\(p\), so their valuations vanish. This proves (3).

The hypothesis does not assert \(t<p\). Its useful cases include
\(t>p\), where \(pt\) has only prime factors below its square root and
the original large-prime obstruction need not apply.

## 3. Complete audit of the ten-band bound

Suppose in addition that \(p\ge23\), \(t\) is odd and composite, and
\(t<11(p-1)\). Then

\[
v_p(D(pt))\ge\tau(t)-3. \tag{4}
\]

If \(\tau(t)\ge4\), the left side is positive. If \(\tau(t)=3\), it is
nonnegative and vanishes exactly when \(t=10p-1\).

### The finite coefficient calculation

The inequality \(11(p-1)<p^2\) holds for \(p\ge23\), so the unrestricted
alias formula only uses the source \(p\). Every possible first argument
\(a\) satisfies

\[
1\le a\le10,\qquad a(p-1)<t<a(p+1).
\]

The open intervals are pairwise disjoint: consecutive intervals obey
\(a(p+1)\le(a+1)(p-1)\) for \(a\le10\) and \(p\ge23\). Consequently
\(e_p(t)\) is either zero or one coefficient \(C(a,t-ap)\).

For completeness, here are all nonzero coefficients at nonnegative
offsets for \(a\le10\). Negative offsets have the same values. Every
omitted coefficient is zero.

| \(a\) | Nonzero pairs \((b,C(a,b))\), \(b\ge0\) |
|---:|---|
| 1 | (0,1) |
| 2 | (0,1), (1,-1) |
| 3 | (0,1), (1,-1) |
| 4 | (0,1), (1,-1), (3,1) |
| 5 | (0,1), (1,-1) |
| 6 | (0,1), (1,-2), (2,1), (3,1), (4,1) |
| 7 | (0,1), (1,-1) |
| 8 | (0,1), (1,-2), (3,2), (7,-1) |
| 9 | (0,1), (1,-2), (2,1), (4,1) |
| 10 | (0,1), (1,-2), (3,1), (4,1), (6,1) |

The table follows successively from

\[
C(a,b)=\mathbf1_{b=0}
-\sum_{\substack{q\mid a,\ q\mid b-1\\q\ge2}}C(a/q,(b-1)/q)
-\sum_{\substack{q\mid a,\ q\mid b+1\\q\ge2}}C(a/q,(b+1)/q),
\]

starting with \(C(1,0)=1\), symmetry, and \(C(a,b)=0\) for \(|b|\ge a\).
All terms on the right have smaller first argument, so the table is a
finite proof calculation with no unchecked base case. The separate script
reconstructs it both by this recursion and by dilation of whole Laurent
polynomials.

Since \(p,t\) are odd, \(a+(t-ap)\) is odd. Over offsets with this parity,
the minima for \(a=1,\ldots,10\) are

\[
(1,-1,0,-1,0,-2,0,-2,0,-2).
\]

Thus \(e_p(t)\ge-2\), giving (4). Equality \(e_p(t)=-2\) can occur
only at \(t=6p\pm1,8p\pm1,10p\pm1\).

### Classification when \(\tau(t)=3\)

Now \(t=q^2\) for an odd prime \(q\). Odd squares are one modulo eight.
For odd \(p\), this excludes \(6p+1\), \(10p+1\), and \(8p-1\).
Reduction modulo three excludes \(6p-1\). Finally, if
\(q^2=8p+1\), then

\[
\frac{q-1}{2}\frac{q+1}{2}=2p.
\]

These are consecutive positive integers. The only possible unordered
factor pairs of \(2p\) are \(\{1,2p\}\) and \(\{2,p\}\), neither
consecutive for \(p\ge23\). Therefore the only remaining possibility is
\(q^2=10p-1\). Conversely, this possibility is in the \(a=10,b=-1\)
band and has coefficient \(-2\), proving the asserted equivalence.

### Precise use at a neighboring root

If one neighbor of \(n\) is such a \(pt\), (4) excludes \(c(n)=n\)
whenever \(\tau(t)\ge4\), or when \(\tau(t)=3\) and \(t\ne10p-1\),
provided the other neighbor is prime. It also suffices that every proper
divisor greater than one of the other neighbor is below \(2p-1\): (2)
makes every contribution zero, because the odd prime \(p\) cannot divide
both numbers two apart. No assertion about an arbitrary other neighbor
is justified by this argument.

## 4. Repeated-largest-prime family

Let \(p>q\) be distinct odd primes. Then

\[
\boxed{v_p(D(p^2q))=4+J(p+1)\in\{3,4,5\},} \tag{5}
\]

where \(J(s)=(-1)^r\) if \(s=2^r\), and \(J(s)=0\) otherwise.

The complete proper-divisor list is \(p,q,p^2,pq\). Their valuations are,
respectively, \(1,0,2+J(p+1),1\). The first, second, and fourth values
come from (1) and (2); the third is the previously reviewed prime-square
identity. One can verify the latter directly: any nonempty contributing
path at \(p^2\) has a nonzero offset divisible by \(p\), and necessarily
\(Q=p+1\), \(B=-p\), and terminal index \(p\). The extreme offset
requires every quotient to equal two and every sign to be minus. There
is exactly one such path when \(p+1\) is a power of two, and none otherwise.

Thus (5) excludes either \(n=p^2q\pm1\) if its other neighbor is prime,
or has all its proper divisors below \(2p-1\). With a prime other neighbor,
these cases satisfy H2, because \(p\) is the largest prime factor of
\(p^2q\) and \(p^2<n+1\). No infinitude claim is made for the condition
on the other neighbor. The explicit example is \(n=74\), whose neighbors
are 73 and \(75=5^2\cdot3\).

## 5. Exact cancellation at 789330

Take

\[
p=281,\quad q=53,\quad q^2=2809=10p-1,
\quad m=pq^2=789329,\quad n=m+1=789330.
\]

Trial division proves that \(p,q,n+1=789331\) are prime. The composite
neighbor is in H2 since \(281^2=78961<789331\). Its proper divisors have
the following exact valuations:

| Index \(d\) | \(e_{281}(d)\) | \(e_{53}(d)\) |
|---:|---:|---:|
| 53 | 0 | 1 |
| 281 | 1 | 0 |
| 2809 | -2 | 2 |
| 14893 | 1 | 0 |
| **Sum in \(D(m)\)** | **0** | **3** |

The other neighbor has no proper divisors greater than one. Therefore
\(e_{281}(n)=0\) and \(e_{53}(n)=-3\), while \(53\nmid n\).
The largest prime dividing the composite neighbor cancels exactly, and
the smaller prime still excludes the original fixed-point equality.

This refutes a largest-own-prime witness rule even for a composite
neighbor with three prime factors counted with multiplicity and a prime
other neighbor. It does not refute A277439, nor does it by itself prove
that the smaller prime always survives in the exceptional family.

## 6. Newly reproduced exact checks

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/cofactor_coupling_track/audit_cofactor.py
```

The script uses Python's standard library only. Its scalar valuations
use trial factorization followed by divisor expansion. Its independent
`Fraction` recurrence enumerates divisors by pairing trial factors up to
the square root, without using that factorization implementation. A
third implementation evaluates the global alias formula.

Newly completed checks are:

- 120 kernel coefficients, including both excluded support endpoints,
  compared between the recursive kernel and whole-polynomial construction.
- **1,569** cofactor cases with prime \(23\le p<100\), odd composite
  \(t<11(p-1)\), \(p\nmid t\), and largest proper divisor below \(p\).
  The only zero valuations are \((p,t)=(29,289),(53,529)\).
- **276** pairs of distinct odd primes \(q<p<100\) for (5).
- Ten exceptional coordinates, at both primes 281 and 53 and each of the
  four proper-divisor indices and root 789330, compared by all three
  algorithms. The literal rational \(c(789330)\) has a 996-bit numerator
  and a 440-bit denominator. Both integers are saved in the result JSON.

Every comparison passed. The full finite records are in
`cofactor_independent_audit.json`. The original exact counts happen to
be correct; they are now independently reproducible. These checks audit
the implementation and boundaries. The all-parameter partial theorems
rest on the written proofs above. No new interval verification, no
unrestricted noncancellation proof, and no new Lean certificate is claimed.

## 7. Remaining gap

Equation (3) exposes a possible structural path: control the cofactor
valuation jointly with another prime coordinate. A uniform strict bound
\(e_p(t)>1-\tau(t)\) is already false, as section 5 shows. Replacing it
by a coupled-prime statement still needs a proof, and the other neighboring
divisor product can introduce additional cancellations. None of these
partial results closes the original H2 gap.
