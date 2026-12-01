# Isolation, parity, and the largest denominator child

Date: 1 December 2026. **A277439 remains open.** The results below are
explicit all-parameter deductions from the existing global valuation
formula, odd-kernel parity theorem, and reviewed support-endpoint theorem.
They are not new Lean modules and do not supply a suitable prime or
coefficient representation for every original input.

## 1. Exact valuation in the dyadic cofactor family

Let `q,p` be odd primes, let `a=2^s` with `s>=1`, let `b` be odd with
`|b|<a`, and let `epsilon` be `+1` or `-1`. Define

\[
M=ap+b,\qquad n=qM+\epsilon,
\qquad A=qa,\qquad B=qb+\epsilon.
\]

If

\[
\boxed{p\ge A+|B+1|,}                                      \tag{1}
\]

then

\[
\boxed{v_p(c(n))=-C(a,b),\qquad p\nmid n.}                  \tag{2}
\]

Thus `C(a,b)!=0` excludes the original equality `c(n)=n`. If `C(a,b)>0`,
the value `c(n)` is nonintegral. The identity does not require `M` to be
maximal; in particular it applies when `M` is the maximum direct child
in the actual neighboring proper-divisor sets.

### 1.1 The sharp strict-band isolation threshold

Both `A` and `B` are even, and

\[
0<|B|\le q(a-1)+1<A.
\]

The centered coefficient `A` is therefore in its strict first-source
band. All smaller bands are excluded exactly when

\[
n\ge(A-1)(p+1),\quad\text{equivalently }p\ge A-B-1,
\]

and all larger bands are excluded exactly when

\[
n\le(A+1)(p-1),\quad\text{equivalently }p\ge A+B+1.
\]

The endpoints are correctly included in these exclusion inequalities,
because the global bands themselves are strict. Their conjunction is

\[
p\ge\max(A-B-1,A+B+1)=A+|B+1|.
\]

Conversely, if either inequality fails, its adjacent band actually
contributes an eligible coefficient index: the other endpoint inequality
for that adjacent band follows from `|B|<A`. Thus (1) is the exact
threshold for uniqueness of the strict first-source band, not a claim
that all its coefficients must be nonzero below the threshold.

Since `B` is even, `|B+1|>=1`, so (1) implies `p>A`. It follows that

\[
n=Ap+B<p^2,
\]

because `p(p-A)>B`. There are no higher prime-power sources. Also
`0<|B|<A<p`, proving `p` does not divide `n`. The checked global
identity now gives `v_p(c(n))=C(A,B)`.

### 1.2 The exact root kernel

The zero-length source is absent because `B!=0`. In the kernel
recurrence the two gcd arguments are `qb` and `qb+2epsilon`.

Since `a` is a power of two and `b` is odd,

\[
\gcd(qa,qb)=q,\qquad \gcd(qa,qb+2\epsilon)=1.
\]

The first gcd has the sole divisor greater than one `q`, and the second
has none. Hence

\[
C(qa,qb+\epsilon)=-C(a,b),
\]

which proves (2). This calculation retains both actual neighboring
branches; the empty opposite gcd is an arithmetic conclusion.

### 1.3 Two explicit uniform subfamilies

A convenient bound covering both orientations is

\[
p\ge q(a+|b|)+2.                                           \tag{3}
\]

For `b=+/-1`, the established offset-one formula gives

\[
v_p(c(n))=\left\lceil\frac s2\right\rceil\ne0.
\]

For `b=+/-(a-1)`, the exact endpoint formula gives

\[
v_p(c(n))=(-1)^{s+1}\ne0.
\]

These statements hold for every allowed prime pair satisfying (1), or
the simpler sufficient bound (3). There is no claim that such a prime
representation covers an arbitrary original index.

## 2. A three-band lemma and a weaker sufficient bound

Let `A>=2` be any even integer, let `B` be a nonzero integer with `|B|<A`,
and let `p>A` be prime. Put `n=Ap+B`. Then `n<p^2`, `p` does not divide
`n`, and the full global formula reduces to

\[
v_p(c(n))=C(A-1,B+p)+C(A,B)+C(A+1,B-p).                    \tag{4}
\]

Coefficients outside their strict supports are zero, so no eligibility
indicator is needed in this expression.

To exclude coefficient indices `k<=A-2`, use

\[
k(p+1)\le(A-2)(p+1)<Ap+B.
\]

The difference in the last inequality is
`2p+B-A+2 >= 2(p-A)+3 > 0`. Likewise, for `k>=A+2`,

\[
k(p-1)\ge(A+2)(p-1)>Ap+B,
\]

whose last difference is `2p-A-2-B >= 2(p-A)-1 > 0`.
The inequalities `n<p^2` and `p` not dividing `n` follow just as above.
This proves (4).

### A general parity-compatible coefficient obstruction

The adjacent coefficient indices `A-1,A+1` are odd. Their offsets both
have parity `B+1`. Consequently the proved odd-kernel sign theorem gives

\[
\boxed{
(-1)^{B+1}v_p(c(Ap+B))
\ge(-1)^{B+1}C(A,B).
}                                                         \tag{5}
\]

In particular, if the right side is positive, it is at least one and
the original equality is excluded. This is a conditional all-coefficient
theorem; it does not assert the sign condition for every `A,B`.

For the dyadic family in section 1, `B` is even and the central coefficient
is `-C(a,b)`. Thus, if `C(a,b)>0`, the weaker condition `p>qa` already gives

\[
v_p(c(n))\le-C(a,b)\le-1.                                 \tag{6}
\]

The neighboring aliases reinforce that negative valuation. Exact equality
with the central coefficient is not asserted under this weaker condition.

### A weaker support-isolation condition when exact equality is wanted

For odd coefficient indices, the support theorem gives

\[
h(A-1)\le A/2-1,\qquad h(A+1)\le A/2.
\]

Since `p>A>|B|`, the adjacent offset magnitudes are `p+B` and `p-B`.
Therefore both adjacent coefficients vanish if, in addition to `p>A`,

\[
\boxed{p\ge A/2+\max(-B,B+1).}                            \tag{7}
\]

This is a sufficient support bound, not an exact characterization.
Together with `p>A`, it gives the exact central coefficient even when
another strict band is eligible. In the dyadic family it therefore
recovers (2) under a potentially smaller prime bound than (1).

The condition `p>A` is separate and must not be dropped from (7).

## 3. A broader endpoint theorem with no restriction on the odd part

Let

\[
A=2^s u,\qquad u\text{ odd},\qquad s\ge2\text{ even},
\]

and let `p>A` be prime. Write `H=h(A)` for the exact support endpoint.
For either orientation,

\[
\boxed{
\lambda(A)v_p(c(Ap\pm H))\ge1.
}                                                         \tag{8}
\]

The prime `p` does not divide either index, so both are excluded from
the original fixed-point equality. If `u>1`, the same conclusion holds at

\[
\boxed{Ap\pm(H-2).}                                      \tag{9}
\]

There is no primality restriction on the odd part `u`. This is an
explicit unrestricted family theorem derived from existing results,
not an assertion that every remaining input belongs to the family.

### Proof

Put `r=Omega(u)`. The descending-prime-factor formula gives

\[
H=(2^s-1)u+h(u),\qquad h(u)\equiv r\pmod2.
\]

The parity statement includes `u=1`, where both sides are zero. Therefore

\[
H\equiv r+1\pmod2,\qquad
(-1)^{H+1}=(-1)^r=\lambda(A),
\]

where the final equality uses even `s`. At either endpoint the central
coefficient is exactly `lambda(A)`. Formula (5) now proves (8), because
both neighboring odd aliases have the same orientation.

If `u>1`, the largest prime factor of `A` exceeds two and `Omega(A)>=2`.
The reviewed protected-second-offset theorem gives

\[
\lambda(A)C(A,\pm(H-2))\ge1.
\]

Its offsets have the same parity as `H`. Moreover `H>=10`, so `H-2>0`.
Apply (5) again to obtain (9). In all cases `0<|B|<A<p`, so `p` is
absent from the ordinary numerator index, as required.

If `Omega(u)` is odd, `lambda(A)=-1`, and all displayed `c`-values are
nonintegral. If `Omega(u)` is even, the theorem gives a positive external
prime valuation and proves nonfixedness; nonintegrality is not inferred
from that positive coordinate.

### The especially simple prime-times-power-of-four family

Take `a=4^t`, `t>=1`, and odd primes `q,p` with `p>qa`. For

\[
n=q(ap\pm(a-1))\pm1,
\]

with independent choices of the two signs, formula (6), or equivalently
(8)-(9) with `A=qa`, gives

\[
\boxed{v_p(c(n))\le-1.}
\]

Indeed `C(a,+/-(a-1))=1`, and
`h(qa)=q(a-1)+1`. This family needs only `p>qa`, rather than the stronger
strict-band isolation condition. It includes the earlier four
`20p+/-14,20p+/-16` forms at their applicable primes. No claim of a new
global formula or a Lean formalization is made.

### Why the parity assumption matters

At `A=8,p=11,B=7`, the original index is `n=95`. There are two nonzero
aliases:

\[
C(8,7)=-1,\qquad C(9,-4)=1,
\]

and therefore `v_11(c(95))=0`. This exact example has `p>A` and a nonzero
endpoint coefficient, but `v_2(A)=3` is odd. It refutes removing the
even-two-adic-exponent condition from (8), or replacing the sign hypothesis
in (5) by mere nonzero central coefficient.

## 4. What actual maximality adds for general coefficients

Now use the actual denominator multiset of an even original root `n`.
Let `M` be its largest child. Its owning neighbor has the form `m=qM`,
where `q` is the smallest prime factor of `m`; in particular `q` is an
odd prime and `q<=P^-(M)`. Write the other neighbor as `m+2epsilon`,
so `n=m+epsilon`.

Every prime factor `r` of that other neighbor satisfies

\[
\boxed{r\ge q+2.}                                        \tag{10}
\]

Indeed `(m+2epsilon)/r` is either one or a proper divisor child and hence
is at most `M`. Thus `(r-q)M>=2epsilon`. Since `M>=3`, this forces
`r>=q`. Equality is impossible because `q` does not divide `qM+2epsilon`.
Both primes are odd, giving (10).

Suppose more generally that `M=ap+b`, where `a` is even, `b` is odd,
`|b|<a`, and `gcd(a,b)=1`. A direct kernel calculation gives

\[
\boxed{
C(qa,qb+\epsilon)=-C(a,b)
-\sum_{\substack{h\mid\gcd(a,qb+2\epsilon)\\h>1}}
C\!\left(\frac{qa}{h},\frac{qb+2\epsilon}{h}\right).
}                                                         \tag{11}
\]

The own branch has `gcd(qa,qb)=q`. The opposite gcd is odd and coprime
to `q`, so its divisors lie in `a` exactly as displayed. Each such `h`
is an actual quotient for the opposite neighbor, and its associated
child is greater than one. Hence every prime factor of `h` is at least
`q+2`; in particular `h>=q+2`.

There are two useful exact consequences:

- For `a=2^s q^t`, `s>=1,t>=0`, and `gcd(a,b)=1`, the residual gcd is
  one without requiring maximality. Section 1 and the refinements of
  section 2 therefore extend to this `a`. For `t>0`, the coprimality
  hypothesis is essential: it excludes extra powers of `q` in the own
  gcd. The dyadic endpoint formulas of section 1.3 do not extend merely
  by substituting such an `a`.
- Under actual maximality, if every prime factor of `a` is at most `q`,
  then (10) forces the residual gcd to be one. This permits arbitrary
  `q`-smooth even coefficients `a`, still with `gcd(a,b)=1`. Consequently
  the same exact valuation follows under (1), and the same positive
  `C(a,b)` obstruction follows under `p>qa`.

This is a genuine use of the two actual neighboring divisor ideals.
It classifies the possible opposite correction instead of assuming
that different children have disjoint prime supports. When `a` has
prime factors exceeding `q`, (11) can still contain nonempty correction
terms; no sign or noncancellation theorem for that unrestricted sum
has been established.

## 5. Actual H2 examples and verification scope

The parameters

\[
s=3,\quad a=8,\quad q=3,\quad p=61,\quad b=7
\]

give `M=495` and owning neighbor `qM=1485=3^3*5*11`.
Both `1483` and `1487` are prime, so the two roots `1484` and `1486`
are actual H2 inputs with maximum child `495`. At each root,

\[
v_{61}(c(n))=1,\qquad61\nmid n.
\]

The example `n=358`, with neighbors `357=3*7*17` and `359` prime,
comes from `a=4,q=3,p=29,b=3,epsilon=1`. It is H2 and has
`v_29(c(358))=-1`, illustrating the nonintegral power-of-four family.

An actual H2 instance of the more general smooth-coefficient extension
is `a=12,q=5,p=67,b=1,epsilon=1`. Here `M=805` is the maximum child,
the neighbors are `4025=5^2*7*23` and the prime `4027`, and
`v_67(c(4026))=3`. The coefficient `12` is `5`-smooth but has an odd
prime factor different from `q`, so this case uses the actual-maximality
extension as stated.

`verify_max_band.py` independently compares selected exact-boundary,
weaker-support, reinforcing-alias, cancellation, and H2 examples against
the original scalar proper-divisor recurrence. It also checks the finite
algebraic kernel identities and endpoint signs at declared small
parameter values. These checks audit the written deductions and their
boundaries; they do not establish another consecutive interval.

The completed checks are 496 dyadic identities, 600 coprime `q`-power
extension identities, 756 general primitive identities, 14 selected
scalar boundary cases, and 70 scalar endpoint cases. All passed, with
the complete records in `max_band_checks.json`. The scalar implementation
uses literal proper-divisor enumeration and imports no earlier evaluator.

Reproduce from the repository root:

```sh
python research/oeis-2026-12-01/a277439/max_band_rigidity_track/verify_max_band.py
```

The separate agent's completed [INDEPENDENT_REVIEW.md](INDEPENDENT_REVIEW.md)
reviews the general endpoint proof, prime-companion identity, strict
isolation boundaries, and weaker sign and support bounds. Its independent
forward-propagation audit checks 22 targeted scalar cases and two
overbroad failures, with outputs in `independent_scalar_audit.json`.
The root separately reviewed the actual-maximality residual-gcd and
smoothness deduction in section 4. None of these written results is
being labeled as a new Lean theorem.

## Remaining gap

These results control complete global prime coordinates in parameter
classes where the central kernel sign agrees with every possible
adjacent alias, or where actual maximality removes the opposite branch.
They do not prove that an arbitrary non-twin root has a largest child
with the required primitive, smooth, or dyadic coefficient representation
and a sufficiently large prime. They also do not prove nonvanishing of
the remaining opposite sum in (11). Those are additional existence and
noncancellation obligations; none is assumed here.

There is also a concrete limit on a purely large-prime existence claim.
Every family above uses `n<p^2`, hence a witnessing prime above `sqrt(n)`.
But at the actual H2 root `n=26`, the exact denominator is `S(26)=27/32`.
Its only nonzero prime coordinates are at 2 and 3. Thus a proof for every
root cannot simply assert the existence of a witnessing prime in the
large-prime regime used here. Lower prime sources or another reduction
must also be handled.
