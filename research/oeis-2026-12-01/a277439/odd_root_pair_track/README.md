# Odd original roots and the paired dyadic height

**2 December update:** the H2-only positive-height inequality left open
in this historical note is now disproved, at n=1405 and n=243587. The
latter also has zero ordinary two-adic coordinate. See the independently
reviewed [failure certificates](../odd_height_h2_continuation/README.md).
The two large H2 embeddings below have now been evaluated and have
positive heights; they do not rescue the universal sign assertion.

1 December 2026. **The original theorem remains unproved.** This track
tests whether the two even neighboring divisor products at an odd root
admit a useful height inequality. It records an independently verified
failure of the unrestricted inequality, two failures of possible local
induction steps, and the precise remaining H2-only question. No original
conjecture interval was scanned and no new Lean theorem is claimed.

A later narrow review in this same track proves a distinct new result:
[`band_extension_review.md`](band_extension_review.md) classifies exactly
the possible coordinate cancellation in the next seven prime bands for
even actual roots. The only nonempty zero-coordinate pattern is the
divisor-closed pair `2p±1,3(2p±1)`, under its explicit size hypotheses.

## 1. The proposed invariant

Use the integral multiplicative basis proved in
[`../integer_relation_track/README.md`](../integer_relation_track/README.md):
the positive rationals `2,c(p)`, with `p` an odd prime, form a basis of
the positive rational multiplicative group. Define its integer-valued
additive coordinate `T` by

\[
T(2)=1,\qquad T(c(p))=0\quad(p\text{ odd prime}).
\]

Put `H(p)=T(p)`, `t(n)=T(c(n))`, and `U(m)=T(D(m))`. The exact recurrences
are

\[
\begin{aligned}
H(2)&=1,\\
H(p)&=U(p-1)+U(p+1)\quad(p\text{ odd prime}),\\
U(m)&=\sum_{1<d<m,\ d\mid m}t(d),\\
t(n)&=\sum_{p\mid n}v_p(n)H(p)-U(n-1)-U(n+1).
\end{aligned}
\]

The scalar recursion is well founded: every proper divisor used to
define `H(p)` is smaller than `p`. This invariant is not the ordinary
two-adic valuation and is not an Archimedean logarithm.

The new parity-specific candidate was

\[
T(S(n))=U(n-1)+U(n+1)>0\qquad(n>2\text{ odd}),
\qquad S(n)=D(n-1)D(n+1).
\tag{1}
\]

The earlier sign failures at even H2 roots 26 and 18230 did not by
themselves decide (1). A proof of (1) would imply `S(n)≠1` at odd roots.

## 2. The unrestricted odd-root inequality is false

The separate prime-power test in
[`../prime_power_residual_track/`](../prime_power_residual_track/)
found

\[
t(3^9)=t(19683)=10.
\]

Since `H(3)=1`, it follows that

\[
T(S(19683))=9-10=-1.
\tag{2}
\]

An independent computation here builds the canonical rational values as
literal `Fraction` objects, factors the resulting numerators and
denominators completely, and constructs the prime weights by triangular
elimination of the odd-prime columns. It gives

\[
U(19682)=-234,\qquad U(19684)=233,
\]

and hence confirms (2). The full rational value, its 41 nonzero ordinary
prime exponents, and all required prime weights are preserved in
[`height_failures_audit.json`](height_failures_audit.json). The script
audits each defining odd-prime basis equality. The entire declared test
set and the dyadic identity below require only 296 canonical rational
states and 55 prime weights.

At the small odd root 3, `S(3)=2` has height 1. Thus neither fixed strict
sign works on all odd roots. This does not refute the original statement:
both displayed products are nonunit.

**The failure (2) is H1.** Indeed

\[
19682=2\cdot13\cdot757,\qquad 757^2>19684.
\]

Consequently (2) does not decide the restriction of (1) to the remaining
H2 case. Keeping that distinction is necessary: H1 already has a
separate large-prime argument.

For completeness, replacing this height by real size is also not an
unrestricted odd-root proof. One of the initially declared roots gives
the exact comparison

\[
S(165)=\frac{4866290}{1275989841}<1,
\qquad T(S(165))=32.
\]

This comparison is made on the literal fraction; it is not inferred
from the sign of `T`. This root is H1 as well.

## 3. Exact pairing and its remaining inequality

For `m=2^a u`, with `u` odd, put

\[
E(m)=\prod_{\substack{d\mid u\\1\le d<u}}c(2^{a+1}d).
\]

For `u=1` this is an empty product. Partitioning the proper divisors of
`2m` into those dividing `m`, the divisor `m` itself, and the new highest
dyadic layer gives

\[
D(2m)=c(m)D(m)E(m).
\tag{3}
\]

The harmless endpoint `m=1` uses `c(1)=D(1)=1`. Applying (3) twice and
substituting the canonical recurrence for `c(m)c(m+1)` gives

\[
\boxed{
S(2m+1)=
\frac{m(m+1)E(m)E(m+1)}{D(m-1)D(m+2)}.
}
\tag{4}
\]

This is a dyadic-layer form of the quotient-2 identity already proved
in
[`../independent-track/dyadic_elimination.md`](../independent-track/dyadic_elimination.md),
section 5; it is not a newly discovered transform. The current literal
rational audit checks (3) and (4) at exactly the declared odd roots.

In height coordinates the needed inequality becomes

\[
T(m)+T(m+1)+T(E(m))+T(E(m+1))
>U(m-1)+U(m+2).
\tag{5}
\]

Even under the original H2 assumption, no argument for (5) has been
obtained. H2 bounds the prime factors of `2m` and `2m+2`. It supplies no
corresponding bound on the neighboring factors introduced by the
terms of `E(m),E(m+1)`, and it does not restore the original two-apart
pair at the arguments `m−1,m+2`. Thus a smaller-index assertion for
original roots cannot be applied directly to the right side of (5).

## 4. Two local induction steps fail, including under H2 parents

### Even terms need not have positive height

The algebraically chosen example `2170=2·5·7·31` gives

\[
T(2170)=1+2+4+12=19.
\]

Its neighbors factor as

\[
2169=3^2\cdot241,\qquad2171=13\cdot167.
\]

Odd-prime terms have zero height, so

\[
U(2169)=t(3)+t(9)+t(241)+t(723)=0-2+0+24=22,
\qquad U(2171)=0.
\]

Therefore

\[
\boxed{t(2170)=-3.}
\tag{6}
\]

The independent literal rational calculation is

\[
c(2170)=
\frac{68746612834531832026104013764366958592}
{11119358200746779672733}.
\]

### Pairing an odd term with its double need not fix the sign

Exact canonical arithmetic gives

\[
t(165)=-23,\qquad t(330)=10,
\qquad T(c(165)c(330))=-13,
\tag{7}
\]

with

\[
c(165)c(330)=\frac{200301624539283456}{2079233}.
\]

Hence both proposed local rules, `t(even)>0` and
`t(u)+t(2u)≥0`, fail. The auxiliary even divisor-product rule also fails:
the same declared dependency closure gives `U(330)=−6`.

### An H2 parent does not exclude these bad local terms

The previously proved support embedding extends to even `L≥4`:

\[
n=L(2L-3)^2-1,
\qquad
n-1=(L-2)(2L-1)^2,
\qquad
n+1=L(2L-3)^2.
\tag{8}
\]

Now `n` is odd and both neighbors are composite. Every prime factor of
the upper neighbor is at most `2L−3`, whose square is below `n+1`.
Every prime factor of the lower neighbor is at most `2L−1`, whose
square is below `n−1<n+1`. Thus (8) is an actual odd H2 root. Every
divisor of `L` greater than 1 is a proper direct child of `n+1`.

In particular, any finite set of indices greater than 1 can be embedded
as direct children of an odd H2 root: choose an even common multiple
`L≥4` and apply (8). This assertion concerns inclusion, not equality of
the full selected support with the prescribed set.

Taking `L=4340` gives the odd H2 root `326760027859`, containing the
negative-height even child `2170`. Taking `L=330` gives the odd H2
root `142444169`, containing the pair `165,330` with negative total
height. The script verifies only the factorizations, strict square
bounds, inclusion of the specified children, and their exact values.
It does **not** evaluate either large full parent product.

These embeddings rule out transferring a childwise positivity rule
from the H2 property of the parent. They do not disprove the full
H2-pair inequality: the remaining children may compensate.

## 5. Five specified H2 tests, with no sign theorem inferred

For every integer `k≥3`,

\[
n=2k^2-1,
\qquad n-1=2(k-1)(k+1),\qquad n+1=2k^2
\]

is an odd H2 root: all own primes are at most `k+1`, and
`(k+1)^2<2k^2=n+1`. The four first parameters below were selected from
previous term/divisor-height obstructions. The final parameter
`k=3^9` specifically transfers the failure (2) into this automatic
H2 construction. No other parameters were searched.

| k | Odd H2 root n | U(n−1) | U(n+1) | T(S(n)) |
| ---: | ---: | ---: | ---: | ---: |
| 27 | 1457 | 167 | −131 | 36 |
| 99 | 19601 | 986 | −253 | 733 |
| 711 | 1011041 | 13108 | −8875 | 4233 |
| 723 | 1045457 | 7784 | −5068 | 2716 |
| 19683 | 774840977 | 1088356 | −408370 | 679986 |

The pure integer scalar recurrence evaluates 14,340 required term
states and 923 prime-weight states for all five rows. It computes no
conjecture prefix. All five heights are positive, which leaves the
restricted candidate alive on these tests but supplies no proof of
(5). In particular, the known negative global odd-pair height is not
preserved by this H2 embedding.

## 6. Reproduction and scope

From the repository root:

```sh
python research/oeis-2026-12-01/a277439/odd_root_pair_track/verify_height_failures.py
python research/oeis-2026-12-01/a277439/odd_root_pair_track/h2_square_probe.py
```

The first script is independent of the originating scalar evaluator:
it starts from literal canonical fractions, factors them exactly, and
eliminates odd-prime basis columns. It confirms the decisive failure
(2), the local failures (6)–(7), and the original paired identity.
The second script saves the five declared H2 scalar tests in
[`h2_square_probe_results.json`](h2_square_probe_results.json).

The unrestricted height shortcut is disproved. The H2-only paired
inequality remains unproved and is not being used as evidence for the
canonical main theorem. No counterexample to A277439 is claimed.
