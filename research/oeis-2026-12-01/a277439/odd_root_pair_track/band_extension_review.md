# Seven bands: the only surviving coordinate cancellation is a triple pair

1 December 2026. This independently audits the proposed boundary failure
at `n=568,p=31` and proves a structural replacement for the failed
seven-band empty-support rule. **A277439 remains open.** The underlying
global alias formula and its kernel coefficients are previously proved
results, not new identities claimed here.

The coordinating researcher independently reviewed and accepted the
complete proof: the kernel list and source/alias exclusions, each
cofactor identity, all six strict inequalities including `p=11`, the
uniform family for `p≥19`, and the automatic consequence for composite
`M≥2403`. This is a reviewed written mathematical result, not a
Lean-certified module.

The starting point is
[`../neighbor_descent_track/UNIT_REDUCTION.md`](../neighbor_descent_track/UNIT_REDUCTION.md),
section 2: below five prime bands, and with both original neighbors
smaller than `p²`, any nonempty support of nonzero individual
`p`-coordinates survives in the complete denominator product. The same
empty-support conclusion is false below seven bands. The exact new
exception can nevertheless be classified.

## 1. Statement of the seven-band classification

Let `n>2` be even, let `A` be its nonempty actual set of proper divisors
greater than 1 of `n−1` or `n+1`, and put `M=max A` and
`S=D(n−1)D(n+1)`. Let `p≥11` be prime and assume

\[
M<7p,\qquad n+1<p^2.
\tag{1}
\]

Define the following thirteen positions and their weights:

| Positions | Individual p-coordinate |
| --- | ---: |
| `p,3p,5p` | `+1` |
| `2p−1,2p+1` | `−1` |
| `4p−1,4p+1` | `−1` |
| `4p−3,4p+3` | `+1` |
| `6p−1,6p+1` | `−2` |
| `6p−3,6p+3` | `+1` |

Write `T_p^(7)` for their union. Then

\[
\boxed{
v_p(S)=0
\iff
\left\{
\begin{array}{l}
A\cap T_p^{(7)}=\varnothing,\quad\text{or}\\[2pt]
A\cap T_p^{(7)}=\{2p+\varepsilon,6p+3\varepsilon\}
\ \text{for one }\varepsilon\in\{-1,1\}.
\end{array}
\right.
}
\tag{2}
\]

In the second case both selected indices belong to the same neighboring
divisor ideal, and the second is exactly three times the first. Their
individual coordinates are `−1,+1`. The assertion is cancellation of
one prime coordinate; their rational product need not be one.

## 2. Complete individual-coordinate list

Use the reviewed global alias identity from
[`../independent-track/global_kernel_review.md`](../independent-track/global_kernel_review.md):

\[
v_p(c(x))=\sum_{r\ge1,\ p^r\le x}
\sum_{a(p^r-1)<x<a(p^r+1)}C(a,x-ap^r).
\]

For odd `x<7p` and `p≥11`, no source `p^r`, `r≥2`, is possible.
Any alias with `a≥8` has lower endpoint at least
`8(p−1)≥7p>x`, so only `a=1,…,7` occur.

Put `t_j=z^j+z^(−j)` and `P_a(z)=sum_b C(a,b)z^b`. The already
established kernel recurrence gives

\[
\begin{aligned}
P_1&=1,\\
P_a&=1-t_1\quad(a=2,3,5,7),\\
P_4&=1-t_1+t_3,\\
P_6&=1-3t_1+t_1(t_2+t_3)
     =1-2t_1+t_2+t_3+t_4.
\end{aligned}
\]

At odd `a`, the offset `x−ap` is even, leaving only the central
sources `p,3p,5p`; `7p` lies outside the strict range. At even `a`, the
offset is odd, giving exactly the displayed coefficient-2, 4 and 6
positions. Thus the table is complete, including
`C(6,±1)=−2` and `C(6,±3)=+1`. No unlisted alias or higher prime-power
source is being discarded.

## 3. Arithmetic restrictions on coexistence

Every selected index is odd and has an odd cofactor at least three.
For two selected positions `d,e`, write their owning neighbors as `rd`
and `se`. Then

\[
rd-se=\delta,\qquad r,s\ge3\text{ odd},
\qquad\delta\in\{0,-2,2\}.
\tag{3}
\]

Each owning neighbor is less than `p²`. The case `δ=0` means the same
neighbor; the two original neighbors are distinct and their odd
divisor ideals are disjoint.

### Sources cannot coexist with another coefficient block

If any source `p,3p,5p` is selected, divisor closure selects `p`.
Consider a noncentral selected position `d=ap+b` from the table. Here
`a∈{2,4,6}`, `b∈{±1,±3}`, with `|b|=3` available only for `a≥4`.

If `p` and `d` divide the same neighbor, their coprimality forces that
neighbor to be at least `pd>p²`, impossible. If they divide opposite
neighbors, the latter is `rd+δ`, where `δ=±2`, so

\[
p\mid rb+\delta.
\]

This integer is nonzero. For `|b|=1`, its absolute value is bounded by

\[
r+2<\frac{p^2}{2p-1}+2<p.
\]

For `|b|=3`, it is bounded by

\[
3r+2<\frac{3p^2}{4p-3}+2<p.
\]

These strict inequalities hold for every `p≥11`; after clearing the
positive denominators their differences are respectively
`p²−5p+2` and `p²−11p+6`. The latter is still positive at `p=11`.
Thus no source can coexist with any noncentral block.

### Coefficients 2 and 4 cannot coexist

This is the old five-band argument, retained explicitly. For
`d=2p+ε` and `e=4p+t`, equation (3) gives

\[
(r-2s)d=s(t-2\varepsilon)+\delta.
\]

The left coefficient is odd and nonzero, so its absolute value is at
least `d≥2p−1`. The right side is at most

\[
5s+2<\frac{5p^2}{4p-3}+2<2p-1.
\]

The last inequality is equivalent to `3p²−18p+9>0`, which holds for
`p≥11`.

### Coefficients 4 and 6 cannot coexist

For `d=4p+t` and `e=6p+u`, with `t,u∈{±1,±3}`, equation (3) gives

\[
(2r-3s)d=s(2u-3t)+2\delta.
\]

Again the left coefficient is odd and nonzero. The left absolute value
is at least `4p−3`, whereas the right absolute value is at most

\[
15s+4<\frac{15p^2}{6p-3}+4<4p-3.
\]

The final inequality is equivalent to `9p²−54p+21>0`, valid for
`p≥11`. This is the new exclusion between the two higher blocks.

### Coefficients 2 and 6 can coexist only in the claimed triple pair

For `d=2p+ε` and `e=6p+u`, equation (3) gives

\[
(r-3s)d=s(u-3\varepsilon)+\delta.
\tag{4}
\]

If `r−3s` is nonzero, it is even, so the left absolute value is at
least `2d≥4p−2`. But the right absolute value is at most

\[
6s+2<\frac{6p^2}{6p-3}+2<4p-2,
\]

whose last strict inequality is equivalent to
`18p²−36p+12>0`. Hence `r=3s`.

Now `u−3ε` is even. If nonzero, `|s(u−3ε)|≥6>|δ|`, contradicting
(4). Therefore

\[
u=3\varepsilon,\qquad\delta=0,\qquad e=3d.
\tag{5}
\]

Conversely, selecting `e=6p+3ε` automatically selects its proper
divisor `d=2p+ε`. Both belong to the same neighbor. Thus this is an
actual, unavoidable divisor-closure pattern when that coefficient-6
position is present.

### At most one position from each individual coefficient block occurs

Take distinct `d=ap+t`, `e=ap+u` in one of the blocks `a=2,4,6`.
Equation (3) gives

\[
(r-s)d=s(u-t)+\delta.
\]

If `r=s`, then `|s(u−t)|≥6>|δ|`, impossible. Otherwise `r−s` is an
even nonzero integer, so the left absolute value is at least
`2d≥4p−2`. The offset difference is at most six, and both indices
are at least `2p−1`, so the right absolute value is bounded by

\[
6s+2<\frac{6p^2}{2p-1}+2<4p-2.
\]

The final inequality is equivalent to `2p²−12p+4>0`, again valid
for `p≥11`. This proves the assertion for all three blocks at once.

## 4. Completion of the classification and the endpoint p=11

If a source occurs, only positive source coordinates remain. If a
coefficient-4 position occurs, it is the sole nonzero position. If
`6p±1` occurs, it has coordinate `−2` and cannot coexist with a
coefficient-2 position. If `6p±3` occurs, divisor closure forces the
unique coefficient-2 partner in (5), with sum `+1−1=0`. Finally, a
coefficient-2 position without its triple has coordinate `−1` and no
other nonzero coordinate. These alternatives prove (2).

Every polynomial used above is increasing and positive for `p≥11`.
For an explicit boundary audit, the strict bounds at `p=11` are:

| Bound | Left side | Right side |
| --- | ---: | ---: |
| Source, offset 1 | `163/21` | `11` |
| Source, offset 3 | `445/41` | `11` |
| Coefficients 2 and 4 | `687/41` | `21` |
| Coefficients 4 and 6 | `689/21` | `41` |
| Coefficients 2 and 6, unequal cofactors | `284/21` | `42` |
| Within one coefficient block | `256/7` | `42` |

All are strict. The theorem has no unverified small-prime exception
inside its stated range. It makes no claim for primes below 11.

## 5. Independent failure certificate and an infinite family

At `n=568,p=31`, the neighbors and the complete selected set are

\[
567=3^4\cdot7,\qquad569\text{ prime},
\qquad A=\{3,7,9,21,27,63,81,189\}.
\]

This is genuine H2. Also `M=189<7·31` and `n+1=569<31²`. Independent
literal rational arithmetic gives

\[
v_{31}(c(63))=-1,\qquad v_{31}(c(189))=1,
\]

and zero at all other direct children. Thus `v_31(S)=0` despite
nonempty individual coordinate support. The exact product is

\[
S(568)=\frac{223090659596439693513}{11032761073664000000}\ne1.
\]

The family behind this failure is uniform. For every prime `p≥19`,
every `ε∈{−1,1}`, and either even root

\[
n=9(2p+\varepsilon)\pm1,
\tag{6}
\]

the hypotheses (1) hold: every odd proper divisor is at most
`(n+1)/3≤6p+11/3<7p`, while

\[
n+1\le18p+11<p^2
\]

because `p²−18p−11>0` for `p≥19`. Both positions `2p+ε` and
`6p+3ε` divide the displayed neighbor `9(2p+ε)`. By (2) they are
the complete nonzero coordinate support. Therefore

\[
v_p(S(n))=0,
\qquad
v_p\!\left(D(9(2p+\varepsilon))\right)
=C(2,\varepsilon)+C(6,3\varepsilon)=-1+1=0.
\tag{7}
\]

The other neighbor has zero `p`-coordinate as well. These statements
include the proposed `p≥29` divisor-product family. The roots in (6)
are not all claimed to be H2: other primes may put some of them in H1.
The fixed certificates at `n=350,p=19` and `n=568,p=31` are H2.

## 6. Consequence under a genuine unit hypothesis

For a hypothetical even unit root with composite maximum `M≥2403`,
every prime `p>M/7` automatically satisfies (1). Indeed the neighbor
owning `M` is `qM`, with `q≤sqrt(M)`, so

\[
n+1\le M\sqrt M+2<\frac{M^2}{49}<p^2.
\]

To justify the strict middle inequality, use

\[
\frac{M^2}{49}-M\sqrt M
=\frac{M\sqrt M(M-2401)}{49(\sqrt M+49)}
>\frac{M(M-2401)}{98}>2.
\]

Thus equality `S=1` forces, for every such prime, either no nonzero
individual coordinate support or exactly the triple pair in (2).
In particular, a selected `2p±1` must bring its selected multiple
`3(2p±1)`, while selected sources, all coefficient-4 positions, and
the positions `6p±1` are forbidden.

This is a valid equality-dependent extension of the five-band
restriction. It does not yield a smaller original unit root: the two
terms in a triple pair cancel only in the selected prime coordinate,
and their remaining coordinates need not cancel. The exact failure
at 568 shows why discarding that pair as a rational unit would be an
invalid further step.

## 7. Reproduction

Run:

```sh
python research/oeis-2026-12-01/a277439/odd_root_pair_track/verify_band_extension.py
```

The independently written script builds literal canonical fractions
for the three declared original roots `(n,p)=(64,11),(350,19),(568,31)`;
checks the two divisor products `9(2·29±1)`; reconstructs the complete
kernel polynomials for coefficients 1 through 7; and audits all strict
inequalities at `p=11`. It evaluates 55 canonical rational states.
The full result is [`band_extension_audit.json`](band_extension_audit.json).

The proof of the all-index classification is the argument above. These
finite checks audit its transcription and the prescribed examples;
they do not constitute a conjecture scan or a solution of A277439.
