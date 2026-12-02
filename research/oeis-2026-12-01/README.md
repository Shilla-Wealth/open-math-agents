# OEIS research checkpoint — 2 December 2026

This branch records an ongoing research attempt on A277439, A398769 and
A401001. **None of the three unrestricted conjectures has been solved by
this work.** The computational results are exact-arithmetic experiments,
with the independent checks described below; they are not Lean certificates
for the full searched ranges. No claim is made that these finite bounds are
new relative to all prior research.

## Results

| Target | Work completed | What remains |
| --- | --- | --- |
| [A277439](https://lefttosolve.com/p/oeis-a277439) | **Nine existing individually Lean-verified modules**, an additional standalone Lean-checked source-path theorem, reviewed finite-state ray formulas, complete multiplier classifications, and a fourth-power persistence theorem; earlier consecutive scan through 100,000,000 unchanged | Prove a global obstruction in the remaining small-prime-factor case |
| [A398769](https://lefttosolve.com/p/oeis-a398769) | No counterexample through 23 decimal digits, also excluding 24 digits by parity; the 5/7-only branch checked through 10,000,000 digits | A bound valid for arbitrary digit length |
| [A401001](https://lefttosolve.com/p/oeis-a401001) | Exhaustive scan through 100,000,000, plus 1,005,879 selected structured candidates up to 10^18; no counterexample | A structural obstruction or a counterexample outside the tested sets |

The structured A401001 search is not exhaustive through 10^18 and overlaps
the ordinary scan. The 5/7-only A398769 bound does not apply to the mixed
3/9 branch.

## Latest A277439 continuation

The 2 December continuation begins at `4d682d3015` and preserves that
checkpoint. Before saving, the concurrent checkpoint `600d8df008` was
imported and preserved in full. The [current research state](a277439/RESEARCH_STATE.md)
records the new results and precise remaining gap. The unrestricted theorem is
still open; the original verification interval has not been extended.

The [finite-state theorem](a277439/smooth_multiplier_track/README.md)
expresses every fixed primitive kernel ray `C(ad,bd)` as a rational
formal series with exactly `2a-1` states and prime variables below `2a`.
It works for all positive multipliers and arbitrary reduced `0<b<a`.
The non-extremal ray `C(4d,d)` now has a complete signed binomial formula,
and its divisor sums have an exact all-parameter zero classification.
This classifies the complete prime coordinate of
`n=u*(4p+/-1)+/-1` for every odd `u>1`, `p>4u`.

The [arbitrary-offset multiplier theorem](a277439/dyadic_multiplier_continuation/GENERAL_DYADIC_MULTIPLIERS.md)
extends the earlier dyadic extremal-ray result and excludes
`n=5*2^t*(8p+/-3)+/-1`, `p>40*2^t`, for every `t>=0`.
The [fourth-power theorem](a277439/fourth_power_continuation/README.md)
proves `v_ell(D(p^4))=-tau(h/2)<0` when
`p^2+1=h*ell` and `p>=h(h+1)` with both p and ell prime.
It supplies a general replacement witness for a new actual H2 example
at which the previously proposed own-basis detector cancels.

Two exact [failure certificates](a277439/prime_basis_h2_continuation/README.md)
clarify the remaining work: fourth-power own-basis nonvanishing fails
at `p=367`, and all own basis coordinates can vanish simultaneously
at a certified prime-opposite H2 root. Both roots are excluded by
independently verified ordinary prime coordinates. Neither is an
original-conjecture counterexample. The written proofs have independent
mathematical reviews and exact reproducible audits.

The arithmetic [source-path exclusion](a277439/smooth_multiplier_track/formal_core/README.md)
also compiled independently twice in Lean 4.33.1, with only the standard
three axioms. This new standalone theorem is distinct from the unchanged
nine canonical modules: its connection to the original imported kernel
remains a written proof, because the full-import build did not complete.

## Concurrent continuation retained: sharper minimal support and failed bridges

The following developments arrived in `600d8df008` during this pass.

That parallel pass started from `4d682d3015c7e42fa24f31bddf5eb239ef30a5ec`
and preserved that complete checkpoint. **A277439 remains unsolved.** The
nine checked Lean modules and the original consecutive verification
interval are unchanged. The other two projects retain their earlier
records; this continuation works only on A277439.

The new [prime-basis size theorem](a277439/minimal_support_continuation/README.md)
proves, for odd primes q<p,

    q^2 < 10p-1  implies  B_p(D(p*q^2)) >= 1.

It excludes the corresponding original root whenever its opposite
neighbor is prime or semiprime. The argument classifies every positive
prime-basis column below 5p, retains prime-index stops, and shows that
the two neighboring divisor lists of q^2 can select at most one positive
column. The threshold is sharp for this scalar criterion: the previously
proved family q^2=10p-1 has coordinate zero.

Together with a new elementary congruence argument, the remaining
**even H2 unit candidate with exactly two composite children** must have
a **prime** opposite neighbor and either a p^4 branch, or a p*q^2
branch with q<p<=(q^2+1)/10. Every semiprime-opposite possibility in
that H2 support class is arithmetically impossible. This tightens a
necessary structural condition; it does not eliminate all such roots.

The [independently reviewed ray theorem](a277439/ray_independent_continuation/RAY_REVIEW.md)
now also yields a [companion-prime repair](a277439/ray_independent_continuation/README.md).
In its odd-multiplier zero classes, any available prime at an odd step
of the threefold companion chain gives a full denominator valuation
of -1. A fixed covering system, however, makes every odd companion
composite at an actual certified H2 root. Another prime detects that
example, so the covering system limits this proof route without
refuting the original conjecture.

Two formerly open sufficient lemmas are now disproved by exact,
independently reviewed arithmetic. [Odd-H2 height positivity](a277439/odd_height_h2_continuation/README.md)
fails at n=1405 with height -10 and at n=243587 with height -912,
the latter even having ordinary two-adic denominator coordinate zero.
The [unrestricted fourth-power scalar](a277439/minimal_support_continuation/README.md)
vanishes at p=269, including an actual semiprime opposite neighbor;
that example is H1. The p=367 certificate in the current continuation
above additionally refutes the prime-opposite/H2 scalar detector.

Finally, the [squareclass continuation](a277439/squareclass_descent_continuation/README.md)
proves that the proper-divisor and neighbor operators still fail to
commute modulo the three root source classes. It gives an exact
smaller-index identity S(n)*K_n=J_n, but its transformed support need
not be the divisor pair of any original root. The full H2 noncancellation
problem remains the priority. Detailed review scopes and reproducible
checks are linked from the [current research state](a277439/RESEARCH_STATE.md).

## Prior A277439 continuation: prime-basis families and seven bands

This pass began at checkpoint `2a695d6f` and preserves the parallel
checkpoint `a226a7a2` received before saving. It adds reviewed written
proofs and exact independent checks. **The original theorem remains open.**
The nine existing Lean modules and the original verification interval are
unchanged. The [current state](a277439/RESEARCH_STATE.md) records the complete
scope and the [coordinating review](a277439/continuation_review/README.md)
records the proof audits.

In the integral multiplicative basis `2,c(r)` for odd primes r, the new
[square-coordinate theorem](a277439/unit_constraint_track/PRIME_BASIS_SQUARE.md)
proves that the `c(p)`-coordinate of `D(p^3)` is in `{2,3}`, and that of
`D(p^2*q)` is in `{3,4}` for odd primes q<p. These positive coordinates
exclude an original root with one of those neighbors when the other
neighbor is **prime or semiprime**, including a prime square. The latter
case extends the earlier prime-opposite families. The independent audit
includes literal rational reconstruction, and the proof handles prime
stops in its contracted recurrence explicitly.

An [exact support reconstruction](a277439/unit_constraint_track/README.md)
uses the composite children to recover their owning neighboring divisor
ideals and the unique required prime completion. Together with the new
families, it rules out a non-twin even unit support with at most one
composite child. With exactly two, only a `p^4` branch or a `p*q^2` branch
with q<p remains, opposite a prime or semiprime. The latest continuation
above tightens this historical reduction inside H2 and adds a sharp
size exclusion; the surviving prime-opposite forms remain open.

The [seven-band theorem](a277439/odd_root_pair_track/band_extension_review.md)
classifies all coordinate cancellation under `p>=11`, `M<7p`, and
`n+1<p^2`, where M is the largest actual child of an even root. Zero
total coordinate means either no individually nonzero child or exactly
the same-branch pair `{2p+epsilon,6p+3*epsilon}`, epsilon=+/-1, with
coordinates -1,+1. The exact H2 example n=568 shows why this exception
is necessary. The pair cancels one coordinate and is not a rational
unit.

The continuation also certifies failures that prevent overstating these
results. The unrestricted odd-root residual sign reverses at `3^9`;
that example is H1. The latest continuation above separately refutes
H2-only positivity. Both own
prime-basis coordinates vanish at the saved branch `373649*1933^2`, so
changing basis does not prove unrestricted own-prime detection. Finally,
`c(3)c(5)c(7)c(15)=(15/32)^2` refutes generic nonsquareness for odd
divisor-closed products. The actual H2 squareclass-span candidate is
still explicitly unproved. These results and their limits are preserved
in the [odd-root](a277439/odd_root_pair_track/README.md),
[own-basis](a277439/unit_constraint_track/OWN_BASIS_LIMIT.md), and
[squareclass](a277439/squareclass_global_track/README.md) notes.

## Most promising mathematical development

### Parallel continuation retained: exact source and divisor-closure reductions

The [current research state](a277439/RESEARCH_STATE.md) records the latest
reviewed deductions and their remaining obligations. The nine checked Lean
modules are unchanged in this continuation.

For the exceptional square family, a new
[written theorem](a277439/exceptional_square_continuation/README.md)
evaluates its highest dyadic source as `tau(3*2^(r-1)-1)-1` and proves
that every higher source vanishes. It leaves an explicit lower-source
sum to control. A separate [all-band identity](a277439/unit_descent_continuation/README.md)
retains every prime-power source and reduces a possible unit equality to
exact balances between a negative central sector and all wrapped terms.
Two actual H2 cancellations show why that balance cannot be replaced by
a one-coordinate sign assertion. Both written arguments received
independent review; neither proves the original conjecture.

An exact [finite divisor-monotone certificate](a277439/unit_descent_continuation/MONOTONE_DUAL_REVIEW.md)
excludes every nonzero rational-exponent unit relation on odd indices
through 5001 whose exponents decrease along divisibility. All 2500
canonical columns and 441 integer flows were independently audited.
This is a finite structural result, not a universal extension or a new
original-conjecture scan. The complete audit of two newly read external
examples also rules out squarefree own-prime survival and unrestricted
joint 2/3 detection; see [the attributed audit](a277439/external_note_audit/README.md).

### Checked large-prime obstruction and prior developments

For A277439, write the rational recurrence as

    c(n) = n / (D(n-1) D(n+1)),
    D(m) = product of c(d) over divisors 1 < d < m of m.

A Lean-checked theorem establishes the following special case: if a composite
neighbor of n has a prime divisor p with p^2 >= n+1, then c(n) != n.
The source is [LargePrime.lean](a277439/LargePrime.lean). It uses the canonical
recurrence and covers both equality at the square threshold and p=2. Its
principal theorem has only the standard Lean axioms `propext`,
`Classical.choice`, and `Quot.sound`; it does not depend on the unproved
canonical `main` theorem or on `sorryAx`.

The [proof guide](a277439/formal_proof_guide.md) explains the checked
divisor-count induction. The original divisor-path argument is in
[large_prime_lemma.md](a277439/large_prime_lemma.md), with a boundary review in
[independent_review.md](a277439/independent_review.md).

More explicitly, when n=ph+epsilon, h>=2, epsilon is -1 or +1, and
n+1<=p^2, write h=2^a u with u odd. The argument yields

    v_p(c(n)) = -((floor(a/2)+1) tau(u) - indicator(a is even)) < 0.

This exact closed-form formula was reviewed and checked against two
independently implemented finite recurrences. **The Lean proof establishes
the valuation bound and non-equality directly; it does not formalize this
closed-form formula.** No claim of originality or external peer review is
made.

The two-valuation scan through 100,000,000 found no non-twin center with
both coordinates zero. A subsequently read example by @cheniverse,
independently audited in [external_note_audit](a277439/external_note_audit/README.md),
refutes the unrestricted extension: at n=323755688688 both coordinates
vanish, but the 603523-coordinate is one. That input is already covered
by H1. The restricted H2-only two-coordinate candidate remains unproved.
An independently implemented squareclass homomorphism certifies that every
non-twin denominator product through 10,000,000 is nonsquare. Nonzero images
are deterministic certificates of nonsquareness; the searched range is not
a universal proof or a Lean-certified computation.

The targeted continuation excluded every input between 10^8 and 10^18 for
which both neighbors use only primes at most 47: there are 84 such inputs
in that range. A separate Pell family added 13 inputs. **All 97 selected
inputs are now excluded**, including 202,605,639,573,839,043. This does not
verify every integer below that largest input.

Three targets that exceeded the original low-prime recursion budget were
resolved by a new support-pruned evaluator, then independently verified by
a small signed-path kernel and exhaustive trial-division primality checks.
See [the three witnesses and review](a277439/sparse_witness_review.md) and
[completed target summary](a277439/completed_large_target_summary.json).

Two of those individual large witnesses now have complete Lean proofs in
[EfficientValuation.lean](a277439/EfficientValuation.lean):
5,964,153,172,084,899 and 202,605,639,573,839,043. The module proves the
chosen primes with Lucas certificates, reduces the valuation formula to
one kernel coefficient for each input, and proves c(n)!=n without an
unproved primality assumption. The [certificate notes](a277439/efficient_valuation_notes.md)
and [standalone log](a277439/efficient-valuation-check.log) record the
exact scope and standard-only axiom audit. These are two individual
formal certificates; the remaining selected-input computations retain
their earlier exact-arithmetic status.

The universal lower-strip identity is now checked in
[ValuationKernel.lean](a277439/ValuationKernel.lean), with an
[independent review](a277439/independent-track/kernel_review.md). It expresses
v_p(c(a(p-1)+t)) by a small integer kernel E(a,t), under explicit bounds.
For odd a, [KernelParity.lean](a277439/KernelParity.lean) proves that the
kernel's contributing terms cannot cancel: one nonzero child suffices.
Both developments use only the standard Lean axioms. They do not establish
that every unresolved n admits such a prime witness.

Further [mathematical notes](a277439/h2_formal_notes.md) give reflected
formulas and prime-power arguments. The prime-square valuation and
prime-cube-neighbor obstruction are now formalized in PrimeSquareValuation,
described below. Other reflected identities and closed forms retain their
written-proof status; they are not all separately Lean-verified.

The subsequently derived [global coefficient formula](a277439/power_neighbor_track/README.md)
expresses every prime valuation as a finite sum of the same universal
coefficients over all prime-power sources and all possible bands. Its
[independent review](a277439/independent-track/global_kernel_review.md)
checks the full path correspondence, including overlapping bands and prime
2. The unrestricted identity is now also proved in
[GlobalValuation.lean](a277439/GlobalValuation.lean). The standalone compiler
exited 0, and all six printed axiom dependencies are exactly the standard
three axioms; see the [build notes](a277439/global_valuation_build_notes.md)
and [compiler log](a277439/global-valuation-check.log). This identity does
not by itself prove that one prime coordinate must survive cancellation.

A new [weighted-kernel theorem](a277439/kernel_polynomial_track/WEIGHTED_KERNEL.md)
proves a sign and magnitude bound for each entire Laurent coefficient
polynomial at every positive real argument. Its
[independent review](a277439/kernel_polynomial_track/INDEPENDENT_REVIEW.md)
gives an explicit expansion with nonnegative integer coefficients in the
independent weight increments. This is a reviewed written result, not a
Lean proof or a fixed-index noncancellation theorem. A separate
[affine-lift argument](a277439/affine_descent_track/README.md) identifies
protected root multiplicities and precisely exhibits why its real-variable
specialization argument fails.

The subsequent [coefficient argument](a277439/kernel_polynomial_track/coefficient_bridge.md)
finds the exact support endpoints and a region where coefficients cannot
cancel. It proves that **c(20p-16), c(20p-14), c(20p+14), and c(20p+16)
are nonintegral for every prime p**. For p>=29 the p-valuation is exactly
-1. The 36 smaller cases have explicit exact certificates checked by a
separate original-recurrence implementation. The
[independent family review](a277439/kernel_polynomial_track/FAMILY20_INDEPENDENT_REVIEW.md)
gives a short self-contained coefficient proof and exhibits H2 index 594.
These four families are written proofs, not additional Lean theorems.

The two families in [ExtremalFamilies.lean](a277439/ExtremalFamilies.lean)
are Lean-checked: **c(4p-3)!=4p-3 for every prime p>=7**, and
**c(4p+3)!=4p+3 for every prime p>=11**. Each has p-valuation one while p
does not divide its index. The [standalone log](a277439/extremal-families-check.log)
records exit 0 and the standard-only axiom audit.

Using that formula, a further [reviewed proof](a277439/independent-track/quadratic_family.md)
excludes **both n=2p^2-1 and n=2p^2+1 for every prime p**. For odd p, every
minus instance lies in the residual H2 class; only part of the plus family
does. The independent exact checks cover both signs for 37 primes and
2,816 auxiliary coefficient identities. The infinite conclusions rest on
the written proofs, not those finite checks. These family proofs have not
yet been formalized in Lean.

A separate [power-neighbor search](a277439/power_neighbor_track/README.md)
excluded 160 selected prime-power cases and left 46 eligible cases
unprocessed. It found additional exact cancellations of the original
neighbor primes, then certified non-equality using other primes. Its counts
must not be added to the earlier 97 as if the datasets were disjoint.

The new [CofactorValuation.lean](a277439/CofactorValuation.lean) proves
the exact identity

    v_p(D(pt)) = tau(t) - 1 + v_p(c(t))

for prime p, positive t, p not dividing t, and all proper divisors of t
below p. It uses the canonical rational recurrence, including an explicit
bridge to its guarded neighboring products. Its conditional original-root
obstruction requires a nonzero coordinate and a prime other neighbor;
it does not assume that the coordinate always survives. The
[standalone log](a277439/cofactor-valuation-check.log) records exit 0 and
eleven standard-only axiom audits. The [formalization notes](a277439/cofactor_valuation_notes.md)
state the exact hypotheses and the additional support-vanishing theorem.

The eighth module, [PrimeSquareValuation.lean](a277439/PrimeSquareValuation.lean),
proves v_p(c(p²))=2-E((p+1)/2,1), between one and three, for every odd
prime p. Consequently v_p(D(p²q))>=3 for primes q<p, and
v_p(D(p³))>=2. These yield canonical c(n)!=n whenever one neighbor has
the stated form and the other neighbor is prime. The repeated prime in
p²q is the larger one. The [script log](a277439/prime-square-valuation-check.log)
records exit 0 and eight standard-only axiom reports; the
[formalization notes](a277439/prime_square_valuation_notes.md) give the exact
scope and reproduction command. This formalizes earlier reviewed partial
arguments, not the unrestricted cancellation claim.

For composite t, the cofactor hypotheses force t<p², leaving at most two
adjacent kernel aliases. In the subcase t=ap±1, a
[reviewed classification](a277439/cofactor_coupling_track/PM_ONE_CLASSIFICATION_REVIEW.md)
describes cancellation exactly for square and distinct-prime cofactors.
The [coupling attempt](a277439/cofactor_coupling_track/COUPLING_ATTEMPT.md)
shows why this alone does not provide a surviving prime: both primes
dividing 2657·163² have zero valuation in its D-product, while external
prime coordinates remain nonzero. Separate literal rational arithmetic
checks the critical failures. These are failed stronger lemmas, not
counterexamples to A277439.

A further [near-square product formula](a277439/cofactor_coupling_track/SQUARE_OFFSET_PRODUCT_REVIEW.md)
evaluates v_p(D(p²±s)) for every odd prime p and 1≤s≤p−2, with the
negative boundary s=1 handled separately. It recovers the previously known
classification at n=p²+1, p≥5: the p-coordinate
cancels precisely when p+1=3·2^r with r odd; outside that class c(n) is
nonintegral. The written proof has been independently reviewed and checked
against 506 literal-rational product cases. These general formulas are not
additional Lean certificates or a proof of the unrestricted statement.

Within that exceptional class, an
[exact H2 example and complementary certificate](a277439/binary_carry_track/EXCEPTIONAL_SQUARE_FAMILY.md)
rule out an automatic application of the large-prime theorem. For
p=3·2^43−1, the root n=696341272097973628072624130 is in H2 and its
p-coordinate is zero. A different prime ell=17197934878705583 has
v_ell(c(n))=8 while v_ell(n)=0, certifying c(n)!=n. Independent trial
division and a Lucas certificate establish the required primality;
the valuation reduces to a single exact kernel coefficient. This is
one rigorously audited written certificate, not a universal proof or
an interval extension to that large index.

## Parallel A277439 continuation: integral relations and divisor closure

A new [divisor-closure theorem](a277439/primitive_divisor_track/README.md)
proves that if M is next to a multiple of a prime ell and M<ell^2,
every proper-divisor term c(d) of M has zero ell-valuation. Combining
this with the checked large-prime theorem gives a guarded inheritance
result: for odd primes q,ell and j>=1, if ell divides q^j-1 or q^j+1
and q^j+1<=ell^2, then v_ell(D(q^(j+1)))<0. This can exclude an
original root with that prime-power neighbor and a prime other neighbor.
It does not assert that every prime power has such a witness. The
[independent review](a277439/six_step_track/PRIMITIVE_REVIEW.md) also
checks precise failures of primitive-order protection: a prime can
occur earlier in the dependency tree, or cancel at its first signed
power occurrence.

The ninth module, [DivisorClosure.lean](a277439/DivisorClosure.lean),
formalizes the p>=3 support vanishing, exact full-divisor and prime-power
identities, and the guarded original-root consequence. The selected
pinned verifier completed with exit 0, seven standard-only axiom reports,
and a nonempty compiled artifact. See the
[compiler log](a277439/divisor-closure-check.log) and
[formalization notes](a277439/divisor_closure_notes.md) for precise
hypotheses and reproduction. The unrestricted target is not proved.

A separate [actual-support argument](a277439/integer_relation_track/ACTUAL_SUPPORT_DESCENT.md)
uses the largest proper-divisor child M. For an even root, if an odd
prime ell divides M-1 or M+1 and ell^2>=n+1, it proves
v_ell(S(n))<0 and c(n)!=n. A general residue/cofactor support theorem
leaves at most two contributing children across the complete root pair,
and both coordinates are negative. The required prime does not always
exist: the explicitly factored H2 example 311468 has M=47^3 but no
prime at M-1 or M+1 meeting that square threshold.

A tighter first-band result does not need the root square bound.
If M=2ell+/-1 for a prime
ell and its branch cofactor q satisfies q+2<ell, it proves
v_ell(S(n))=-1 and v_ell(c(n))=1. The cofactor condition is automatic
when M is composite and ell>=7. With q=3 this excludes all four
families n=6ell-4,6ell-2,6ell+2,6ell+4 for every prime ell>=7,
without assuming a prime other neighbor. The
[independent review](a277439/primitive_divisor_track/MAXIMUM_COMPANION_REVIEW.md)
checks both complete-support arguments and strict endpoints. These are
written universal partial proofs, not a new Lean module or a complete
descent for arbitrary maxima.

The [integer-relation continuation](a277439/integer_relation_track/README.md)
gives an explicit Z-basis of all signed odd unit relations for every
cutoff at least 45. On the fixed saved 31-term positive support, an exact
determinant 8906678027 proves its integer kernel is generated by the
saved primitive vector. Every nonzero nonnegative unit relation on
that support therefore repeats index 99 at least that many times.
This does not extend to additional indices.

The same track proves that **every finite odd support embeds in an actual
H2 support**: choose an odd common multiple L>=3 and set
n=L(2L-3)^2-1, whose other neighbor is (L-2)(2L-1)^2. Both neighbors
are composite and satisfy H2. Thus support independence cannot be the
missing argument; the complete product with every coefficient exactly
one is essential. The [independent review](a277439/primitive_divisor_track/INTEGER_RELATION_REVIEW.md)
audits the all-parameter basis, the exact circuit, and the embedding.

A [targeted prime-basis test](a277439/prime_basis_divisor_track/README.md)
rejects another precise sign rule. The unique homomorphism with T(2)=1
and T(c(p))=0 for odd primes has T(S(26))=-2 but T(S(18230))=8,
both in genuine H2. A separate literal-rational implementation confirms
the opposite signs. The original scan was not extended.

The [source and six-step reduction](a277439/six_step_track/README.md)
removes the prime-power source atom by Möbius inversion and retains
the exact forcing in its six-periodic transfer. Its actual even-root
corrections generate all positive rationals, ruling out any nontrivial
fixed multiplicative character that would annihilate all those corrections.
This is not proved for the H2-only subgroup. In H2, S(74) is explicitly
an Eisenstein norm; at 606 even the non-norm source 605 becomes a norm
after the actual correction. The [independent review](a277439/primitive_divisor_track/SIX_STEP_REVIEW.md)
checks the identities and both exact norm failures. These are failed
auxiliary routes, not counterexamples to A277439.

## Previous A277439 continuation

A new [rounded Möbius recursion](a277439/global_operator_second_track/OPERATORS.md)
expresses the weighted rational product Q(n)=product c(d)^floor(n/d) in
terms of n! and strictly smaller Q-values. The proposed global integrality
invariant is decisively false: **Q(22575) has reduced denominator
2^18·19²**. The complete fraction was reconstructed by two different
exact algorithms, including direct expansion of the canonical recurrence;
see the [independent review](a277439/paired_arithmetic_second_track/OPERATOR_REVIEW.md).
This rules out an auxiliary proof route, not A277439.

A [local-unit investigation](a277439/paired_arithmetic_second_track/README.md)
shows that all own-prime valuations can vanish while every corresponding
quadratic unit character is +1. It derives the exact correction involving smaller
neighboring products after deleting root-supported primes. A genuine H2
example shows that this deletion can erase a nontrivial child correction,
so child nontriviality alone does not give the needed induction.

The [new binary descent](a277439/binary_descent_second_track/README.md)
allows certain overlaps using an explicit divisibility criterion. It
also gives an independently checked exact capacity certificate excluding
every repair of {83,165} from a declared finite block pool, with strict
integer bound -415+343=-72. This is stronger than a numerical solver
status but applies only to that pool. The required unrestricted binary
nonintegrality statement remains open.

There is also an exact limit on that approach: scaling the saved positive
odd unit relation gives a feasible fractional point for the full linear
relaxation, even with the coefficient at index 99 fixed to one. Thus the
valuation and box constraints alone cannot give a universal linear
infeasibility certificate. This point is nonbinary, so it supplies no
original counterexample; two exact implementations checked it.

A new [infinite-family theorem](a277439/binary_descent_second_track/CARRY_CONSTRUCTION.md)
proves F_odd(2N)/F_odd(N)^2 nonintegral for every N>=2, where
F_odd(N)=product over odd d of c(d)^floor(N/d). Its carry exponents
are zero or one. A prime in (2N/3,N] supplies a negative coordinate;
Nagura's prime-interval theorem and explicit small boundaries cover
all N. A balanced asymmetric family follows too. This is a reviewed
written result, not a proof for arbitrary binary sets or a Lean module.

The [q-integer deformation](a277439/q_deformation_track/README.md)
has the existing source-modulus responses as its cyclotomic exponents.
Its symmetric version crosses the unit value at the actual H2 input 26,
as independently verified with rational arithmetic. Formal nonconstancy
therefore does not provide the desired specialization obstruction.

## Current A277439 continuation: families and actual neighboring ideals

The new [family theorem](a277439/max_band_rigidity_track/README.md) retains
possible adjacent coefficients and proves that their signs reinforce the
central one. Write `A=2^s*u`, with `u` odd and `s` a positive even integer,
and let `H=h(A)` be the exact support endpoint. For **every prime p>A**,

    lambda(A) * v_p(c(A*p +/- H)) >= 1.

If `u>1`, the same conclusion holds at offsets `+/-(H-2)`. None of these
indices is divisible by p, so all are excluded from the fixed-point
equality. There is no restriction on the odd part u. The
[independent review](a277439/max_band_rigidity_track/INDEPENDENT_REVIEW.md)
checks the proof and 22 targeted scalar cases, including genuine adjacent
contributions and counterexamples to weakened hypotheses. The note also
gives an exact prime-companion family and a use of actual maximality to
remove a residual gcd correction. These are reviewed written deductions,
not new Lean modules or a complete proof.

The [actual-neighbor analysis](a277439/neighbor_descent_track/README.md)
proves a gap below the largest denominator child M. Its
[quarter-band argument](a277439/neighbor_descent_track/quarter_band_exclusions.md)
excludes every maximum of the forms `2p+/-1`, `4p+/-1`, and `4p+/-3`,
with all small-prime cases handled. An additional
[unit-conditioned theorem](a277439/neighbor_descent_track/UNIT_REDUCTION.md)
shows that, when `p>=11`, `M<5p`, and `n+1<p^2`, the complete p-coordinate
vanishes exactly when all eight possible support positions are absent.
These statements have a separate
[coordinating review](a277439/neighbor_descent_track/COORDINATING_REVIEW.md).
They constrain a hypothetical counterexample but do not construct a
smaller unit product. Unconditional replacement is decisively false at
roots 28 and 148, as independently checked in the
[principal-gap review](a277439/principal_gap_review/README.md).

A new [actual H2 example](a277439/global_obstruction_track/README.md)
refutes the remaining prime-opposite own-coordinate shortcut. At
`n=78986608690392`, one neighbor is prime and the other is
`1622617*6977^2`, yet all neighboring own-prime coordinates vanish.
The external prime 13751 has denominator valuation -49 and excludes the
input. The product of the three normalized own-prime characters is +1,
also rejecting the proposed constant-negative character. A complete
[independent source-expansion audit](a277439/principal_gap_review/LARGE_COUPLING_REVIEW.md)
reproduces the valuation and character tables. This is a counterexample
to auxiliary claims, not to A277439. A separate
[squarefree example](a277439/cofactor_sign_extension/README.md) shows
that even largest-own-prime nonnegativity can fail with a prime opposite.

The [finite binary certificates](a277439/binary_compression_track/README.md)
exclude all nonempty subsets of the saved 31-index relation, and every
repair of seed 99 from a declared 762-block pool through 5001. The second
certificate uses integer rounding and a two-case split where the
ordinary linear relaxation is feasible. Exact integer checkers verify
the contradiction margins. These statements do not cover all binary
odd sets through 5001.

**The original conjecture remains unsolved.** The new family arguments
require a prime above sqrt(n); such a witness cannot exist at every input,
as `S(26)=27/32` already shows. The unit-conditioned selection constraints
also do not supply the missing induction step. The
[research state](a277439/RESEARCH_STATE.md) records both limitations and
the nine Lean-checked modules, including DivisorClosure preserved from
parallel checkpoint `7d254bf2`.

## Evidence and reproduction

- **A277439:** [argument](a277439/large_prime_lemma.md),
  [checked Lean proof](a277439/LargePrime.lean),
  [proof guide](a277439/formal_proof_guide.md),
  [independent review](a277439/independent_review.md),
  [scalar sieve](a277439/two_valuations.cpp),
  [scan output](a277439/scan_10000000.txt), and
  [direct rational cross-check](a277439/crosscheck.py), and
  [independent 100-million continuation](a277439/independent-track/README.md).
  The [large-input search](a277439/independent-track/LARGE_SEARCH.md),
  [sparse evaluator](a277439/sparse_prime_witness.py), and
  [independent sparse review](a277439/sparse_witness_review.md) cover the
  selected large targets.
- **A398769:** [complete methods and audit](a398769/README.md),
  [C++ search](a398769/search.cpp),
  [independent Python algorithms](a398769/audit.py), and
  [results](a398769/results.json).
- **A401001:** [complete methods and limitations](a401001/RESULTS.md),
  [search](a401001/search.cpp), and [summary](a401001/summary.json).

For A277439, run these commands from its subdirectory:

```sh
g++ -O3 -std=c++17 two_valuations.cpp -o two_valuations
./two_valuations 10000000 . > scan_10000000.txt
python crosscheck.py
python probe.py 50000
python verify_large_prime_formula.py
python independent_formula_check.py
```

The generated state.pickle is a disposable local intermediate. Load only
the state generated by the supplied probe, not an untrusted pickle. The
large-prime comparison uses exact prime-exponent vectors; floating-point
logarithms in probe.py are diagnostic only and do not determine its result.

The A398769 and A401001 subdirectories contain their own reproduction
commands. Compiled binaries and the generated million-item candidate list
are omitted; the scripts recreate them.

## Formal verification environment

The environment prepared for this attempt uses:

- Lean 4.33.1, release commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`.
- Formal Conjectures at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`.
- Mathlib at `0df444a360eaa60ab8c11dca51a86af692955474`.
- Canonical problem statements copied from this fork's base commit
  `f913553d166da39d9f2aab5fe8043c759ffb6905`.

[DefinitionChecks.lean](DefinitionChecks.lean) contains only small checks
against those canonical definitions. These checks are separate from the
general theorem in LargePrime.lean and the much larger computational scans.
The final compiler and axiom output is recorded in [lean-check.log](lean-check.log).

To run the checks, prepare the pinned project as described in the repository's
VERIFY.md, stage the three canonical statements as OMAStatements modules,
build those modules, and run `lake env lean` on DefinitionChecks.lean. The
canonical target modules themselves contain the venue's unproved `main`
declarations; successful auxiliary checks must not depend on those declarations
or on `sorryAx`.

For the A277439 proof modules, after preparing the pinned project and placing
Lean 4.33.1 on PATH, run
`bash research/oeis-2026-12-01/a277439/verify_lean.sh` from the repository.
The script stages the canonical statement and builds LargePrime,
ValuationKernel, KernelParity, GlobalValuation, EfficientValuation,
ExtremalFamilies, CofactorValuation, PrimeSquareValuation, and DivisorClosure
in dependency order, printing their axiom audits. It does
not require an OMAResearch library entry in the Lake file. The first three
modules passed the original full script; each of the next four modules
passed its own standalone compile. PrimeSquareValuation and DivisorClosure
passed selected-module script invocations using the identical checked prerequisites and
explicit prepared library paths; their generated artifacts were also checked
nonempty. An optional rerun of the six unchanged
prerequisites was stopped during ValuationKernel, after canonical and
LargePrime completed. The [interrupted log](a277439/six-module-rerun-interrupted.log)
records exit 130 explicitly. No successful whole-nine-module invocation
is claimed. The formalization notes give the exact standalone or selected-
module reproduction commands. The selected mode compares the canonical
statement and all earlier module sources with the checkpoint and requires
their existing artifacts; omitting the selection performs the full build.

## Next research priority

Focus on composite neighbors whose prime factors all lie below sqrt(n+1).
The full target has not been proved. Preserve the distinction
between a checked lemma, a numerical pattern and a complete solution.
Recheck the upstream repository for new work before preparing a submission.

The remaining class is not empty; n=26 already lies in it. Even a proof that
all tested cases work does not supply the missing assertion for arbitrary
n. Exact failed-route examples and the remaining mathematical gap are
recorded in [H2 notes](a277439/h2_formal_notes.md),
[series and structural notes](a277439/theory/square_boundary_and_series.md),
and [the dependency-prime bound probe](a277439/closure_bound_notes.md).
The [odd-sector analysis](a277439/odd_sector_track/README.md) and
[fresh independent assessment](a277439/fresh_global_notes.md) record further
global deductions and explicit failures of proposed noncancellation rules.
A [focused H2 falsification attempt](a277439/odd_sector_track/h2_falsification/README.md)
found 11 antiparallel sector pairs through 100,000,000, all already in H1.
This leaves H2-only sector separation as an unproved candidate. The concise
[research state](a277439/RESEARCH_STATE.md) identifies the exact outstanding gap.

The later [H2 proof attempt](a277439/odd_sector_track/h2_separation_attempt.md)
derives the exact remaining scalar nonvanishing question and rejects several
gcd and sign shortcuts. In particular, a separately verified
[example at 59,562](a277439/independent-track/balanced_h2_falsification.md)
refutes the fixed determinant sign even in the residue class 0 modulo 6.
It does not refute the original conjecture. The
[quotient-2 elimination](a277439/independent-track/dyadic_elimination.md)
is an exact recurrence transformation, but does not preserve the neighboring
pair needed for descent. A further
[arithmetic attempt](a277439/fresh_arithmetic_attempt.md) gives exact local
squareclass and cofactor identities, while demonstrating why source norm
obstructions can disappear after recursive corrections. Its finite test
through one million supplies no global proof. An
[independent arithmetic audit](a277439/fresh_arithmetic_review.md) validates
the local encodings, all 120 saved survivor squareclasses, and all 360
full Hilbert pairs; it found no defects and did not extend the interval.
The accompanying
[primary-source follow-up](a277439/independent-track/literature_followup.md)
found no applicable resolving theorem in the sources checked.

The [distinct-odd-product route](a277439/integrality_track/README.md) gives
a sufficient reduction covering both parities, plus exact upper-prime-band
capacity constraints. Its stronger nonintegrality assertion is unproved.
The finite mixed-integer solver reports and timed-out cases in that note
must not be promoted to a general theorem or exact infeasibility certificate.

The [next binary-odd pass](a277439/odd_binary_theory_track/README.md) adds
an exact wider-band constraint and a valid conditional descent. Its
required integer completion must avoid all already-selected indices; a
checked example shows why the available prime constraints do not imply
that condition. A targeted 20,416-case repair attempt found no integral
product, within the already unresolved prefix rather than a new scan.
The global noncancellation gap remains the next research priority.

The latest [binary-odd continuation](a277439/binary_carry_track/README.md)
refutes a proposed H2 sign shortcut at n=18230. Both coordinates
v_2(D(n-1)D(n+1)) and v_3(D(n-1)D(n+1)) are +52, as independently
verified by literal rational arithmetic. The full product still has a
negative 11-coordinate. Thus an argument that one of these two low-prime
coordinates must be negative cannot close the H2 gap. Their weaker joint
nonvanishing conjecture remains unproved and is not refuted by this example.
