# The integer lattice with actual neighboring divisor sets

1 December 2026. **A277439 remains unsolved.** This continuation gives a
global reconstruction of an actual even H2 root from its composite
denominator children, an exact elimination of the divisor-monotone unit
cone, and an independently checked finite certificate for that cone
through 5001. Several tempting uniform sign arguments fail exactly.

No nonempty binary unit product, divisor-monotone unit relation, or
original counterexample is found. The finite cone certificate has no
proved continuation to arbitrary support. In particular, its own prime
weights already fail as a separator at the known H2 root 18230.

The notation and integral prime basis come from
`../integer_relation_track/README.md`:

\[
c(m)=2^{t(m)}\prod_{p\ {\rm odd\ prime}}c(p)^{\beta_p(m)}.
\]

These coordinates are unique integers. Write
\(S(n)=D(n-1)D(n+1)\). For even \(n>2\), its children form a set
\(A_n\), because the two odd neighbors are coprime. Here H2 means that
every prime factor \(p\) of a **composite** neighbor satisfies
\(p^2<n+1\). Prime neighbors themselves impose no H2 condition.

## 1. The composite support determines at most two actual H2 roots

Let \(n>2\) be even and H2, with at least one composite neighbor. Let

\[
C=\{d\in A_n:d\text{ is composite}\},\qquad
P(C)=\{p:p\mid d\text{ for some }d\in C\}.
\]

**Reconstruction theorem.** If \(C\ne\varnothing\), its exact values
determine at most two possible H2 roots \(n\). They can be constructed
without knowing any valuation of a c-value.

### The one exception to prime recovery

A composite neighbor with exactly two prime factors counted with
multiplicity can occur in H2 only as the lower square \(n-1=p^2\).

For the upper neighbor \(pq=n+1\), its largest prime factor has square
at least \(n+1\). For a lower neighbor \(pq=n-1\) with distinct odd
primes \(p<q\),

\[
q^2-(n+1)=q(q-p)-2\ge 2q-2>0.
\]

Both cases contradict H2. A lower square instead has
\(p^2=n-1<n+1\) and is allowed.

If a neighbor \(m\) has at least three prime factors counted with
multiplicity, every prime factor of \(m\) divides a composite proper
divisor of \(m\). Consequently all selected prime children belong to
\(P(C)\), except possibly the single isolated prime \(p\) supplied by
\(n-1=p^2\). Conversely, every prime in \(P(C)\) is selected.

If \(C\) is empty, a non-twin H2 root therefore has only the child
\(p\) from a lower square and has \(S(n)=c(p)\ne1\). Thus any
remaining non-twin unit candidate must have \(C\ne\varnothing\).

### Recover each branch

Construct a graph on \(P(C)\), joining distinct primes when they both
divide a member of \(C\). Each neighbor with at least three prime
factors contributes one connected component. It is a clique: for any
two distinct prime factors \(p,q\), the composite \(pq\) is a proper
divisor and belongs to \(C\). Different neighbors have disjoint prime
factors, so there are no edges between their components. A prime-power
neighbor contributes a singleton component.

There are at most two components. For a component \(V\), let \(C_V\)
be the composite children whose prime factors lie in \(V\).

* If \(|V|\ge2\), its owning neighbor is
  \(m_V=\operatorname{lcm}(C_V)\). Every full prime-power factor of
  the neighbor occurs in some composite proper divisor, so the lcm
  retains every exponent.
* If \(V=\{p\}\), its owning neighbor is
  \(m_V=p\max C_V\), with
  \(C_V=\{p^2,p^3,\ldots,p^{e-1}\}\) for some \(e\ge3\).

In either case the necessary saturation check is exact:
\(C_V\) must equal **all** composite proper divisors of the reconstructed
\(m_V\). A clique alone does not suffice.

With two components, the two reconstructed neighbors must differ by
two; their midpoint is the only candidate root. With one component and
reconstructed neighbor \(m\), the only possibilities are

\[
\begin{array}{c|c}
\text{candidate root}&\text{required other neighbor}\\ \hline
m+1&m+2\text{ prime},\\
m-1&m-2\text{ prime or an odd prime square}.
\end{array}
\]

A composite other neighbor of larger factor multiplicity would create
another component. Finally check H2 and the exact child set of each
candidate. This proves the stated bound of two and the completeness of
the construction.

For example, \(C=\{9\}\) gives \(m=27\) and precisely the H2 roots
26 and 28. At 26 the isolated selected prime is five, from the lower
neighbor 25. Similarly, \(C=\{15,21,35\}\) gives the two roots 104 and
106. The audit includes these boundaries and eight other prescribed
H2 roots; they illustrate the proof rather than establish it by sampling.

## 2. Exact prime matching for an actual all-ones product

Put

\[
T(C)=\sum_{m\in C}t(m),\qquad
\Gamma_p(C)=\sum_{m\in C}\beta_p(m).
\]

For any root returned by the reconstruction, let \(E\) be empty unless
its lower neighbor is an isolated prime square \(p^2\), in which case
\(E=\{p\}\). Then the exact unit condition is

\[
T(C)=0,\qquad
\Gamma_p(C)=-\mathbf1_{p\in P(C)}-\mathbf1_{p\in E}
\quad\text{for every odd prime }p.
\tag{1}
\]

The proof is simply the unique prime-basis expansion: every composite
coefficient is one, and the selected prime children are exactly
\(P(C)\cup E\), each once. No prime coefficients can be chosen freely.

Thus a positive \(\Gamma_p\) would force a negative prime multiplicity;
a value at most minus two would force a repeated prime. Every prime
dividing a composite child must have coefficient exactly minus one.
Outside \(P(C)\), only the possible lower-square prime can have a
nonzero coefficient, and it must also be minus one.

This is a global equivalence for actual H2 candidates. It does **not**
prove that (1) is impossible. It places the integer-lattice obstruction
and the two-neighbor geometry in the same finite data, avoiding the
invalid assumption that arbitrary positive unit relations cannot occur
inside an actual support.

## 3. Eliminate the prime variables in the divisor-monotone cone

Consider finitely supported real exponents \(a_d\) on odd \(d\ge3\),
with \(a_d\ge0\) and

\[
a_d\ge a_m\quad(1<d\mid m).
\tag{2}
\]

Write \(V a=0\) for vanishing of every ordinary prime coordinate. For
integer or rational exponents this is equivalent to a unit product.
For arbitrary real exponents it is a stronger condition than the single
real logarithmic equation defining a product of one; those statements
are not being identified here.

Let \(b_m=a_m\) on odd composites, set

\[
\Gamma_p(b)=\sum_{m\ {\rm composite}}\beta_p(m)b_m,
\quad
M_p(b)=\max\bigl(\{b_m:p\mid m\}\cup\{0\}\bigr).
\]

**Cone elimination.** A nonnegative composite vector \(b\) extends to
a divisor-monotone vector satisfying \(Va=0\) exactly when

\[
\sum_m t(m)b_m=0,\qquad
\Gamma_p(b)\le -M_p(b)\quad\text{for every odd prime }p,
\tag{3}
\]

and \(b_d\ge b_m\) for every composite proper divisor \(d\mid m\).
The extension is unique: \(a_p=-\Gamma_p(b)\).

Indeed the integer basis forces those prime coefficients. Their
nonnegativity and all prime-to-composite order constraints are exactly
the inequalities in (3); the other order constraints are the stated
composite-to-composite ones. This reduction holds over the reals as well
as over the rationals and integers, since the prime-basis change is an
invertible triangular integer linear map.

For a fixed finite support, if this real cone contains a nonzero vector,
normalization by total mass one gives a nonempty rational polytope. It
then has a rational point and, after clearing denominators, an integer
unit relation. Thus an exact real-cone separator would settle the
integer question on that support. No such separator for every finite
support is established here.

## 4. An exact finite separator through 5001

`monotone_dual_certificate.json` contains 144 nonzero integer prime
weights \(\lambda_p\) and 441 nonnegative integer divisor flows
\(\mu_{d,m}\), all on odd indices from 3 through 5001. Every listed flow
has \(1<d<m\), \(d\mid m\). For each of the 2500 columns define

\[
\nu_n=\sum_p\lambda_p v_p(c(n))
       -\sum_m\mu_{n,m}+\sum_d\mu_{d,n}.
\]

Direct integer recomputation verifies

\[
\nu_n\ge974>0\quad\text{for every declared column }n.
\tag{4}
\]

Hence every nonzero vector satisfying (2) in this domain obeys

\[
\lambda\cdot Va
 =\sum_n\nu_n a_n+\sum_{d,m}\mu_{d,m}(a_d-a_m)
 \ge974\sum_n a_n>0.
\tag{5}
\]

It cannot have \(Va=0\). In particular there is no nonzero rational or
integer divisor-monotone unit relation on these indices, with no bound
on the coefficient sizes. This excludes every nonempty binary
divisor-closed unit product in the declared domain, including actual
even-root denominators whose largest child is at most 5001.

The weights have mixed signs. The certificate excludes a unit product,
and is not a nonintegrality certificate. Its finiteness is essential.

The independent checker is
`../unit_descent_continuation/verify_monotone_dual.py`, with result
`../unit_descent_continuation/monotone_dual_review.json`. It imports no
solver or discovery valuation builder. It independently reconstructs
all 2500 columns, checks the flow signs and exact residuals, and compares
six columns with literal Fractions. The minimum is attained at 4477,
4683 and 4701. The certificate SHA256 is
`9e7d33bdda949379e9a9e4504856b3884aff46c57cf8a5764d89fda846ae511b`.

### Why these weights do not give a universal theorem

The known actual H2 root 18230 has prime lower neighbor and

\[
18231=3\cdot59\cdot103,\qquad
A_{18230}=\{3,59,103,177,309,6077\}.
\]

Extend the saved prime weights by zero. Exact evaluation gives

\[
\lambda\cdot v(S(18230))=-131607<0.
\]

Thus this particular functional already fails on a larger
divisor-monotone binary support. This says nothing about the existence
of a different separator or a unit relation.

Two focused LP checks used this one known obstruction to the fixed
weights; neither built a larger consecutive prefix:

| Declared problem | Numerical result | Scope |
|---|---|---|
| The old monotone cone plus one copy of \(S(18230)\) | Infeasible, 4.22 seconds | No exact certificate extracted |
| All old indices plus only 6077, with \(a_{6077}=1\) and all divisor inequalities | Infeasible, 0.30 seconds | No exact certificate extracted |

Their saved outputs report floating solver results only. The second is
stronger because subtracting a fixed principal ideal from an arbitrary
monotone vector can destroy its monotonicity. Neither numerical result
is used as a theorem.

## 5. Exact failures of simple global signs

### Uniform prime-basis weights cannot work

The divisor-closed product \(D(1455)\) has

\[
T(D(1455))=0,\qquad
\sum_p\beta_p(D(1455))=-13.
\]

If an additive functional assigned every \(c(p)\) the same value
\(w\), singleton prime supports would force \(w>0\) for a strict
positive separator. But this product would have value \(-13w<0\),
independently of the assigned weight on 2. Its smallest nonzero
prime-basis coordinate is also \(\beta_3=-3\), so a fixed positive
smallest-prime lexicographic rule fails as well.

### Source-prime coordinates need not be nonnegative

The exact identity

\[
17=2^7c(3)^3c(5)^{-1}c(17)
\]

gives a negative coordinate at \(c(5)\). A proposed source-prime
nonnegativity statement therefore fails already at source 17.

### An actual principal ideal can have every own coordinate negative

At the actual H2 root \(n=2400\), the opposite 2399 is prime and the
composite neighbor is \(7^4=2401\). Its children are 7, 49 and 343.
Their prime-basis coordinates at seven are respectively 1, 2 and minus
five. Therefore \(\beta_7(D(2401))=-2\). The full exact normal form is

\[
D(2401)=2^{-53}c(3)^{-17}c(7)^{-2}c(11)^{-1}
        c(13)^2c(17)^3c(19)^{-3}c(23)c(43)^{-2}
       =\frac{477420775}{926323347210346778591232}.
\]

Its ordinary seven-valuation is zero. Literal Fraction recursion agrees
with the prime-basis reconstruction.

An example with several own primes is the actual H2 root \(n=4720\):
4721 is prime, \(4719=3\cdot11^2\cdot13\), and

\[
(\beta_3,\beta_{11},\beta_{13})(D(4719))=(-14,-11,-12).
\]

Thus positivity of at least one own prime-basis coordinate is false
even for a prime-opposite H2 principal ideal. This **does not** refute
the weaker possibility that some own coordinate must merely be
nonzero.

For the final requested fixed-table question, exact normal forms of
all 1832 odd composite neighbors \(m\le5001\) have at least one nonzero
own prime-basis coordinate. No all-zero example occurs in that declared
table. This is only a finite observation; universal own-coordinate
nonvanishing remains unproved, and even a one-neighbor result would
still need a coupling argument when both root neighbors are composite.

## Files and status

* `audit_actual_reconstruction.py` is a standard-library audit of the
  reconstruction cases, the exact matching equation, the sign failures,
  literal Fraction identities, and the final fixed-table question.
  `actual_reconstruction_checks.json` records the passed results.
* `monotone_dual_certificate.json` is the exact finite mathematical
  certificate. Its independent verifier and review are cited above.
* `discover_monotone_dual.py`, `monotone_cone_probe.py`,
  `monotone_anchor_probe.py`, and `single_coordinate_probe.py` are
  discovery tools. Their numerical outputs are not substituted for
  exact proofs.

The reconstruction and the cone elimination are global reductions.
The only cone exclusion proved here is finite. The fixed scalar,
uniform-weight, source-coordinate positivity and own-coordinate
positivity shortcuts do not provide the missing universal obstruction.
No genuine descent conditioned on an actual unit equality has been
obtained.
