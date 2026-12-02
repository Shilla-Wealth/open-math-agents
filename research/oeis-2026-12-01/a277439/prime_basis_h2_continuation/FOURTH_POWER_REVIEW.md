# Independent review of the fourth-power persistence theorem

2 December 2026. I accept the written square-source persistence theorem
in [the fourth-power note](../fourth_power_continuation/README.md), with its displayed hypotheses.
The proof excludes every cubic source path and counts every square
source path, including ordinary prime-power source multiplicities. It
does not give an unrestricted fourth-power theorem or settle A277439.

## 1. The inequalities isolate the complete canonical source coefficient

Write `p²+1=h ell`, where `p,ell` are odd primes, `h>=2`, and
`p>=h(h+1)`. Then

\[
 \ell=(p²+1)/h>p(h+1)>ph>p.
\]

For a canonical source path, `x=Qj ell+B`, with `|B|<=Q−1`, gives
`x=a ell+B`, `a=Qj`, and `|B|<=a−1`. At `x=p³=ph ell−p`, a coefficient
`a=ph−k` would force

\[
 k(\ell+1)\le ph+p-1,
\]

and `a=ph+k` would force

\[
 k(\ell-1)\le ph-p-1.
\]

Both contradict the strict bound above for every `k>=1`. Thus **all**
possible paths must have `Qj=ph` and `B=−p`; there are no omitted
coefficient aliases. The same argument at `p²=h ell−1` gives coefficient
`h` and offset minus one. This is the essential role of the stronger
hypothesis `p>=h(h+1)`: a named zero kernel coefficient without alias
isolation would be insufficient.

## 2. The cubic obstruction retains all terminal multiplicities

If `p` does not divide `Q`, then `Q|h`, so `|B|<=h−1<p`, contradicting
`B=−p`. If `p|Q`, let `q_k` be the first path quotient divisible by
`p`. The product `R` of the earlier quotients divides `h`, and its prefix
offset `A` obeys `|A|<=R−1`. All later offsets vanish modulo `p`, so

\[
 B\equiv A+R\varepsilon_k\pmod p.
\]

Its representative satisfies

\[
 0<|A+R\varepsilon_k|\le2R-1\le2h-1<p.
\]

This contradicts `B=−p`. The argument covers both edge signs, the
empty-prefix case `R=1,A=0`, and terminals `j ell` of every possible
prime-power multiplicity. In fact it removes every terminal path before
its multiplicity is relevant. Therefore `v_ell(c(p³))=0`.

## 3. The square path count is exact

Because `p` is odd, `v_2(p²+1)=1`. Since `ell` is odd, `h=2u` with
`u` odd. At the unique square coefficient `h`, every terminal has
`j<=h<ell`, so its ordinary source weight `v_ell(j ell)` is exactly
one. This justifies counting signed paths without a further terminal
weight.

A one-edge path has any quotient `d>=2` dividing `h`, offset minus one,
and contributes minus one. There are `tau(h)−1` such paths. A longer
path with total offset minus one must begin with quotient two and sign
plus one. The alternative outer sign would leave offset zero in a
nonempty remaining path, which is impossible because a nonempty
canonical offset is `±1` modulo its first quotient.

The remaining coefficient is the odd integer `u`. It cannot support
another quotient-two continuation, so it is exactly one edge, with a
nontrivial divisor of `u` as its quotient. There are `tau(u)−1` of these
two-edge paths, each contributing plus one. There are no paths of
length three or more. Consequently

\[
 -[\tau(h)-1]+[\tau(u)-1]=-\tau(u).
\]

Together with `ell>p` and the cubic zero, this proves the complete
claimed triple `(0,−tau(u),0)` and its sum on `D(p⁴)`.

## 4. The H2 failure at p=367 is correctly scoped and independently checked

The actual root is `n=367⁴−1=18141126720`, with upper composite neighbor
`367⁴` and lower prime neighbor `18141126719`. Its only composite-neighbor
prime has square `134689<n+1`, so it is H2. The primality certificate
using the complete factorization

\[
 18141126718=2\cdot11\cdot13\cdot63430513
\]

and base seven is a valid complete Lucas certificate. For each prime
factor of the proposed prime, the modular nontriviality checks force
an element of order exactly `N−1`, which forces that factor to be `N`.
The author also supplies exact trial division.

Using a separate canonical scalar implementation from this track, I
recomputed the following three columns with no imported fourth-power
evaluator:

| Coordinate | Values at 367, 367², 367³ | Sum |
| --- | --- | ---: |
| Prime-basis `B_367` | `1,2,-3` | 0 |
| Ordinary `v_367` | `1,2,-4` | -1 |
| Ordinary `v_13469` | `0,-2,0` | -2 |

The independent calculation also proves primality of both `13469` and
the opposite neighbor by complete trial division. Its result and
reproducer are `fourth_power_review_checks.json` and
`verify_fourth_power_review.py` in this directory.

The theorem applies because `367²+1=10*13469` and `367>=110`. The
ordinary own coordinate minus one already shows nonsquareness of this
particular full denominator. The theorem's coordinate minus two is a
separate general-family witness; it should not itself be described as
an odd-valuation nonsquareness certificate in this example.

## 5. Fixed implementation checks and limit

The author's `verify_persistence_family.py` was also rerun on its four
declared theorem parameters and its single failed-threshold parameter.
It checks scalar, complete ordinary-vector, and literal rational
agreement. At `p=23,h=10,ell=53`, the cubic valuation is two even though
the named kernel coefficient `C(230,−23)` is zero: the two extra aliases
are `(228,83)` and `(231,−76)`, each with coefficient one. This is a
correct demonstration that the alias-isolation hypothesis cannot simply
be dropped in favor of the weaker multiplier condition.

The only remaining scope limitation is the one explicitly stated by the
author: the theorem needs a prime factor `ell` of `p²+1` whose cofactor
`h` satisfies `p>=h(h+1)`. Existence of such a factor for every prime
`p` is not proved or assumed. No additional parameter search was run
for this review.
