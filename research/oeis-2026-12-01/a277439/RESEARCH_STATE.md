# A277439 research state

Updated 1 December 2026. **The original conjecture remains unsolved.**
The objective is its exact canonical Lean statement, or a checked
counterexample. None of the partial results below constitutes completion.

## Checked in Lean

- `LargePrime.lean`: positivity, exact valuation recurrence, support bound,
  large-prime obstruction including the square boundary and p=2, the easy
  twin-prime direction, and equivalence of the target with `RemainingH2`.
- `ValuationKernel.lean`: a universal smaller-divisor kernel E(a,t), the
  lower-strip valuation identity, and its noncentral obstruction.
- `KernelParity.lean`: for odd a the kernel has a prescribed sign, and a
  nonzero contributing child cannot cancel with its siblings.
- `GlobalValuation.lean`: the unrestricted prime-valuation identity as a
  finite sum over every prime-power source and every strict kernel band.
  Overlapping bands are retained. Its only main hypotheses are prime p
  and n>0. The source-modulus recurrence and the finite reindexing are also
  proved without a large-prime assumption.
- `EfficientValuation.lean`: when n<p^2, the exact coefficient interval is
  floor(n/(p+1))+1 through floor((n-1)/(p-1)). Sparse gcd recurrences give
  compact certificates. The module proves the witness primes, exact
  valuations, and c(n)!=n unconditionally for the two individual indices
  5,964,153,172,084,899 and 202,605,639,573,839,043.
- `ExtremalFamilies.lean`: c(4p-3)!=4p-3 for every prime p>=7, and
  c(4p+3)!=4p+3 for every prime p>=11. In each case the p-valuation of
  c(n) is exactly one, while p does not divide n.
- `CofactorValuation.lean`: for prime p, positive t, p not dividing t,
  and every proper divisor of t below p, the exact identity
  v_p(D(pt))=tau(t)-1+v_p(c(t)). It also proves the canonical bridge
  between neighboring guarded products and proper-divisor products, a
  conditional original-root obstruction when the other neighbor is prime,
  and v_p(c(d))=0 if kd=p^2+1 with p>=3 and k>=3. The conditional
  obstruction retains an explicit nonzero-coordinate hypothesis.

- `PrimeSquareValuation.lean`: the exact endpoint recurrence and bounds,
  v_p(c(p^2))=2-E((p+1)/2,1) in [1,3] for odd prime p, and strictly
  positive own-prime coordinates for D(p^2*q), q<p prime, and D(p^3).
  It excludes an original n>2 when one neighbor has either of these forms
  and the other neighbor is prime, allowing either orientation. The
  repeated prime in p^2*q is the larger prime; this does not cover the
  previously failed p*q^2 family. These were reviewed written results
  before this formalization, not a newly completed unrestricted proof.

All printed axiom dependencies are exactly `propext`, `Classical.choice`,
and `Quot.sound`. The imported canonical target contains an unproved main,
but none of these results depends on it or on `sorryAx`. The portable
`verify_lean.sh` build of the first three modules passed end to end; see
`complete-lean-audit.log`. The fourth module subsequently passed both the
persistent checker and a standalone Lean 4.33.1 compile, exit 0, with all
six axiom audits standard-only. `EfficientValuation` and `ExtremalFamilies`
also passed standalone builds, exit 0, with thirteen and four standard-only
audits respectively. See `global-valuation-check.log`,
`efficient-valuation-check.log`, `extremal-families-check.log`, and their
build notes. `CofactorValuation` passed the persistent checker and its
standalone pinned compiler, exit 0, with eleven standard-only axiom audits;
see `cofactor-valuation-check.log` and `cofactor_valuation_notes.md`.
`PrimeSquareValuation` passed the selected-module `verify_lean.sh` invocation
with explicit prepared package paths: exit 0, eight standard-only axiom
reports, and a nonempty compiled artifact. See
`prime-square-valuation-check.log` and `prime_square_valuation_notes.md`.
The selected run compares the canonical and seven prerequisite sources
with the checkpoint and retains their individually checked artifacts.
The updated default `verify_lean.sh` includes all eight modules. An optional
rerun of the six unchanged prerequisites was interrupted at ValuationKernel
after canonical and LargePrime completed, with observed exit code 130;
see `six-module-rerun-interrupted.log`. No successful whole-eight-module
invocation is claimed. Each delivered module retains its individual
successful check and standard-only axiom audit.
No full-range finite scan is being relabeled as a Lean-certified computation.

## Reviewed mathematical arguments outside Lean

- The written path-bijection proof of the exact global prime-valuation
  formula has a separate independent review. The formula itself is now
  checked in Lean, as described above.
- The previously reviewed prime-square and prime-cube-neighbor arguments
  are now formalized in `PrimeSquareValuation.lean` as described above.
- Both quadratic families n=2p^2-1 and n=2p^2+1 are excluded for every prime
  p. Their valuations are strictly negative; the exact formulas and all
  small-prime exceptions are in `independent-track/quadratic_family.md`.
- The odd-coefficient sector alone detects every non-twin input, with small
  cases explicitly handled. This does not settle the original problem:
  the even-coefficient sector can oppose and even overtake it.
- An exact quotient-2 elimination replaces even quotients by offsets 3.
  Its two remaining direct child sets are disjoint after explicit small
  cancellations, but their rational prime supports still overlap. No
  descent preserving the original target was obtained.
- A weighted divisor-incidence theorem proves a global sign and strict
  magnitude bound for the full Laurent kernel polynomial P_a(z) at every
  positive real z. Its Liouville-oriented value has nonnegative integer
  coefficients in independent increments w_d-2. An independent review
  gives an explicit chain-coefficient formula and a shorter resolvent
  proof. These are written, reviewed theorems, not Lean results; they do
  not control the individual coefficients selected at a fixed n.
- A coefficient bridge proves the exact support endpoint h(a), obtained
  from descending prime-factor prefixes, and C(a,+/-h(a))=lambda(a).
  An explicit outer region has a controlled sign, and a protected second
  offset is nonzero. Together with exact alias isolation, this proves
  that c(20p-16), c(20p-14), c(20p+14), and c(20p+16) are nonintegral for
  every prime p. For p>=29 the p-valuation is exactly -1. The 36 smaller
  cases have explicit negative-prime certificates independently checked
  by the original rational recurrence. These are reviewed written proofs,
  not additional Lean-certified families. They include H2 index 594.
- A graph-preserving affine lift has an explicit protected multiplicity
  at each neighboring root, proving that its denominator is formally
  nonconstant whenever a neighbor is composite. Specialization remains
  essential: even the H2 graph at n=28 crosses the unit value at a real
  shift between 0 and 1. This does not yield the original noncancellation
  theorem.
- Under the cofactor theorem's hypotheses, a composite cofactor t is
  automatically below p^2. Its entire p-valuation therefore has at most
  two adjacent kernel aliases, without a fixed band cutoff. For odd t
  with t=ap+/-1 the alias is isolated automatically. Writing a=2^r u,
  u odd, gives
  v_p(D(pt))=tau(t)-1+indicator(r even)-(floor(r/2)+1)tau(u).
  For t=q^2, q<p odd primes, cancellation in this +/-1 subcase occurs
  exactly when q^2=2*ell*p-1 for an odd prime ell. For t=qs with distinct
  odd primes q,s<p, it occurs exactly when a is 2*ell^2, 4*ell, 32, or 64.
  These are conditional classifications, not classifications of every
  possible cofactor cancellation. See `cofactor_coupling_track/`.
- For an odd prime p and 1<=s<=p-2, the new near-square formula is
  v_p(D(p^2+s))=sum_{k>=2, k|gcd(p+1,s+1)} E((p+1)/k,(s+1)/k).
  For 2<=s<=p-2 the negative-offset formula replaces p+1,s+1 by p-1,s-1;
  at s=1 on the negative side the value is zero. These general formulas
  recover the earlier classification in `theory/square_boundary_and_series.md`:
  at an original root n=p^2+1 with p>=5, its own-prime denominator coordinate vanishes exactly
  when p+1=3*2^r with r odd. Outside that parameter class the p-coordinate
  proves nonintegrality. The reviewed all-parameter proofs and 506
  independent literal-rational product checks are in
  `cofactor_coupling_track/SQUARE_OFFSET_PRODUCT_REVIEW.md`.
- The exceptional prime p=3*2^43-1 gives the genuine H2 index
  n=696341272097973628072624130 with zero p-coordinate. Thus H1 does
  not automatically dispose of the exceptional square family beyond
  p=5. The same individual input is nevertheless excluded by the prime
  ell=17197934878705583: n=40489819098*ell-4, its only alias is
  C(40489819098,-4)=8, and ell does not divide n. Primality, the H2
  factorization, exact band isolation, and the coefficient were
  independently audited. This is a written exact valuation certificate,
  not a new Lean certificate or a uniform exceptional-family proof.
  See `binary_carry_track/EXCEPTIONAL_SQUARE_FAMILY.md`.

## Cofactor route and its limits

The earlier conversational cofactor note was absent from the latest remote
checkpoint. This pass reconstructed it from the canonical recurrence,
independently checked its bounded ten-band and repeated-largest-prime
arguments, and saved the proofs and reproducible audits in
`cofactor_coupling_track/COFACTOR_INDEPENDENT_REVIEW.md`. The cofactor
identity itself is now checked in Lean as described above.

Three exact examples reject the proposed own-prime shortcuts:

- p=127,t=107^2 gives v_p(D(pt))=-2, disproving an unrestricted
  nonnegative cofactor bound.
- At actual H2 root n=24678, n-1=24677 is prime and
  n+1=23*29*37. The denominator coordinates at 37,29,23 are 0,2,3.
  Thus even a squarefree three-prime neighbor can lose its largest own
  prime when the other neighbor is prime.
- At m=2657*163^2=70593833, both primes dividing m disappear from D(m):
  their valuations are zero. The external coordinates at 2 and 3 are
  -3757 and -1707. Both m-2 and m+2 are composite, so this one-neighbor
  example does not by itself evaluate either original root m+/-1.

All three failures have independent literal rational and scalar-valuation
checks. A targeted parameter experiment for q^2=10p-1, 17<=q<=10000,
contains 163 prime pairs and six simultaneous own-coordinate zeros.
Each of these six has composite m+2, and m-2=(2p-1)(5p+2) is always
composite in this family. This observation does not prove a coupling
theorem with a prime opposite neighbor. See
`cofactor_coupling_track/COUPLING_ATTEMPT.md` and `STRUCTURAL_EXTENSION.md`.

## Current sufficient route under investigation

Binary odd nonintegrality would settle both parities: every nonempty
product of distinct odd-index terms c(d), d>=3, would be nonintegral.
For odd n apply the assertion to {n}; for even non-twin n its denominator
children form a nonempty set of distinct odd indices. This is a valid
reduction, but the stronger assertion is **unproved**.

For a proposed integral product with odd indices at most N and an odd
prime p with N<3p, exact valuation gives the capacity constraint
x_p >= x_(2p-1)+x_(2p+1). No global descent from these constraints is known.
Finite numerical MILP runs through 2,001 report infeasibility; larger and
coefficient-two capped runs timed out. These are solver observations,
not certified finite proofs or a universal theorem. The old positive odd
unit relation uses repeated terms and therefore does not refute the
binary assertion. See `integrality_track/README.md`.

The later `odd_binary_theory_track/README.md` proves the exact next-band
formula for N<5p and p>=5. It also gives a valid descent when a prime
maximum has a prime companion and an integer completion using distinct,
smaller, unselected odd indices. The required disjoint completion has not
been proved to exist. A four-term example at maximum 47 satisfies all
prime-integrality constraints at primes>=5 but overlaps the proposed
completion; its 2- and 3-valuations are negative. A targeted 20,416-case
repair attempt within the existing 5,001 prefix found no integral product.
This excludes only that repair construction, not the full finite prefix.

A proposed principal-divisor shortcut to this route is now decisively
false: an even non-twin H2 input need not have a negative 2- or
3-coordinate in S(n)=D(n-1)D(n+1). At n=18230, n-1=18229 is prime,
n+1=3*59*103, and (v_2(S),v_3(S))=(52,52). Independent exact rational
arithmetic verifies the full product; it is still nonintegral because
v_11(S)=-10. This refutes neither binary odd nonintegrality nor the
weaker joint-nonvanishing candidate. See `binary_carry_track/README.md`.

## Latest continuation: global transformations and local arithmetic

The new operator route gives a triangular, exact rational recursion for

    Q(n) = product_{d=2}^n c(d)^floor(n/d),
    t_q(n) = floor((n-1)/q) + indicator(q divides n+1),
    Q(n) = n! product_{q=2}^{n+1} Q(t_q(n))^mu(q),  n>=2,
    Q(0)=Q(1)=1.

The rounded argument counts multiples of q in the divisor-closed set
{1,...,n-1,n+1}. A separate ternary conjugation and a mixed 2,3 dilation
identity are also proved. A single scalar gauge cannot simultaneously
normalize both dilation coefficients to Laurent monomials. These are
reviewed written identities, not new Lean modules; see
`global_operator_second_track/OPERATORS.md` and the independent review in
`paired_arithmetic_second_track/OPERATOR_REVIEW.md`.

The attractive global integrality consequence is false. At n=22575,
Q(n) has a 150966-bit numerator and reduced denominator
94633984=2^18*19^2. The complete fraction was reconstructed independently
by the rounded-Mobius recursion and by direct expansion of the canonical
recurrence. Source-modulus nonnegativity fails even earlier in its
specific targeted test: u_3(284)=-3, although the full v_3(Q(284))=15.
The declared test stopped at the first negative 2-coordinate, 22575;
no expanded A277439 interval verification is claimed.

A q-integer source deformation recovers the canonical sequence at q=1,
and its cyclotomic exponents are exactly the existing source-modulus
responses. Formal nonconstancy does not imply nonunity at that
specialization. Even the symmetric positive deformation of the actual
H2 denominator at n=26 goes from 27/32 at parameter 1 to
1835001/170000 at parameter 2. Thus it crosses 1. This rules out the
proposed parameter-uniform exclusion argument. See the exact rational
checks and independent review in `q_deformation_track/`.

Own-prime quadratic unit characters do not repair the cofactor route.
For m=373649*1933^2=1396135378361, both own valuations of D(m) vanish,
while the normalized residues are 50027=33218^2 modulo 373649 and
1634=668^2 modulo 1933. Independent computations verify that D(m) is
a square in both corresponding local fields, but D(m)!=1. This is a
failure of the proposed local-square lemma, not an original counterexample.

There is an exact localization reduction. For an even n>2 let
S(n)=D(n-1)D(n+1), let A_n be its actual child multiset, and set
R=rad((n-1)(n+1)). Write x^(R) for removal of all prime powers at
primes dividing R. Under the necessary equality hypothesis
v_r(S(n))=0 for every r dividing R,

    S(n) = product_{d in A_n} (S(d)^(R))^(-1).

All source quadratic-reciprocity factors cancel using those zero
coordinates; no constant negative sign remains. Child nontriviality
cannot simply descend through localization: at the actual H2 root
58906, the child 99 has S(99)=6125/51!=1 but S(99)^(R)=1. This example
does not assert the zero-own-coordinate hypothesis at the root. See
`paired_arithmetic_second_track/README.md` and its independent audits.

The binary descent now permits overlap B intersect R when the reduced
numerator of its overlap product divides the integer completion K.
This is a valid conditional extension, but no required completion is
proved to exist for every selected set. If both elementary deletion
products are nonintegral, no selection-independent family of fixed
completions satisfies this sufficient criterion for all syntactically
possible overlaps; this does not assert that every such overlap is
compatible with an actual integral product.

A separate exact finite certificate excludes every disjoint collection
of the declared companion blocks and 29 specified singletons as a
repair of {83,165}, within the existing 5001 prefix. It verifies all
742 retained block inequalities with nonnegative prime and index
weights and the strict bound -415+343=-72. Two different exact
implementations checked the certificate. It covers the declared block
pool, not all binary odd sets through 5001. Proofs, scope and reproducible
checks are in `binary_descent_second_track/README.md`.

A precise limit on extending the capacity method is now proved. Divide
the saved 31-term positive odd unit relation by its maximum multiplicity
8906678027, attained at index 99. The resulting rational coefficient
vector satisfies 0<=x_d<=1, x_99=1, total mass
42758915695/8906678027>=1, and every prime-valuation equality. Thus the
full box-plus-valuation LP relaxation, even with singleton seed x_99=1,
is feasible for every ambient prefix at least 723. Two exact canonical
implementations verify the point. This does not give an integral binary
product; it rules out an unrestricted infeasibility proof using only
those linear constraints. The restricted {83,165} capacity certificate
is unaffected. See `binary_descent_second_track/fractional_unit_audit.py`
and `independent_fractional_audit.py`.

The floor-carry construction has a new uniform obstruction. Put
F_odd(N)=product_{odd 3<=d<=N} c(d)^floor(N/d). Then for **every N>=2**,

    F_odd(2N) / F_odd(N)^2 is nonintegral.

Each carry exponent is zero or one, so this is a family of binary odd
products. An odd prime 2N/3<p<N gives valuation -2; p=N gives -1.
Nagura's published prime-interval theorem supplies such a prime for
N>=12, and the ten smaller boundary products were checked by literal
rational arithmetic. The same proof applies to asymmetric carries
F_odd(a+b)/(F_odd(a)F_odd(b)) when a<=b, a+b>=24, b<=2a-3.
This is a reviewed written infinite-family theorem with an explicit
classical input, not a Lean theorem or a classification of all binary
sets. It rules out the proposed balanced carry construction but supplies
no reduction of arbitrary neighboring divisor sets to it. See
`binary_descent_second_track/CARRY_CONSTRUCTION.md` and the separate
review in `paired_arithmetic_second_track/`.

## Exact computational evidence

- Consecutive verification through 100,000,000 using valuations at 2 and 3.
- A deterministic squareclass homomorphism excludes squares for every
  non-twin denominator product through 10,000,000.
- All 97 selected large smooth/Pell inputs are excluded. The largest is
  202,605,639,573,839,043; this is not an interval verification to that bound.
- All 160 processed prime-power-neighbor cases are excluded; 46 generated
  cases remain unprocessed. Multiple original or large-prime coordinates
  can cancel before a later prime supplies a witness.
- A focused sector test through 100,000,000 found 11 antiparallel odd/even
  sector pairs, all in H1. Thus the proposed H2-only separation survived
  this finite falsification attempt; it remains unproved.
- The stronger fixed determinant-sign route fails in every residue class
  modulo 6, including H2 index 59,562 in the balanced class. Its exact
  rational recurrence was checked independently. This is a counterexample
  to that proposed lemma, not to the original conjecture.
- A capped triple-Hilbert falsification test through 1,000,000 left 120
  local-filter candidates; full squareclass checks rejected all of them.
  An independent audit checked all saved survivors and the local formulas
  without extending the bound. This does not prove the proposed arithmetic
  obstruction.

These computations are independently cross-checked as described in their
notes. They are not Lean certificates for the full finite ranges and do
not establish the unrestricted conjecture.

## Precise remaining gap

If a non-twin equality existed, every prime factor of each composite
neighbor would have square less than n+1. The checked kernel and global
formula reduce the question to nonvanishing of at least one prime
coordinate of the full noncentral coefficient sum. They do not prove that
such a coordinate always exists.

Useful invariants must use the special pair of neighboring divisor sets.
Generic multiplicative independence is false, even for some divisor-closed
sets. Fixed positivity functionals, largest reachable-prime rules, and
unrestricted sign or dominance rules are false on saved exact examples.
Separate 2- and 3-coordinate cancellations occur, and their odd/even sector
vectors can be antiparallel with ratios on both sides of -1. Treat joint
nonvanishing of these two coordinates, nonsquareness of the full product,
and nontriviality of every composite D(m) as unproved stronger claims.

Further work should seek an actual global obstruction, a descent preserving
the neighboring-divisor structure, or a verified counterexample. Repeating
finite scans or promoting a convenient stronger conjecture to a lemma does
not close the gap.

The latest failed-route analyses are in
`odd_sector_track/h2_separation_attempt.md`,
`independent-track/balanced_h2_falsification.md`,
`independent-track/dyadic_elimination.md`, and `fresh_arithmetic_attempt.md`.
The arithmetic note shows explicitly that cofactor-source norm obstructions
can disappear after descendant corrections. No transfer identity from
child obstructions to root obstructions has been established. A primary-source
follow-up in `independent-track/literature_followup.md` found no applicable
published theorem or complete upstream proof among the sources checked.

The later reviewed developments are documented in
`kernel_polynomial_track/WEIGHTED_KERNEL.md`, its `INDEPENDENT_REVIEW.md`,
`coefficient_bridge.md`, `FAMILY20_INDEPENDENT_REVIEW.md`, and
`affine_descent_track/README.md`. Their independent finite checks support
the written deductions but do not replace the general proofs.

The new endpoint theorem still allows cancellation across different
coefficients: at n=14,p=3 the two extremal terms C(5,-1)=-1 and C(6,-4)=1
cancel. Positivity of whole polynomials, outer coefficients, or parity
sums must not be substituted for the missing joint noncancellation proof.

The cofactor and near-square reductions likewise leave an explicit
cancellation problem. The special paired divisor structure still must
control a coordinate outside the primes of one neighbor when all of
that neighbor's own coordinates vanish. A sign requirement on the 2-
and 3-coordinates cannot supply that control, even in H2.

The next priority is an unrestricted obstruction or a descent preserving
the actual neighboring-divisor structure. The two large formal
certificates validate the method; further sample certification should
not displace work on that universal gap. All eight delivered proof modules
are checked. New or unfinished files in a later workspace are not checked
merely because they import them.
The historical prime-square draft remains unchanged as unverified text in
`unverified_prime_square_draft/`. This continuation repaired its actual
elaboration errors and separately delivered the checked eighth module,
`PrimeSquareValuation.lean`. The old draft itself is not retroactively
certified. Intermediate failed checks, an empty serialized artifact during
a resolved disk-full event, and interrupted prerequisite rebuild attempts
are distinguished from the final successful script run in the build notes.
