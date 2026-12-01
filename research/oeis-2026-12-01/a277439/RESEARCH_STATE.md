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

All printed axiom dependencies are exactly `propext`, `Classical.choice`,
and `Quot.sound`. The imported canonical target contains an unproved main,
but none of these results depends on it or on `sorryAx`. The portable
`verify_lean.sh` build passed end to end; see `complete-lean-audit.log`.

## Reviewed mathematical arguments outside Lean

- The exact global prime-valuation formula is a finite sum of the universal
  centered kernel C(a,b) over all prime-power bands. It includes overlapping
  bands, so it has no large-prime restriction. Its path bijection has a
  separate independent review.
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
