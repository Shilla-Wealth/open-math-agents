# Fourth-power branches: a failed basis lemma and a surviving source family

2 December 2026. **The unrestricted A277439 conjecture remains open.**
This continuation refutes the precise remaining fourth-power own-basis
lemma, including its restriction to actual H2 roots with a prime opposite
neighbor. It also proves an exact family theorem that supplies a different
prime witness and covers the new H2 failure. The family theorem below is a
written proof; no new Lean module is claimed.

Use the canonical recurrence

\[
c(n)=\frac{n}{D(n-1)D(n+1)},\qquad
D(m)=\prod_{\substack{d\mid m\\1<d<m}}c(d),\qquad
S(n)=D(n-1)D(n+1).
\]

The integral multiplicative basis is `2,c(q)` for odd primes `q`.
Its coordinates satisfy `B_p(c(q))=1_(q=p)`, `B_p(2)=0`, and the
remaining coordinate satisfies `T(2)=1`, `T(c(q))=0`.

## 1. The exact proposed scalar lemma is false inside H2

The previous fourth-power track reduced its proposed scalar obstruction to

\[
F(p)=B_p(D(p^4))
 =1+B_p(c(p^2))+B_p(c(p^3))\ne0.
\]

At the prime **p=367**, the three coordinates are

\[
\boxed{B_{367}(c(367))=1,\qquad
B_{367}(c(367^2))=2,\qquad B_{367}(c(367^3))=-3.}
\]

Consequently `F(367)=0`. This is an actual prime-opposite H2 example:

\[
\begin{aligned}
n&=367^4-1=18\,141\,126\,720,\\
n-1&=18\,141\,126\,719\quad\text{is prime},\\
n+1&=367^4=18\,141\,126\,721.
\end{aligned}
\]

The only composite neighbor is `367^4`; its only prime factor has
square `367^2=134689<n+1`. Thus the existing large-prime-neighbor theorem
does not settle this root. Its prime opposite neighbor contributes an empty
proper-divisor product, so `B_367(S(n))=F(367)=0` exactly.

The cubic-boundary cancellation is completely recorded:

\[
B_{367}(D(367^3-1))=-9,\qquad
B_{367}(D(367^3+1))=15.
\]

Their sum is six, producing `B_367(c(367^3))=3-6=-3` and cancelling
the earlier `1+2`. The saved JSON includes every nonzero direct-child
coordinate on both sides.

**This does not refute A277439.** Ordinary valuations still detect the
denominator:

\[
(v_{367}(c(367)),v_{367}(c(367^2)),v_{367}(c(367^3)))=(1,2,-4),
\]

so `v_367(S(n))=-1`. In particular `S(n)` is neither one nor a rational
square. Its residual basis coordinate is also nonzero:
`T(S(n))=-98322`. Section 3 provides a separate **general theorem** yielding
`v_13469(S(n))=-2` for this same root.

### A compact independent certificate that the opposite neighbor is prime

For `N=18141126719`,

\[
N-1=2\cdot11\cdot13\cdot63430513,
\]

where all four factors are prime, as checked by trial division. With base
`a=7`, the modular computations are:

| Exponent | Residue modulo N |
| --- | ---: |
| `N-1` | 1 |
| `(N-1)/2` | 18141126718 |
| `(N-1)/11` | 5310239791 |
| `(N-1)/13` | 13497283049 |
| `(N-1)/63430513` | 433888854 |

Each of the last four residues minus one is coprime to `N`.
For any prime `r|N`, these identities force the order of 7 modulo `r` to
contain every prime-power factor of `N-1`; hence that order is `N-1`.
It follows that `N-1|r-1`, so `r>=N` and `N` is prime. This is an integer
certificate in addition to the program's direct trial division of `N`.

### The earlier unrestricted failure at p=269

The first targeted zero found was `p=269`, again with basis coordinates
`(1,2,-3)`. Here

\[
269^4-2=71\cdot73748089,
\]

with both factors prime. Thus the p^4/semiprime family also permits a
vanishing own-basis coordinate, but this particular actual root is H1.
Its cubic-boundary coordinates are `(17,-11)` and its residual is
`T(D(269^4))=-32173`. The separate `p=367` certificate is needed to defeat
the H2-only repair; the H1 example by itself would not do so.

Discovery was a falsification of a specific proposed lemma, not an
extension of the original input interval. The initial prime diagnostic
from 79 stopped at its first zero, 269. The subsequent diagnostic retained
only primes with `p^4-2` prime and stopped after the nine candidates
`83,101,181,239,241,277,293,311,367`. No parameters after 367 were tested.
The reproduction script evaluates only the two final certificates.

## 2. A useful simplification of the remaining H2 fourth-power family

An even H2 root cannot have a distinct-prime semiprime neighbor. Indeed,
if that neighbor is `R=rs` with odd primes `r<s`, then

\[
s^2-R=s(s-r)\ge2s>2.
\]

Since `R` is either `n-1` or `n+1`, this gives `s^2>n+1`, placing the
root in H1. An upper prime-square neighbor also lies in H1 because its
prime factor's square is exactly `n+1`. The only possible semiprime
neighbor in H2 is a **lower prime square**.

Such a square cannot differ by two from `p^4`, which is itself a square:
the positive odd squares differ by at least eight. Therefore a p^4 branch
opposite a prime or semiprime has a **prime** opposite neighbor in H2.
For `p>=5`, `p^4+2` is divisible by 3 and greater than 3. Hence the
remaining H2 case of this type is precisely

\[
n=p^4-1,\qquad p^4-2\text{ prime},
\]

apart from the separately finite `p=3` cases. The `p=367` example satisfies
this sharper condition, so it does not leave a surviving prime-opposite
version of the proposed own-basis lemma.

## 3. A square-source persistence theorem

**Theorem.** Let `p` and `ell` be odd primes. Suppose

\[
p^2+1=h\ell,\qquad h\ge2,\qquad p\ge h(h+1).
\]

Then `h=2u` with `u` odd, and

\[
\boxed{
v_\ell(c(p))=0,\qquad
v_\ell(c(p^2))=-\tau(u),\qquad
v_\ell(c(p^3))=0.
}
\]

Consequently

\[
\boxed{v_\ell(D(p^4))=-\tau(h/2)<0.}
\]

If `h/2` is a square, the displayed valuation is odd, so `D(p^4)` is
not a rational square. If the opposite neighbor `p^4-2` is prime, the
corresponding original input `n=p^4-1` has `c(n)!=n`.

This is a universal statement for the displayed hypotheses. It does not
assert that every prime `p` admits such an `ell`, nor that there are
infinitely many parameters satisfying either primality condition.

### Proof: canonical source paths and a unique coefficient

Put `e_ell(x)=v_ell(c(x))`. Its canonical recurrence is an integer source
`v_ell(x)` minus the values at all proper neighboring divisors. Expanding
it gives finitely many signed paths terminating at positive multiples
of `ell`. Every edge has

\[
x=qy+\varepsilon,\qquad q\ge2,\quad\varepsilon\in\{-1,1\}.
\]

Composing a path gives

\[
x=Qt+B,\qquad |B|\le Q-1.
\tag{1}
\]

This includes the empty path with `Q=1,B=0`. The bound follows inductively
from the composition formula. Writing a terminal as `t=j*ell` and
`a=Qj` gives

\[
x=a\ell+B,\qquad |B|\le a-1.
\tag{2}
\]

The size hypothesis implies

\[
\ell=\frac{p^2+1}{h}>p(h+1)>ph>p.
\tag{3}
\]

Thus `c(p)` has no ell-source. At `x=p^3=ph*ell-p`, equation (2) forces
`a=ph`. To verify this, if `a=ph-k` with `k>=1`, the lower-coefficient
inequality would give

\[
k(\ell+1)\le ph+p-1,
\]

contradicting (3). If `a=ph+k`, it would give

\[
k(\ell-1)\le ph-p-1,
\]

again contradicting (3). Hence any possible source path from `p^3` must
have

\[
Qj=ph,\qquad B=-p.
\tag{4}
\]

### Proof: no path realizes the cubic coefficient

Because `p>h`, the prime `p` does not divide `h`. If `p` did not divide
`Q`, (4) would imply `Q|h`, giving `|B|<=h-1<p`, impossible.
Therefore one of the path quotients contains the unique factor `p` in
`Q|ph`. Write the path quotients as `q_1,...,q_s`, and let `q_k` be the
first one divisible by `p`.

Let `R=q_1...q_(k-1)` be the multiplier before that edge. It divides `h`,
so `R<=h`. The preceding prefix offset `A` satisfies `|A|<=R-1`.
All later offsets are multiplied by `p`, so

\[
B\equiv A+R\varepsilon_k\pmod p.
\]

But

\[
0<|A+R\varepsilon_k|\le2R-1\le2h-1<p.
\]

This contradicts `B=-p`. No source path exists, and
`e_ell(p^3)=0`. The argument excludes the full source support, not merely
a largest contribution or a net signed count.

This is also a direct special case of the independently obtained
rough-multiplier kernel exclusion `C(hp,-p)=0` for `p>=2h`. The stronger
size hypothesis here is what prevents other coefficient aliases from
contributing to the original canonical value.

### Proof: exact square coordinate

Since odd squares are 1 modulo 8, `p^2+1` has 2-adic valuation one.
The prime `ell` is odd, so `h=2u` with `u` odd.

At `x=p^2=h*ell-1`, the same inequalities, using (3), force every
possible source path to have coefficient `a=h` and offset `B=-1`.
The terminal source multiplicity is one because `j<=h<ell`.

There are exactly `tau(h)-1` one-edge paths: each quotient `q>=2` dividing
`h` uses the upper neighboring branch and terminates at `(h/q)*ell`.
Each contributes minus one. Any longer path with total offset minus one
must start with quotient 2 and sign plus one. Indeed its outer equation
`-1=qB'+epsilon` gives `q|(-1-epsilon)`; sign minus one gives `B'=0`,
and a nonempty canonical path cannot have offset zero because its offset
is plus or minus one modulo its first quotient.

After the initial quotient 2, the remaining coefficient is `u` and its
offset is minus one. Since `u` is odd, only a one-edge continuation is
possible. There are exactly `tau(u)-1` such continuations, each of which
gives a two-edge path and contributes plus one. No longer path remains.
Therefore

\[
e_\ell(p^2)=-(\tau(h)-1)+(\tau(u)-1)
=-2\tau(u)+\tau(u)=-\tau(u).
\]

Finally the proper divisors of `p^4` greater than one are `p,p^2,p^3`.
Adding their coordinates proves the theorem. If `u` is a square, the
divisor pairing shows `tau(u)` is odd. If `p^4-2` is prime, its
proper-divisor product is empty, completing the original-root corollary.

### The new theorem covers the H2 failure above

For `p=367`,

\[
367^2+1=10\cdot13469,\qquad 367\ge10\cdot11,
\]

where `13469` is prime. Thus

\[
v_{13469}(S(367^4-1))=-\tau(5)=-2.
\]

For the particularly simple case `p^2+1=2*ell` and `p>=7`, the theorem
gives valuation exactly minus one. For example, `p=11`, `ell=61` has
`11^4-2=14639` prime, yielding an actual H2 original-input instance.

## 4. Why the size hypothesis cannot simply be deleted

The weaker multiplier condition `p>=2h` annihilates the named coefficient
but does not isolate it. At

\[
p=23,\quad h=10,\quad\ell=53,\quad p^2+1=h\ell,
\]

the named coefficient is zero, `C(230,-23)=0`, yet

\[
(e_{53}(23),e_{53}(23^2),e_{53}(23^3))=(0,-2,2).
\]

Thus `v_53(D(23^4))=0`. The cubic value receives two additional aliases:

\[
23^3=228\cdot53+83=231\cdot53-76,
\]

with `C(228,83)=C(231,-76)=1`. These are the only nonzero aliases in
the full exact source sum. The saved certificate also checks the zero
aliases and the absence of higher-prime-power contributions. This
example is why the all-source isolation inequalities are part of the
theorem, even after the rough-multiplier kernel lemma is established.

## 5. Verification, files, and remaining gap

The fixed-case verifier computes the contracted prime-basis coordinate
using factor-generated proper divisors. Independently it reconstructs
the full canonical rational values using paired trial divisors, compares
them with complete ordinary prime-exponent vectors, and reduces those
vectors by descending prime c-columns. It checks the literal Fraction
for every used prime column: 429 columns for `p=269`, 635 for `p=367`.
The resulting full valuation and basis vectors, exact modular primality
certificate, and fraction digests are preserved in the two JSON files.

The family audit compares scalar valuations, full valuation vectors, and
literal Fractions at four fixed parameters:

| p | h | ell | Coordinates at p, p^2, p^3 |
| ---: | ---: | ---: | :--- |
| 11 | 2 | 61 | `(0,-1,0)` |
| 113 | 10 | 1277 | `(0,-2,0)` |
| 367 | 10 | 13469 | `(0,-2,0)` |
| 941 | 26 | 34057 | `(0,-2,0)` |

It also verifies the single `p=23` failed-threshold example. The universal
theorem is established by the written source-path proof, not by these
finite checks.

Run:

```sh
python verify_fourth_power_failure.py 269
python verify_fourth_power_failure.py 367
python verify_persistence_family.py
```

The remaining fourth-power cases include those for which every prime
factor `ell` of `p^2+1` leaves a cofactor `h` too large for
`p>=h(h+1)`. No universal replacement for the failed own-basis lemma,
no nonsquareness theorem for all fourth-power branches, and no original
A277439 counterexample has been proved here. No original consecutive
verification interval or checked Lean module set has been changed.
