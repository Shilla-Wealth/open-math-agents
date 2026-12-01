# Binary odd nonintegrality: capacity bands and a conditional descent

Date: 2026-12-01. **The proposed binary theorem and A277439 remain unproved.**

The target of this pass is the sufficient assertion that every nonempty
product of distinct odd-index terms `c(d)`, `d>=3`, is nonintegral. This
would settle both parities of the original problem, as explained in the
frozen `integrality_track/README.md`.

This pass derives an additional exact capacity formula and an
integrality-preserving descent under an explicit disjoint-completion
hypothesis. It identifies a concrete obstruction to inferring that
hypothesis from the prime-band constraints alone. A targeted compression
attempt using the saved odd unit relation did not yield a counterexample.
No consecutive or MILP-prefix bound was extended.

## 1. The next odd prime band

Let `A` be a finite set of distinct odd indices in `[3,N]`, and let
`x_k=1` for `k` in `A`, zero otherwise. For an odd prime `p>=5` with
`N<5p`, the exact coordinate is

\[
\begin{aligned}
v_p\left(\prod_{k\in A}c(k)\right)
={}&x_p+x_{3p}
-x_{2p-1}-x_{2p+1}\\
&-x_{4p-1}-x_{4p+1}
+x_{4p-3}+x_{4p+3}.
\end{aligned}
\]

Thus an integral binary product must satisfy

\[
x_{2p-1}+x_{2p+1}+x_{4p-1}+x_{4p+1}
\le x_p+x_{3p}+x_{4p-3}+x_{4p+3}.
\]

When `N<3p`, this reduces to the previously established upper-band rule.
Beyond that range, a negative contribution need not be compensated by
selecting `p` itself. The nearby indices `4p-3` and `4p+3` can contribute
positively, as can the ordinary source `3p`.

### Proof

Use the reviewed global centered-kernel identity. Since `p>=5` and the
root index `k<5p<=p^2`, only the first prime-power source can contribute.
For odd `k<5p`, the band inequality permits only `a<=5`. Indeed,
`k<=5p-2`, whereas `a>=6` would imply
`a(p-1)>=6p-6>=5p-2`, contradicting the strict lower band boundary.

The relevant small centered-kernel values are:

| Coefficient `a` | Offsets relevant to odd `k` | Values |
| --- | --- | --- |
| 1 | 0 | 1 |
| 2 | -1, 1 | -1, -1 |
| 3 | -2, 0, 2 | 0, 1, 0 |
| 4 | -3, -1, 1, 3 | 1, -1, -1, 1 |
| 5 | -4, -2, 0, 2, 4 | 0, 0, 1, 0, 0 |

They follow immediately from the defining divisor recurrence for `C`.
The central `a=5` value would occur at `k=5p`, outside the strict bound.
Summing the remaining entries gives the formula. The assumption `p>=5`
is necessary for this derivation: at `p=3`, the extra source `p^2=9`
already lies below `5p`.

This is a written proof, not an additional Lean theorem. The saved script
checks 2,603 individual coordinates against the exact canonical recurrence.

## 2. An exact companion identity and why the next descent is not automatic

For any odd prime `p`,

\[
c(p)c(2p+1)=\frac{2p+1}{2D(2p+2)},\qquad
c(p)c(2p-1)=\frac{2p-1}{2D(2p-2)}.
\]

This follows from `D(2p)=c(2)c(p)=2c(p)` and the original recurrence.
These identities eliminate the prime whose selection is forced in the
upper band, while keeping the complete other neighboring divisor set.

It is false that every such companion block must have a negative 2- or
3-coordinate. The exact example

\[
c(83)c(165)
=\frac{2\cdot3^{12}\cdot5^2\cdot7}{13\cdot41^2}
\]

has positive valuations at both 2 and 3. Its remaining deficiencies are
at 13 and 41.

If the maximum selected index is 165, the formula of section 1 at `p=41`
shows what is needed to compensate the latter deficiency. Selecting 83
and 165 requires at least two of 41, 123, and 161, with further demand
if 81 or 163 is also selected. It does **not** force selection of 41:
the two higher providers 123 and 161 already satisfy that coordinate's
inequality. Additional coordinates must be used to justify any global
descent. This observation does not assert that those choices give an
integral product.

## 3. A valid conditional minimal-counterexample descent

Suppose `A` is an integral binary counterexample with its maximum `M`
as small as possible. Assume additionally that

- `M` is prime;
- `M=2p+1` or `M=2p-1` for an odd prime `p`.

The upper-band rule forces `p` to belong to `A`. Set

\[
R=A\setminus\{p,M\},\qquad
m=\begin{cases}2p+2,&M=2p+1,\\2p-2,&M=2p-1.\end{cases}
\]

Assume there is a finite set `B` of distinct odd indices in `[3,M)` such
that

\[
B\cap R=\varnothing,\qquad
K=2D(m)\prod_{b\in B}c(b)\in\mathbb Z,\qquad K\ge2.
\]

Then a smaller nonempty integral binary product exists, contradicting
minimality. This is a genuine descent with the stated hypotheses.

### Proof

Put `Z=product_{a in A}c(a)`. The prime `M` has valuation exactly one in
`Z`: every other selected index is smaller than `M`, its dependency
sources are also smaller, and `c(M)` has its single source contribution
at `M`. Thus `Z/M` is a positive integer.

The companion identity gives

\[
Z=\frac{M}{2D(m)}\prod_{r\in R}c(r).
\]

Consequently

\[
\prod_{d\in R\cup B}c(d)
=K\,\frac ZM\in\mathbb Z.
\]

Disjointness is what permits the union to remain binary. The product is
at least two, so the union is nonempty. Every index in it is below `M`,
giving the contradiction.

The elementary special case `B` empty applies whenever `2D(m)` is an
integer at least two. Neither that integrality condition nor the general
disjoint-completion condition has been proved for every possible maximum.
The argument also does not address composite maxima or prime maxima
without the required prime companion.

## 4. The mixed-parity unit relation supplies a completion, but not disjointness

At `M=47`, the forced prime is `p=23` and `m=48`. The known exact identity

\[
c(13)c(16)c(24)c(25)=1
\]

supplies the odd completion `B={13,25}`. Explicitly,

\[
c(13)c(25)=\frac{25}{9216},\qquad
D(48)=\frac{42467328}{25},\qquad
2D(48)c(13)c(25)=9216.
\]

Thus a hypothetical minimal integral set with maximum 47 would be
excluded by section 3 if its remaining selected terms avoided 13 and 25.

But the prime-band constraints alone do not guarantee that avoidance.
Consider the binary set

\[
A_0=\{13,23,25,47\}.
\]

It satisfies every upper-band capacity inequality with `47<3p`. In fact
its complete product is

\[
\prod_{d\in A_0}c(d)
=\frac{47\cdot625}{9216^3}
=\frac{47\cdot5^4}{2^{30}3^6}.
\]

Every prime-integrality condition at `p>=5` holds. Nevertheless the
completion `B={13,25}` overlaps its remaining set in both elements.

This is a counterexample to inferring the needed disjointness merely
from those prime-coordinate constraints. It is **not** a counterexample
to binary odd nonintegrality: the 2- and 3-valuations are negative.
A successful completion descent must use those remaining coordinates,
find a different completion avoiding the selected terms, or provide a
valid way to remove the duplicate factors. None was obtained here.

## 5. Targeted attempt to compress the large odd unit relation

The saved positive odd unit relation has 31 indices through 723 and very
large multiplicities. Its exact valuation sums were reverified. This pass
formed 55 distinct nonempty binary seeds from its multiplicity bit layers
and threshold sets, then added the three explicit seeds

\[
\{13,25\},\quad\{13,23,25,47\},\quad\{83,165\}.
\]

The allowed single repair was either one new odd term or a prime companion
block `c(p)c(2p+/-1)`, with the larger index above 723 and at most 5,001.
This stays within the previously unresolved finite prefix and uses no
new MILP run. A block with a negative coordinate absent from every seed
was excluded exactly, because no seed could repair it.

Of 2,729 raw blocks, 352 passed that support test. All 20,416 disjoint
seed/block pairs were checked with integer valuation vectors. None gave
an integral product. This is only a negative result for the specified
one-block compression construction. It does not certify all binary sets
through 5,001 or the unrestricted assertion.

`targeted_bit_repairs.py` also independently verifies the displayed small
identities with the literal `Fraction` recurrence. Its reproducible output
is `targeted_bit_repairs_results.json`.

```sh
python research/oeis-2026-12-01/a277439/odd_binary_theory_track/targeted_bit_repairs.py
```

## Remaining proof obligation

The descent now has a precise sufficient bridge: an integer completion
that preserves distinctness and uses only smaller odd indices. Existence
of a completion is insufficient when it overlaps the selected set.
The next prime band also permits compensation from non-prime indices,
so repeatedly forcing a smaller prime is not a valid substitute. These
gaps remain open; no unrestricted binary theorem or actual counterexample
is claimed.

An independent mathematical review confirmed the five-band formula,
the conditional descent (including its nonemptiness condition), and the
exact completion/overlap example at maximum 47.
