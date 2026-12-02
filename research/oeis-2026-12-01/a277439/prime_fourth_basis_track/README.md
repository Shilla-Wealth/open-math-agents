# The fourth-power branch in the contracted prime basis

**2 December update:** the unrestricted scalar in equation (1) below
vanishes at p=269. It also vanishes at an actual H1 root with a
semiprime opposite neighbor. See the independently reviewed
[exact audit](../minimal_support_continuation/README.md). This does
not refute the original conjecture or the prime-opposite/H2 restriction;
the path and source-exclusion lemmas in this historical note remain valid.

1 December 2026. **No new nonvanishing theorem or counterexample is
claimed.** This bounded follow-up examines precisely the remaining
`p^4` branch in
[`../unit_constraint_track/PRIME_BASIS_SQUARE.md`](../unit_constraint_track/PRIME_BASIS_SQUARE.md).
It supplies an exact endpoint description of the cubic-neighbor paths,
removes higher-power source terminals, and identifies the residual
cancellation question. Eight parameters were declared before evaluation;
the test set was not enlarged after its inconclusive result.
The coordinating researcher independently verified the source-exclusion
lemma, the endpoint bounds, and the cofactor congruence below.

## 1. The proposed scalar lemma

For an odd prime `p`, let `B_p` be the integral-basis coordinate with

\[
B_p(2)=0,\qquad B_p(c(q))=\mathbf1_{q=p}
\quad(q\text{ odd prime}),
\]

and write `b_p(x)=B_p(c(x))`, `U_p(R)=B_p(D(R))`. The reviewed square
argument gives `b_p(p²)∈{1,2}`. A branch `p^4` with a prime or semiprime
opposite neighbor would therefore be excluded if one could prove

\[
F(p):=B_p(D(p^4))=1+b_p(p^2)+b_p(p^3)\ne0.
\tag{1}
\]

The opposite branch has zero `B_p` coordinate, because its selected
indices are primes distinct from `p`. This is a sufficient scalar
lemma for that original family, not an equivalence with the full
A277439 conjecture.

The source of `c(p³)` has only the prime factor `p`, and `B_p(p)=1`.
Thus the exact first reduction is

\[
b_p(p^3)=3-U_p(p^3-1)-U_p(p^3+1),
\]

or

\[
\boxed{F(p)=4+b_p(p^2)-U_p(p^3-1)-U_p(p^3+1).}
\tag{2}
\]

Unlike the square boundary, the cubic boundaries do not restrict the
contracted paths to a single extremal dyadic chain.

## 2. Contracted affine paths

We retain the reviewed contracted recurrence. Nonterminal nodes are
composite. An original edge `x=k d+ε` has coefficient `−1`. A positive
factor-prime edge has

\[
x=hq=(hk)d+h\varepsilon,
\]

where `q` is an odd prime factor of `x`, `h=x/q≥2`, and
`q=kd+ε`; its coefficient is `v_q(x)`. Prime-index nodes other than
`p` terminate with value zero. These restrictions cannot be omitted.

Every edge has `x=a d+b`, `a≥2`, `|b|≤a−1`. A path to a contributing
terminal `t` therefore has

\[
x=Qt+B,\qquad |B|\le Q-1.
\tag{3}
\]

For a composite terminal the inhomogeneous source weight is `v_p(t)`;
the prime terminal `p` has weight one. Hence every nonzero terminal is
a positive multiple of `p`.

## 3. No terminal divisible by p² occurs at either cubic boundary

The following elementary closure statement uses (3) and does not
require the modulus to be prime:

> Let `P≥2`, `R≤P²−1`, and `R≡±1 (mod P)`. No affine path obeying
> (3), starting at a proper divisor `d>1` of `R`, reaches a terminal
> divisible by `P`.

To prove it, write `R=kd`, `k≥2`, and `t≥P`. Then

\[
R=k(Qt+B)\ge kQ(P-1)+k.
\]

The upper bound on `R` forces `kQ≤P`, so

\[
|kB|\le kQ-k\le P-2.
\]

But `kB≡±1 (mod P)`, so its only possible representative in this
range is `±1`, which cannot be divisible by `k≥2`. This contradiction
does not depend on the path signs or on where prime stops occur.

Apply this statement with `P=p²` and `R=p³±1`. For every odd prime
`p`, both numbers satisfy `R≤p^4−1` and `R≡±1 (mod p²)`. Consequently
no terminal in either cubic divisor-product expansion is divisible by
`p²`.

**Every surviving source terminal has p-valuation exactly one.** This
removes higher-power source multiplicities, but does not align the
signs of the remaining paths.

## 4. Exact endpoint and cofactor restrictions

Fix `σ∈{−1,1}` and `R=p³+σ`. Take one proper divisor `d=R/k`,
`k≥2`, and a contributing path from it to a terminal `t=jp`.
Section 3 gives `p∤j`. Combining (3) with `R=kd` yields integers
`h,Q,j` satisfying

\[
\boxed{
kB=\sigma+ph,\qquad kQj=p^2-h,\qquad
|\sigma+ph|\le kQ-k.
}
\tag{4}
\]

Here `h≠0`, since `kB=σ` is impossible. In fact

\[
0<|h|\le p.
\tag{5}
\]

For a careful endpoint proof, put `A=kQ`, so `Aj=p²−h`.
For `h>0`,

\[
\sigma+ph\le A-k\le p^2-h-k,
\qquad (p+1)h\le p^2-\sigma-k\le p^2-1.
\]

Thus the positive endpoint is in fact `h≤p−1`. If `h=−a<0`,

\[
pa-\sigma\le A-k\le p^2+a-k,
\qquad(p-1)a\le p^2+\sigma-k\le p^2-1.
\]

This gives `a≤p+1`. Equality `a=p+1` forces
`σ=1,k=2,j=1,A=p²+p+1`: every inequality in the chain is then an
equality. But `A=kQ` is even while `p²+p+1` is odd. Hence `a≤p`,
which proves (5), with the stronger positive endpoint also explicit.

There is also a cofactor congruence independent of the sign:

\[
\boxed{k\mid h^3-1.}
\tag{6}
\]

Indeed `p³≡−σ (mod k)` and `ph≡−σ (mod k)`. Cubing the latter
and substituting the former gives `h³≡1 (mod k)`. In particular:

- The class `h=1` requires `k|p+σ`.
- The class `h=−1` requires `k=2`.
- For the other classes, `k` divides the explicit nonzero integer
  `h³−1` as well as the original `R`.

These are restrictions on all possible paths, not assertions that
every tuple satisfying them is realized.

### An exact finite path-sum formula

For clarity, the remaining unknown can be written without any omitted
endpoint or source. Let `W_p(Q,B;j)` be the sum of the products of edge
coefficients over all **legal contracted paths** from `Qjp+B` to
`jp`, having total multiplier `Q` and offset `B`. Retain the composite
nonterminal condition, the prime stops, all edge labels and branch
multiplicities. Every terminal in the following sum has weight one.

For each proper-divisor cofactor `k|R`, with `k≥2` and `R/k>1`, take
integers `h,Q,j` satisfying

\[
0<|h|\le p,\quad Q\ge2,\quad j\ge1,\quad p\nmid j,
\quad kQj=p^2-h,\quad k\mid\sigma+ph,
\quad \left|\frac{\sigma+ph}{k}\right|\le Q-1.
\]

Then the exact expansion is

\[
U_p(p^3+\sigma)=
\sum_{\substack{k\mid p^3+\sigma\\ k\ge2,\ (p^3+\sigma)/k>1}}
\ \sum_{(h,Q,j)\text{ as above}}
W_p\!\left(Q,\frac{\sigma+ph}{k};j\right).
\tag{7}
\]

Every contributing contracted path occurs once, by its direct child,
terminal, multiplier and offset; conversely the stated `W_p` counts
only legal paths. Formula (7) is an endpoint organization of the
existing contracted recurrence, not a universal kernel polynomial.
Replacing `W_p` by the earlier unconstrained kernel `C` would discard
both the prime stops and the new positive factor-prime edges.

At the square boundary, a corresponding calculation forces an
extremal path. Here `h` ranges over many nonzero classes, and even
`h=−1` leaves `Qj=(p²+1)/2` with many possible factorizations and
nonextremal offsets. No sign or nonzero congruence for the total in
(7) has been proved.

## 5. Eight declared tests and the exact stopping point

The fixed test set was

\[
73,127,163,257,433,487,1093,1459.
\]

Each is prime. Six have `p−1` supported on 2 and 3; `127` is the
next Mersenne case with dyadic `p+1`. The smooth cases include the next
Fermat example and three cases of `p−1=2·3^r`. These structured
cofactors were chosen to test the endpoint reduction. The eighth
predeclared parameter, `1093`, was incorrectly grouped with the smooth
`p−1` cases in the initial rationale: actually
`1092=2²·3·7·13`. It is retained transparently as one additional fixed
parameter. No prefix of additional primes was scanned, and no
parameters were added after evaluation.

| p | b_p(p²) | U_p(p³−1) | U_p(p³+1) | b_p(p³) | F(p) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 73 | 2 | 1 | 0 | 2 | 5 |
| 127 | 2 | −44 | 22 | 25 | 28 |
| 163 | 2 | −27 | 40 | −10 | −7 |
| 257 | 2 | −9 | 10 | 2 | 5 |
| 433 | 2 | 57 | −43 | −11 | −8 |
| 487 | 2 | −14 | −16 | 33 | 36 |
| 1093 | 2 | −4 | 55 | −48 | −45 |
| 1459 | 2 | −39 | 34 | 8 | 11 |

The scalar evaluator is integral throughout and records every
nonzero direct child coordinate of the two cubic divisor products.
It checks (2) exactly. This is not an independent literal-rational
audit of every new row, and these finite values are not used as an
all-prime proof. There is no zero in the declared set, so there is no
candidate scalar counterexample requiring certification.

The precise remaining gap is to show that the two signed sums in (7)
cannot add to `4+b_p(p²)`—equal to 6 in all eight displayed cases—or
to find an exact prime where they do. The endpoint restrictions do
not supply that assertion. The local positive edges and prime cuts
prevent borrowing the old odd-coefficient sign rule.

This follow-up stops at that gap. It does not expand the fixed tests,
claim (1), or eliminate the original fourth-power branch.

## 6. Reproduction

```sh
python research/oeis-2026-12-01/a277439/prime_fourth_basis_track/targeted_probe.py
```

The complete result, including prime factorizations, nonzero direct
children, and dependency-state counts, is
[`targeted_probe_results.json`](targeted_probe_results.json).
