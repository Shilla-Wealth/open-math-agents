# What a unit hypothesis forces in the upper prime bands

Date: 1 December 2026. **No unrestricted induction or descent is obtained.**
The unconditional replacement rules have exact counterexamples in
`README.md`. This note instead starts with the consequences of a genuine
unit hypothesis and derives selection constraints on the actual pair of
neighboring divisor ideals.

Let `n>2` be even, let `A=A_n` be its nonempty actual child set, and set
`M=max A`, `S=S(n)`. Every selected index is odd. A selected divisor of
either neighbor has an odd cofactor at least three. The actual set is
closed under taking divisors greater than one.

## 1. Upper-band companions cannot repair each other

Suppose `M>=49` is composite, and let `p` be an odd prime with `M<3p`.
Then it is impossible for `A` to contain `p` and either of `2p-1,2p+1`.
Consequently

\[
\boxed{v_p(S)=0\quad\Longleftrightarrow\quad
p,2p-1,2p+1\notin A.}
\]

This is stronger than the generic binary capacity equality, which
allows one selected prime to compensate one selected companion. Actual
neighboring ideals cannot realize that repair in this band.

### Proof

Write the neighbor owning the maximum as `qM`, with `q<=sqrt(M)` as
proved in `README.md`. Both neighbors are at most `qM+2`.
If `d=2p+epsilon`, `epsilon=1` or `-1`, is selected, its owning neighbor
has the form `rd`, with odd `r>=3`. We claim `r<p-2`.

For `M>=49`,

\[
\sqrt M<\frac{2M}{9}-\frac53.
\]

To verify the inequality, set `t=sqrt(M)>=7`; after multiplying by 9,
the positive difference is
`2(t-7)^2+19(t-7)+20`. As `p>M/3`, it follows that

\[
qM< M\left(\frac{2M}{9}-\frac53\right)
     <p(2p-5).
\]

Therefore

\[
rd\le qM+2<(p-2)(2p-1)\le(p-2)d,
\]

which proves the claim.

The prime `p` cannot divide `rd`: it divides neither `r` nor `d`.
It cannot divide the opposite neighbor either, because this would require
`p` to divide `r*epsilon+2` or `r*epsilon-2`. These integers are nonzero
and have absolute value below `p`. Thus `p` is not selected.

The exact upper-band identity is

\[
v_p(S)=x_p-x_{2p-1}-x_{2p+1}.
\]

Since its positive and negative terms cannot coexist, it is zero exactly
when all three indicators vanish. In particular, a genuine unit equality
forces all three selected indices to be absent for every prime `p>M/3`.

## 2. An exact five-band noncancellation result

The following result does not require the maximum to be composite.
Suppose `p>=11` is prime and

\[
\boxed{M<5p,\qquad n+1<p^2.}
\]

Define the eight possible nonzero odd-index positions

\[
T_p=\{p,3p,2p-1,2p+1,4p-3,4p-1,4p+1,4p+3\}.
\]

Then

\[
\boxed{v_p(S(n))=0\quad\Longleftrightarrow\quad A_n\cap T_p=\varnothing.}
\]

Thus in this regime every selected position with a nonzero individual
`p`-coordinate survives in the complete denominator product. The result
is specific to the actual neighboring ideals and their odd cofactors.

### Divide the support into three types

The exact five-band formula partitions the possible contributions into

| Type | Selected indices | Individual signs |
| --- | --- | --- |
| Source | `p,3p` | Positive |
| Coefficient 2 | `2p-1,2p+1` | Negative |
| Coefficient 4 | `4p-3,4p-1,4p+1,4p+3` | `+,-,-,+` |

We prove that different types cannot coexist, and that at most one
coefficient-4 index can be selected. The noncancellation conclusion then
follows immediately. If `3p` is selected, divisor closure selects `p`.

### A source cannot coexist with either other type

Suppose `p` and `d=ap+b` are both selected, where either
`a=2, b=+/-1`, or `a=4, b` is one of `-3,-1,1,3`.
If they belong to the same neighboring ideal, their coprimality forces
`pd` to divide that neighbor. But `d>p`, contradicting its size below
`p^2`.

If they belong to opposite ideals, write the neighbor owning `d` as
`rd`. Its opposite neighbor is divisible by `p`, so

\[
p\mid rb+\delta,\qquad\delta=2\text{ or }-2.
\]

The integer on the right is nonzero, since `r>=3` and `|b|>=1`.
If `|b|=1`, then `d>=2p-1` and

\[
|rb+\delta|\le r+2
 <\frac{p^2}{2p-1}+2<p.
\]

If `|b|=3`, then `d>=4p-3` and

\[
|rb+\delta|\le3r+2
 <\frac{3p^2}{4p-3}+2<p.
\]

Both final inequalities hold for `p>=11`; the corresponding positive
polynomials are `p^2-5p+2` and `p^2-11p+6`. This contradicts divisibility
by `p` and excludes coexistence with the source type.

### Coefficients 2 and 4 cannot coexist

Suppose `d=2p+epsilon`, `epsilon=+/-1`, and `e=4p+t`, with
`t` one of `-3,-1,1,3`, are both selected. Their owning neighbors satisfy

\[
rd-se=\delta,\qquad\delta\in\{0,-2,2\},
\]

where `r,s` are odd integers at least three. Hence

\[
(r-2s)d=s(t-2\epsilon)+\delta.
\]

The coefficient `r-2s` is odd and nonzero, so the left-hand absolute
value is at least `d>=2p-1`. The right-hand absolute value is at most

\[
5s+2<\frac{5p^2}{4p-3}+2<2p-1.
\]

The final inequality follows from `3p^2-18p+9>0` for `p>=11`.
This contradiction excludes coexistence of the two types.

### At most one coefficient-4 position can be selected

Suppose `d=4p+t` and `e=4p+u` are distinct selected positions in this
type. Their owning cofactors again satisfy `rd-se=delta` with
`delta` equal to 0, 2 or -2, giving

\[
(r-s)d=s(u-t)+\delta.
\]

If `r=s`, the right-hand equation would require
`|s(u-t)|=|delta|`; but its left side is at least six and its right side
at most two. If `r!=s`, their oddness gives `|r-s|>=2`, so the left-hand
absolute value is at least `2d>=8p-6`. Yet the right-hand absolute value
is at most

\[
6s+2<\frac{6p^2}{4p-3}+2<8p-6.
\]

The final inequality follows from `26p^2-56p+24>0` for `p>=11`.
Both cases are impossible.

This completes the proof. The formula may yield positive or negative
valuation; the conclusion is its nonvanishing whenever the support is
nonempty, not a universal integrality sign.

## 3. A unit counterexample loses the entire upper fifth-band support

Suppose a genuine even unit counterexample has composite maximum
`M>=729`. Then for every prime `p>M/5`, the hypotheses of section 2
are automatic. Indeed,

\[
n+1\le qM+2\le M\sqrt M+2<\frac{M^2}{25}<p^2.
\]

For the strict middle inequality set `t=sqrt(M)>=27`; then

\[
\frac{M^2}{25}-M\sqrt M
=\frac{t^3(t-25)}{25}
\ge\frac{27^3\cdot2}{25}>2.
\]

Also `p>=11` and `M<5p`. Thus `S(n)=1` forces

\[
\boxed{A_n\cap T_p=\varnothing
\quad\text{for every prime }p>M/5.}
\]

This is an equality-dependent pruning consequence covering every
selected index, rather than only the maximum. It gives no smaller unit
root. In particular it does not remove a composite maximum whose relevant
half- and quarter-companions are all composite.

## 4. Why this still is not an induction

The unrestricted statement that a negative coordinate of `c(M)` always
remains negative in `S(n)` has not been proved. Sections 1 and 2 prove
that statement only in their declared bands, and also handle positive
coordinates there. Under a unit hypothesis, they force the corresponding
support patterns to be absent; they do not remove any selected remaining
term or preserve equality after a replacement.

Outside these bands, lower selected terms can contribute through further
positive and negative kernel coefficients. The index maximum decreases
inside the recurrence, but a product identity at one actual neighboring
pair has not been transformed into a unit identity at another pair.
The unconditional integer-multiplier bridge is already false at roots
28 and 148, so it cannot be supplied as an induction step without using
additional equality-dependent information. No such unrestricted step is
claimed here.

The reproducible exact audit is `verify_unit_band_reduction.py`; it
checks the stated implications against canonical valuation vectors on
the already used prefix through 2000, without extending any original
conjecture verification range. The unrestricted proofs are the arithmetic
arguments above, not the finite audit.
