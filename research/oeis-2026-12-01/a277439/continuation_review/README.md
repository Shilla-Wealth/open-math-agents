# Coordinating review of the new continuation

1 December 2026. Base checkpoint: `2a695d6f3619d79e154454d935017e0c58130d8f`.
The concurrent checkpoint `a226a7a255394db243c126d0f9637f00be84f022`
was received before the branch update and integrated in full. Its
reconstruction argument and the `(0,4)` prime-basis audit overlap parts
of this independently developed continuation; those overlaps are not
claimed as separate original-input coverage. The prior checkpoints and
the nine individually checked Lean modules are retained. **The original theorem is still open.** This review accepts
new written partial theorems and exact failures; it does not certify the
unrestricted target or claim another Lean build.

## 1. Prime-basis square and neighboring families: accepted

I independently audited
[`../unit_constraint_track/PRIME_BASIS_SQUARE.md`](../unit_constraint_track/PRIME_BASIS_SQUARE.md).
For an odd prime `p`, let `B_p` be the coordinate of `c(p)` in the integral
multiplicative basis `2,c(q)` and put `b_p(x)=B_p(c(x))`. The new positive
edges in its contracted recurrence are essential: an edge through a prime
factor of a composite index has form `x=hk*d+h*epsilon`, with `h,k>=2`.
Its offset has defect at least two relative to `hk`. Thus an extremal
affine path can use only original quotient-two edges.

The lower-square closure and upper-square endpoint arguments are valid.
For a child `d=R/k` of `R<=p^2-1`, a source path forces `kQ<=p`; its
offset cannot be congruent to `+/-1 mod p`. For `R=p^2+1`, the only
possible path has `k=2`, `Q=(p+1)/2`, offset `-(Q-1)`, and terminal `p`.
It is unique and survives only if every nonterminal index is composite.
In particular the initial child cannot be allowed to bypass a prime
stop. The case `p=3` stops at the prime 5. For larger Mersenne primes,
the possible path length is even. These facts prove

\[
b_p(p^2)\in\{1,2\},\qquad
B_p(D(p^3))\in\{2,3\},\qquad
B_p(D(p^2q))\in\{3,4\}\quad(q<p\text{ odd prime}).
\]

On a prime or semiprime opposite branch, every proper-divisor term is
an odd-prime basis element different from `c(p)`. Its `B_p` coordinate
is therefore zero. A prime-square opposite branch contributes its prime
once. This proves both asserted original-input exclusions, including
semiprime opposite neighbors. It also justifies the stated classification
of hypothetical even unit supports with at most two composite children.

A second independent algebraic and literal-rational audit is saved in
[`../squareclass_global_track/PRIME_BASIS_SQUARE_REVIEW.md`](../squareclass_global_track/PRIME_BASIS_SQUARE_REVIEW.md).
The exact path proof, not the finite examples, supplies the uniform
quantifier. No universal own-prime basis-survival theorem is inferred.

I also accept the exact support reconstruction in the adjacent
`unit_constraint_track/README.md`. Gcd-connected components cannot cross
the two coprime branches. A composite-bearing branch has at least three
prime factors with multiplicity; this supplies both its connectivity and,
when it has two distinct primes, the divisors `m/p,m/q` whose lcm is m.
The prime-power case recovers `m=p*lcm(C)`. The required equality with
the **complete** proper-composite-divisor set is retained. The unique
prime-basis completion then gives precisely the four listed possible
neighbor shapes, with their gap of two. Sufficiency as well as necessity
is proved. This reconstructs at most two candidate roots from a nonempty
composite set; it does not reduce their size or prove infeasibility.

## 2. Exact seven-band cancellation: accepted

I independently checked the complete proof in
[`../odd_root_pair_track/band_extension_review.md`](../odd_root_pair_track/band_extension_review.md).
Under `p>=11`, `M<7p`, and `n+1<p^2`, with `n>2` even and `M` the actual
largest child, its thirteen listed nonzero coordinate positions are
complete. The small kernel polynomials, parity restriction, strict
`a>=8` lower bound, and higher prime-power exclusion justify this list.

For selected positions `d,e`, write their owning neighbors as `rd,se`.
The equations `rd-se in {0,+/-2}`, with odd `r,s>=3`, give the claimed
coexistence restrictions. I checked every cleared inequality; all six
are strictly valid already at `p=11`. In the only exceptional case,
the coefficient-two and coefficient-six positions force `r=3s`, equal
owners, and `e=3d`. Divisor closure then forces the pair

\[
\{2p+\varepsilon,6p+3\varepsilon\},\qquad\varepsilon=\pm1.
\]

These two terms have coordinates `-1,+1`. Thus zero total coordinate
means either empty individual support or exactly this pair. The
`M>=2403` consequence for a hypothetical unit follows from the already
proved composite-maximum condition and the explicit size inequality.

The fixed H2 failure at `n=568,p=31` was first obtained by the coordinator's
literal canonical fractions, then independently reproduced by the other
researcher. `verify_review.py` preserves that separate calculation. The
all-parameter family `n=9(2p+/-1)+/-1`, `p>=19`, is a consequence of the
classification; its zero selected coordinate is not a rational unit
identity and is not an original counterexample.

## 3. Odd residual sign and H2 distinctions: accepted with stated limits

The prime-power scalar recurrence and the separate Fraction-first audit
agree on `T(c(19683))=10`, `T(D(19682))=-234`, and
`T(D(19684))=233`. Thus unrestricted odd-root positivity fails. This
input is H1, so H2-only paired positivity remains unproved and unrefuted
by that example.

The negative even term `2170` and negative pair `165,330` have independent
exact certificates. Their even-`L` embeddings are actual odd H2 parents:
both neighbor factorizations and the strict prime-square bounds follow
directly from `L(2L-3)^2-1`. These embeddings refute local positivity
inheritance, not full-parent positivity. Neither large parent product
was computed or claimed to be a counterexample.

The five H2 square-family values were recomputed using the coordinator's
separate integer evaluator. The record is
[`coordinating_checks.json`](coordinating_checks.json). All five remain
positive; this is explicitly finite evidence without an induction.

## 4. Remaining gap

The later targeted own-basis checks expose a real limitation: at
`m=373649*1933^2`, both own basis coordinates vanish. A fresh independent
scalar implementation with exactly certified factorizations agrees with
the contracted evaluator. This is a branch-only failure; it is not a
unit identity. Neither possible opposite neighbor is prime or semiprime,
so it does not refute an additional hypothesis restricting that opposite
branch. At the other declared saved prime-opposite case, the two new
coordinates are `(0,4)` and do supply an obstruction.

The conditional `q^2=10p-1` cancellation proof is also accepted. At
`10p-2`, the residue bound excludes every cofactor larger than two. The
remaining child `5p-1` has only a single possible affine path: total
coefficient five cannot contain a positive factor-prime edge. Its even
composite starting index prevents a prime stop. The corresponding
`10p` product has precisely three nonzero coordinates, each one. Their
difference gives `b_p(q^2)=-2`, hence `B_p(D(pq^2))=0`. The displayed
factorization of `pq^2-2`, with the factors two and five removed as
specified, indeed gives three integers greater than one.

I audited the subsequent
[`../prime_fourth_basis_track/README.md`](../prime_fourth_basis_track/README.md).
Its affine closure proof works with the composite modulus `P=p^2`, so
all contributing terminals at the cubic neighboring products have
p-valuation exactly one. The exact endpoint equations and congruence
`k | h^3-1` are valid. The negative endpoint `h=-(p+1)` is excluded by
the required parity argument; it cannot simply be rounded away. These
facts do not align path signs or prove fourth-power nonvanishing. The
eight finite scalar rows are not independently certified rational
counterexamples and are not presented as a general proof.

I separately audited the F2 proper-divisor Frobenius identity, its explicit
noncommutation with the neighbor shift, the exact square from the closed
set `{3,5,7,15}`, and the ordinary-source square proof for the conditional
twin-prime-parameter family. Those statements are valid. Infinitely many
parameters are not asserted. The root-specific three-source span condition
is expressly a candidate, not a theorem justified by finite survival.

The new basis coordinate proves a larger set of low-complexity neighbor
families. The seven-band theorem specifies a necessary pattern for a
hypothetical unit. Neither provides a global nonvanishing argument when
the actual neighboring ideals have larger composite supports, nor a
reduction to a smaller original unit root. The distinct proposed H2
squareclass-span obstruction also remains unproved. No completion is
claimed, and the original task should remain active.
