# Primitive divisors, canonical cancellation, and a support-exclusion theorem

Checkpoint continued: `003ba7bb6`, 1 December 2026.
**The canonical A277439 theorem remains unproved.** This track gives a
reviewed sufficient condition for prime-power neighboring products and
exact failures of primitive-order protection. No original counterexample
or universal primitive-prime witness is claimed.

The principal new deduction is stronger than the initial order-based
attempt: a sufficiently large prime dividing a neighbor of `M` cannot
occur anywhere in the canonical dependency closure of a proper divisor
of `M`. For `M=p^j`, this isolates its top contribution to `D(p^(j+1))`
without requiring that prime to exceed `p^(j-1)`.

## 1. Definitions and the proposed primitive-divisor bridge

Use the canonical positive rational recurrence

\[
c(n)=\frac{n}{D(n-1)D(n+1)},\qquad
D(m)=\prod_{\substack{d\mid m\\1<d<m}}c(d),\qquad
e_\ell(n)=v_\ell(c(n)).
\]

For distinct primes `p,ell`, call `j` the *first signed order* when it
is the least positive exponent for which `p^j` is congruent to `1` or
`-1` modulo `ell`. This definition removes the otherwise immediate
half-order ambiguity: a primitive divisor of `p^(2j)-1` already divides
`p^j+1`.

The attractive but false bridge was that a first signed occurrence at
`j` makes `ell` new in the preceding canonical trees and ensures a
negative surviving coordinate in

\[
D(p^{j+1})=c(p)c(p^2)\cdots c(p^j).
\]

Searching the saved Markdown and source notes found no prior
Zsigmondy/primitive-divisor argument. The existing power-neighbor work
already disproves preservation of a witness after subsequent powers are
added. The failures below concern the first signed occurrence itself.

## 2. Primitive order does not protect the recurrence coordinate

### A prime can occur before its first signed order

The residues of `3^i` modulo `11`, for `i=1,...,5`, are
`3,9,5,4,1`. Thus `11` first divides `3^i +/- 1` at `i=5`. Nevertheless

\[
e_{11}(81)=-1.
\]

The earlier canonical tree contains the path

\[
81\longrightarrow41\longrightarrow21\longrightarrow11,
\qquad 81=8\cdot11-7.
\]

Each edge divides the parent plus one by two. Multiplicative order
controls the offsets `+/-1`, but this three-edge path has offset `-7`.
Literal rational arithmetic verifies the nonzero coordinate, not merely
the presence of a path. Similarly, `5` has first signed order `3`
modulo `7`, but

\[
25\longrightarrow13\longrightarrow7,\qquad
c(25)=\frac{175}{19968},\qquad e_7(25)=1.
\]

### A primitive divisor can disappear even at the first top power

Take `p=17,j=3,ell=7`. The multiplicative order of `17` modulo `7`
is exactly six, so `7` is a primitive divisor of `17^6-1` and first
occurs with either sign at `17^3+1`. Yet

\[
e_7(17)=e_7(289)=e_7(4913)=0,
\qquad v_7(D(17^4))=0.
\]

The top cancellation is explicit:

\[
v_7(D(4912))=7,\qquad v_7(D(4914))=-7.
\]

The reduced fraction `D(17^4)` has a 138-bit numerator and a 447-bit
denominator; the full integers are saved. It is not one. Also both
`17^4-2=47*1777` and `17^4+2=3*11*2531` are composite, so this
one-neighbor failure is not itself an evaluation of an original root
with a prime other neighbor.

A negative sign is not forced even when there is only one primitive
plus-prime. For `p=19,j=3`,

\[
\Phi_6(19)=19^2-19+1=7^3,
\]

so `7` is the only prime of order six in `19^3+1=20*7^3`. Its term
valuations are `0,1,4`, giving

\[
v_7(D(19^4))=5>0.
\]

This example still has a surviving coordinate. It does not refute the
separate, unproved possibility that some primitive plus-prime always
survives. The five initially declared parameter pairs and this one
cyclotomic follow-up are retained in `primitive_probe_results.json`;
no parameter range was scanned.

## 3. A general support-exclusion theorem

**Theorem.** Let `ell` be prime and let `M>0` satisfy

\[
M\equiv\pm1\pmod\ell,\qquad M\le\ell^2-1.
\]

For every proper divisor `d` of `M`, no index divisible by `ell`
occurs in the canonical dependency closure of `c(d)`. In particular,

\[
\boxed{e_\ell(d)=0\quad(1<d<M,\ d\mid M),
\qquad v_\ell(D(M))=0.}
\]

### Proof

Suppose a dependency path from `d` ends at an index `t` divisible by
`ell`. Each canonical edge has the form `x=q*y+epsilon`, where
`q>=2` and `epsilon` is `+1` or `-1`. Composing the path gives

\[
d=Qt+B,\qquad |B|\le Q-1.
\]

The zero-length path is included with `Q=1,B=0`. For completeness, the
bound is preserved when a first edge is prepended: if the remaining
offset is `B'`, the new offset is `q*B'+epsilon`, of magnitude at most
`q(Q'-1)+1 <= qQ'-1`.

Write `M=k*d`, with `k>=2`. Since `t>=ell`,

\[
M=kd\ge kQ(\ell-1)+k.
\]

If `kQ>=ell+1`, the right side is at least
`(ell+1)(ell-1)+k = ell^2-1+k`, contradicting the assumed bound on
`M`. Therefore `kQ<=ell`, whence

\[
|kB|\le kQ-k\le\ell-2.
\]

On the other hand, `M=kQt+kB` and `ell|t` imply
`kB == +/-1 (mod ell)`. In the integer interval
`[-ell+2,ell-2]`, the only possible representative of the selected
congruence is `+1` or `-1`. Both contradict `k|kB` with `k>=2`.
For `ell=2`, the interval consists only of zero and already gives a
contradiction. Hence the proposed dependency path does not exist.

Expanding the finite valuation recurrence into its integer source
contributions now gives `e_ell(d)=0`. Multiplying over proper divisors
proves the displayed denominator-product identity. This proof excludes
the entire source support; it does not depend on signs of path sums.

The unrestricted bound cannot simply be replaced by `M<=ell^2+1`:
at `ell=3,M=10`, the proper divisor `5` has `e_3(5)=-1`. If every
relevant cofactor is at least three, the same path proof does extend
to `M<=ell^2+1`; this recovers the kind of boundary vanishing already
formalized for `k*d=ell^2+1` in `CofactorValuation.lean`.

## 4. Consequence for prime-power neighboring products

**Corollary.** Let `p` and `ell` be odd primes, and `j>=1`. If

\[
\ell\mid p^j-1\ \text{or}\ \ell\mid p^j+1,
\qquad \ell^2\ge p^j+1,
\]

then

\[
\boxed{v_\ell(D(p^{j+1}))<0.}
\]

**Proof.** Put `M=p^j`. The selected even neighbor of `M` is a
composite multiple `ell*h` with `h>=2`. Since `M>2` and
`ell^2>=M+1`, the already proved large-prime valuation theorem gives
`e_ell(M)<0`. The theorem above gives `v_ell(D(M))=0`. The divisors of
a prime power yield the exact identity

\[
D(p^{j+1})=c(M)D(M),
\]

so its valuation equals `e_ell(M)` and is negative.

The odd-prime hypotheses make the selected neighbor composite. In a
version for arbitrary `M`, that condition must remain explicit: `M=4`
and `ell=5` satisfy the size and divisibility conditions, but the prime
neighbor `5` contributes no factor and cannot give a negative coordinate.

No assertion that `ell>p^(j-1)` is used. Nor is primitive order needed
in the proof. If one of `p^(j+1)-2,p^(j+1)+2` is prime, the
corresponding original root has denominator product `D(p^(j+1))`,
so this corollary proves its non-equality to its index.

Two exact checks illustrate the scope:

| p | j | ell | Proper-power coordinates | Top coordinate | Original root with prime other neighbor |
| ---: | ---: | ---: | :--- | ---: | ---: |
| 7 | 3 | 19 | `0,0` | -3 | 2400; other neighbor 2399 |
| 3 | 8 | 193 | seven zeros | -2 | 19682; other neighbor 19681 |

In the second row, `193` is much smaller than the previous power
`3^7=2187`. The source-closure certificate nevertheless contains no
multiple of `193`, as the theorem predicts. These roots were already
excluded in earlier checkpoints; their role here is to audit the new
general argument, not extend a verification range.

Both are actual even H2 roots. At `2400`, the only composite neighbor
is `2401=7^4` and `7^2<2401`; at `19682`, it is `19683=3^9` and
`3^2<19683`. Trial division checks the prime other neighbors. Literal
canonical arithmetic additionally verifies
`v_19(c(2400))=3` and `v_193(c(19682))=2`, while the corresponding
valuations of the indices are zero. The full root fractions are saved.

## 5. Sharp order-based protection windows

The investigation also gives two exact local statements explaining
where primitive order first loses control. These are logically separate
from the stronger support theorem above.

For `ell>=5` prime and odd `n<4ell-3`, direct substitution in the
canonical recurrence gives

\[
e_\ell(n)=v_\ell(n)
-{\bf1}_{n=2\ell-1}-{\bf1}_{n=2\ell+1}.\tag{1}
\]

Indeed every child is below `2ell-1`, where its only possible
ell-source is the child `ell` itself. For first signed order `j`,
all earlier powers of a different odd prime `p` therefore have zero
ell-coordinate provided

\[
p^{j-1}<4\ell-3.\tag{2}
\]

At equality this can fail: `p=5,j=3,ell=7` gives the displayed
`e_7(25)=1`. Thus this uniform cutoff cannot include its endpoint.

For odd `n<8ell-7`, the exact expanded formula is

\[
\begin{aligned}
e_\ell(n)=v_\ell(n)
&-\sum_{\sigma=\pm1}{\bf1}_{n=2\ell+\sigma}
-\sum_{\sigma=\pm1}{\bf1}_{n=4\ell+\sigma}
+\sum_{\sigma=\pm1}{\bf1}_{n=4\ell+3\sigma}\\
&-2\sum_{\sigma=\pm1}{\bf1}_{n=6\ell+\sigma}
+\sum_{\sigma=\pm1}{\bf1}_{n=6\ell+3\sigma}.
\end{aligned}\tag{3}
\]

Here is a direct proof. Every child `h` is below `4ell-3`. At such
an index the scalar recurrence has positive sources at `ell,2ell,3ell`
and negative contributions at `2ell+/-1,3ell+/-1`. A further return
through `2ell-1` would first reach `4ell-3`, outside the child range.
At the odd root, the positive child sources give multiplicities one,
two and three at the neighbors of `2ell,4ell,6ell`. The negative
children `2ell+/-1` return through quotient two to `4ell+/-1` and
`4ell+/-3`; the negative children `3ell+/-1` similarly return to
`6ell+/-1` and `6ell+/-3`. All higher quotients are excluded by
parity or the strict bound. Combining their signs gives (3).
Retaining `v_ell(n)` rather than a first-source indicator correctly
handles `ell=5,n=25`.

For base `3`, first signed order also excludes every `+/-3` offset:
when `i>=2`, `3^i == +/-3 (mod ell)` would imply
`3^(i-1) == +/-1 (mod ell)` too early. The case `i=1` is below
`ell`. Thus all earlier coordinates vanish under the sharper condition

\[
3^{j-1}<8\ell-7.\tag{4}
\]

Again the endpoint cannot be included: `ell=11,j=5` gives
`81=8ell-7` and `e_11(81)=-1`. These statements are local protection
windows, not claims that a primitive divisor always satisfies them.

## 6. What the classical primitive-divisor theorem supplies

K. Zsigmondy's original paper, *Zur Theorie der Potenzreste*,
Monatshefte fuer Mathematik und Physik **3** (1892), 265–284,
[DOI 10.1007/BF01692444](https://doi.org/10.1007/BF01692444), is
available as an [archived primary scan](https://zenodo.org/records/2131326).
The order-existence statement on printed page 283 was inspected in the
original scan, including its exceptions.

Applied to a positive odd prime base `p` and exponent `2j>=4`, none
of the listed exceptional cases applies. It supplies a prime `ell`
with `ord_ell(p)=2j`, hence `ell|p^j+1` and first signed order `j`.
This is an external classical existence theorem; the new support and
order-window proofs do not assume or reprove it.

That existence statement does not supply the size hypothesis needed
in section 4. The example `Phi_6(19)=7^3` makes this gap concrete:
its only primitive plus-prime is `7`, and `7^2<19^3+1`. The primitive
coordinate happens to survive there with positive sign, whereas `7`
disappears at the first top power for base `17`. A complete route would
still need to show that some available coordinate survives when all
primitive primes lie below the square threshold, or find another
obstruction. Neither has been established here.

There is a deterministic limitation even when primes from **both** top
neighbors are allowed. At `p=47,j=3`,

\[
M=47^3=103823,\qquad
M-1=2\cdot23\cdot37\cdot61,\qquad
M+1=2^4\cdot3^2\cdot7\cdot103.
\]

Every displayed factor is prime, and the largest neighbor-prime square
is `103^2=10609<103824=M+1`. Thus no prime on either side satisfies
the inheritance corollary's square hypothesis. The factors and
inequalities were independently checked exactly. No c-value at this
input, and no new original-root result, is asserted by this example.

## 7. Exact verification and independent review

`primitive_probe.py` uses paired trial divisors and the exact scalar
recurrence for five declared parameter pairs, followed by the single
`Phi_6(19)=7^3` case. `audit_primitive.py` imports no originating evaluator.
It reads the saved probe rows only to obtain the declared parameters and
expected values, then reconstructs every coordinate with a separate
literal quotient-indexed canonical recurrence using `Fraction`. It saves
the complete fractions, checks the two support-closure
examples, and checks (1) and (3) at 148 odd coordinates for the four
fixed primes `5,7,11,19`. The band checks target the displayed formulas;
they do not extend an original-conjecture prefix.

A different research agent independently implemented a forward rational
sieve and reviewed the support proof, including zero-length paths, prime
two, the necessary composite-neighbor hypothesis, and square-boundary
failures. Its artifacts are
`../six_step_track/PRIMITIVE_REVIEW.md`, `review_primitive.py`, and
`primitive_independent_checks.json`.

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/primitive_divisor_track/primitive_probe.py
python research/oeis-2026-12-01/a277439/primitive_divisor_track/audit_primitive.py
```

These are reviewed written arguments and exact arithmetic certificates,
not additional Lean theorems. They leave the original H2 cancellation
problem and the unrestricted A277439 statement open.
