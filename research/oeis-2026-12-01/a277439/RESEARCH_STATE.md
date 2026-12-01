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
build notes. The build script now includes all six modules; the revised
whole script has not been rerun as one invocation. No full-range finite
scan is being relabeled as a Lean-certified computation.

## Reviewed mathematical arguments outside Lean

- The written path-bijection proof of the exact global prime-valuation
  formula has a separate independent review. The formula itself is now
  checked in Lean, as described above.
- The prime-square valuation formula excludes an index with a prime-cube
  neighbor and a prime other neighbor.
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

The next priority is an unrestricted obstruction or a descent preserving
the actual neighboring-divisor structure. The two large formal
certificates validate the method; further sample certification should
not displace work on that universal gap. All six delivered proof modules
are checked. New or unfinished files in a later workspace are not checked
merely because they import them.
