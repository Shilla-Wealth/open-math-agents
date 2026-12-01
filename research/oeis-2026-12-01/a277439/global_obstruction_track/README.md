# A prime opposite neighbor does not prevent simultaneous own-prime cancellation

Date: 1 December 2026. **The original A277439 conjecture remains open.**
This pass gives an exact counterexample to two stronger proposed
obstructions at an actual H2 input. It supplies no new Lean theorem and
does not extend a consecutive verification bound.

## 1. The actual neighboring pair

Put

\[
\begin{aligned}
q&=6977, &p&=1622617, &r&=13751,\\
m&=pq^2=78986608690393,\\
n&=m-1=78986608690392,\\
Q&=m-2=78986608690391.
\end{aligned}
\]

All four numbers `p,q,r,Q` are prime. This was checked by exhaustive
trial division through each exact square root, independently of the
valuation computations. The two original neighbors are

\[
n-1=Q\text{ prime},\qquad n+1=pq^2.
\]

The input is in H2: its largest composite-neighbor prime satisfies

\[
p^2=2632885928689 < n+1=78986608690393.
\]

There are exactly four proper divisors greater than one of `m`:

\[
q=6977,\quad p=1622617,\quad q^2=48678529,
\quad pq=11320998809.
\]

The complete canonical valuation table at three primes is:

| Index d | v_p(c(d)) | v_q(c(d)) | v_r(c(d)) |
|---:|---:|---:|---:|
| 6977 | 0 | 1 | 0 |
| 1622617 | 1 | 0 | -2 |
| 48678529 | -2 | 2 | -3 |
| 11320998809 | 1 | -3 | -44 |
| **Sum in D(m)** | **0** | **0** | **-49** |

Since `D(Q)=1`, this is also the valuation table for the actual original
denominator `S(n)=D(n-1)D(n+1)`. Both primes dividing its only composite
neighbor disappear. The prime `Q` also has zero valuation in `S(n)`,
because every recurrence source in its four divisor terms is smaller
than `Q`.

Therefore the following unrestricted proposed lemma is **false**:

> If one original neighbor is `pq^2` with distinct odd primes `q<p`,
> the other neighbor is prime, and the pair satisfies H2, at least one
> of the own-prime coordinates at `p` or `q` survives.

The failure is not caused by combining two nontrivial neighboring
products, by repeated direct indices, or by a large direct divisor set.
It already occurs with the single four-term product above.

It is **not** a counterexample to A277439. In fact `n=10 (mod r)` and

\[
v_r(c(n))=-v_r(S(n))=49\ne0=v_r(n).
\]

Thus the external prime `13751` excludes this exact original input.

## 2. How the largest own coordinate cancels

The relation is

\[
q^2=30p+19.
\]

All proper divisors of `q^2` are below `p`, so the checked cofactor
identity gives

\[
v_p(D(pq^2))=2+v_p(c(q^2)).
\]

Since `p>30+19`, the existing exact alias-isolation result applies, and

\[
v_p(c(q^2))=C(30,19)=-2.
\]

For clarity, this small coefficient needs only the two gcd branches:

\[
\begin{aligned}
C(30,19)={}&-[C(15,10)+C(6,4)+C(3,2)]\\
&-[C(15,9)+C(10,6)+C(5,3)]\\
={}&-[0+1+0]-[0+1+0]=-2.
\end{aligned}
\]

This is outside the earlier `q^2=2*ell*p-1` cancellation classification.
That classification was explicitly conditional on offset `+/-1`; it
does not encompass this offset `19`.

At the other own prime `q`, the global formula has exactly two nonzero
terms for `c(pq)`:

\[
C(1622616,6977)=-4,\qquad C(1622617,0)=1.
\]

Their sum is `-3`. The 465 eligible aliases, including every prime-power
source, were retained when locating the example. The independent
canonical recursion below does not use that alias enumeration.

The nonzero part of the first coefficient has the short chain

\[
\begin{aligned}
C(1622616,6977)
&=-C(811308,3489)\\
&= C(405654,1745)\\
&=-C(4182,18)\\
&= C(246,1)=-4.
\end{aligned}
\]

At each equality all the other permitted gcd children have value zero.
The saved full recurrence checks these zero terms as well; displaying
only the nonzero chain is not being used as a proof that all other
aliases vanish. Finally `246=2*3*41`, so the already reviewed offset-one
formula gives `C(246,1)=-tau(123)=-4` directly.

The external-prime alias calculation has nonzero contributions

\[
C(118,-1)=-2,\quad C(3540,-11)=-3,
\quad C(823284,20525)=-44,
\]

respectively at `p`, `q^2`, and `pq`. The same `-49` total is obtained
by the original proper-divisor recurrence.

## 3. Combining the root-prime characters also loses the obstruction

For an odd prime `s`, define the normalized quadratic unit character

\[
\chi_s(x)=\left(\frac{s^{-v_s(x)}x}{s}\right).
\]

It is a multiplicative homomorphism on positive rational numbers. It
remains well-defined when an intermediate `c(d)` has nonzero valuation
at `s`. The complete character table is:

| Index d | chi_p(c(d)) | chi_q(c(d)) | chi_Q(c(d)) |
|---:|---:|---:|---:|
| 6977 | +1 | +1 | -1 |
| 1622617 | -1 | +1 | +1 |
| 48678529 | -1 | -1 | +1 |
| 11320998809 | -1 | -1 | +1 |
| **Product D(m)** | **-1** | **+1** | **-1** |

All three root-prime valuations vanish, but the product of these three
characters is `+1`. Since

\[
R=\operatorname{rad}((n-1)(n+1))=Qpq,
\]

this also gives `chi_R(S(n))=+1` for the root-specific localized
character defined in `../paired_arithmetic_second_track/README.md`.

The four previously checked power-neighbor cases had this character
product equal to `-1`. They did not establish a theorem. The present
example decisively rejects the proposed extension

> Under vanishing of every neighboring own-prime valuation, the product
> of the quadratic characters at those primes is always `-1`.

Individual character coordinates still detect this input: the characters
at `p` and `Q` are both `-1`. Their cancellation only shows that collapsing
the character vector to this one product loses valid information.

## 4. Why the earlier offset-one parameter test was inconclusive

Before the decisive noncentral test, this pass examined the already
classified family

\[
q^2+1=2\ell p,\qquad q<p,\qquad p,q,\ell\text{ odd primes},
\]

with the existing parameter cap `q<=10000`. There are 420 eligible cases
in that declared range. Thirteen have both own coordinates zero. None
has a prime `m-2` or `m+2`, where `m=pq^2`. The exact records are in
`coupling_prime_opposite_probe.json`.

This is not evidence sufficient to infer a prime-opposite coupling
theorem. In particular, many opposite composites are forced before
any `c`-valuation is computed.

### An all-parameter elementary exclusion

Suppose `ell=13` or `17 (mod 60)`, and the displayed prime relation
holds. These classes imply `ell>5`. Also `q>5`: the possible smaller
odd primes give `(q^2+1)/2=5` or `13`, rather than the required product
of two odd primes with `p>q`.

Modulo three, `q^2=1` and `ell*p=1`, hence

\[
m=pq^2\equiv\ell\pmod3.
\]

Modulo five, `q^2` cannot equal four: that would force `5|ell*p`,
contrary to both primes being greater than five. Therefore `q^2=1`
and

\[
m\equiv p\equiv\ell^{-1}\pmod5.
\]

It follows that:

| Class of ell | Forced factor of m-2 | Forced factor of m+2 |
|---|---:|---:|
| ell=13 (mod 60) | 5 | 3 |
| ell=17 (mod 60) | 3 | 5 |

Both factors are proper because `m` is larger than the small boundary
values. Thus no member of either class can have a prime opposite
neighbor, independently of whether the second own coordinate cancels.

For `ell=5`, the older exact factorization

\[
m-2=(2p-1)(5p+2)
\]

always applies. Moreover `q^2=4 (mod 5)`, so `p=2 (mod 5)` forces
`5|m+2`. Only two of the six saved `ell=5` simultaneous zeros have
that latter residue; the others need different displayed factors.

### All thirteen saved simultaneous zeros

| ell | p | q | ell mod 60 | p mod 5 | Factor of m-2 | Factor of m+2 |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2657 | 163 | 5 | 2 | 3 | 5 |
| 5 | 34457 | 587 | 5 | 2 | 3 | 5 |
| 61 | 12421 | 1231 | 1 | 1 | 11 | 3 |
| 13 | 107137 | 1669 | 13 | 2 | 5 | 3 |
| 5 | 341141 | 1847 | 5 | 1 | 3 | 11 |
| 5 | 373649 | 1933 | 5 | 4 | 3 | 11 |
| 17 | 220973 | 2741 | 17 | 3 | 3 | 5 |
| 13 | 366997 | 3089 | 13 | 2 | 5 | 3 |
| 137 | 122393 | 5791 | 17 | 3 | 3 | 5 |
| 5 | 3847721 | 6203 | 5 | 1 | 3 | 11 |
| 17 | 1420253 | 6949 | 17 | 3 | 3 | 5 |
| 13 | 2275057 | 7691 | 13 | 2 | 5 | 3 |
| 5 | 8691833 | 9323 | 5 | 3 | 3 | 1489 |

The general `pq^2` coupling assertion is now refuted by sections 1-3.
The narrower offset-one assertion remains unproved; none of this table
turns it into an unrestricted lemma.

## 5. A further exact restriction on arbitrary odd cofactors

The existing cofactor hypotheses also imply a useful primitive-pair
restriction not needed to obtain the counterexample. Let `p` be an odd
prime and `t>1` odd and composite, with every proper positive divisor
of `t` less than `p`. Put `s=P^-(t)`, its least prime factor. Every
alias coefficient `a` for the first prime-power source at index `t`
satisfies

\[
a(p-1)<t,\qquad t/s\le p-1.
\]

Consequently

\[
a<s,\qquad \gcd(a,t-ap)=\gcd(a,t)=1.
\]

The earlier automatic square threshold gives `t<p^2` and at most two
adjacent alias coefficients. For an odd alias `a`, its offset `t-ap`
is even, so the proved odd-kernel sign theorem makes its contribution
nonnegative. Thus there is at most one potentially negative alias,
and it has even `a` and odd primitive offset.

If the cofactor own coordinate vanishes, that even alias must exist
and must satisfy

\[
C(a,t-ap)=-(\tau(t)-1)-U\le-(\tau(t)-1),
\]

where `U>=0` is the possible odd-alias contribution. This is an exact
necessary condition, not a lower bound preventing cancellation. The
new actual counterexample satisfies it with `a=30,b=19,U=0`.

## 6. Independent checks and exact scope

The locating code uses the global kernel and every strict alias band.
The first test stays at `q<=10000`; the second uses the fixed pool
`a<=128`, `C(a,b)=-2`, and quadratic-residue-compatible offsets different
from `+/-1`, with the same `q<=10000` cap. The second stops at its first
counterexample, `q=6977`, after 411 eligible cases. Its unvisited suffix
is not asserted to have any property. These are tests of a proposed
structural lemma, not consecutive A277439 scans.

`audit_actual_coupling_failure.py` imports neither locating script and
does not use a kernel coefficient. It enumerates the original complete
proper-divisor lists from trial prime factorizations and evaluates the
canonical valuation recurrence exactly. It reproduces all twelve table
entries over 38207 recursive states. Its only valuation pruning is the
proved support fact that no nonempty path to a multiple of a prime `s`
begins below `2s-1`.

The character computation separately evaluates the complete dependency
graph down to index two, with no valuation-support pruning. It visits
45180 states and reproduces all twelve character entries. Sources use
the normalized prime-free unit, and Euler's criterion is applied only
at the independently verified primes. No full rational numerator and
denominator for this large product is claimed.

Reproduce from the repository root:

```sh
python research/oeis-2026-12-01/a277439/global_obstruction_track/coupling_prime_opposite_probe.py
python research/oeis-2026-12-01/a277439/global_obstruction_track/noncentral_cofactor_probe.py
python research/oeis-2026-12-01/a277439/global_obstruction_track/audit_actual_coupling_failure.py
```

The independently reproduced outputs are saved in
`actual_coupling_failure_audit.json`. The coordinating track is arranging
a separate review; the present original-recurrence implementation is
algorithmically independent from the locating kernel code but is not
being called a separate agent's audit or a Lean certificate.

## Exact remaining obligation

Own-prime survival cannot supply the unrestricted theorem even in this
four-child, prime-opposite case. Combining all root-prime quadratic
characters into the one product above also fails after every own
valuation has vanished. A successful global argument must retain enough
external valuations or individual local information to force at least
one nonzero coordinate of the actual full neighboring product. The
localization identity from the earlier track remains exact, but neither
these arithmetic exclusions nor the primitive-alias condition proves
nontriviality of its complete descendant correction. No surviving
unrestricted invariant or counterexample to A277439 is claimed.
