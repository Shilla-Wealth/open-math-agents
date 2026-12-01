# Round 2 mathematical track

The unrestricted A398769 conjecture remains unresolved.

The main new result in this directory is an **unrestricted-length
exclusion of a specified family**: a multi-digit word containing exactly
one 9 and otherwise only 3s cannot be divisible by its digit product if
the 9 is at distance at most 1000 from either end. No odd-length
hypothesis is needed for this stronger product-only statement.

- `fixed_edge_single_nine.md`: complete human proof, including explicit
  specialization of the published Yu bound, uniform analytic cutoff,
  exact modular exclusion, and precise formal-status limitations.
- `fixed_edge_single_nine.py`: exact certificate generation and independent
  modular verification, with direct small-word cross-checks.
- `fixed_edge_single_nine.json`: all 2002 modular roots, order data, and
  finite-check summary.
- `fixed_edge_single_nine_verification.json`: output of the independent
  certificate checker.
- `literature_and_remaining_gap.md`: primary literature used, the exact
  quantifier gap, and a specific failed additive carry-potential approach.
- `weighted_valuation_candidate.md`: the latest unproved weighted
  valuation conjecture, its exact implication, a proved repetition
  closure lemma, and explicit obstructions to the attempted inductions.

The fixed-edge result depends on an established theorem not formalized
in this repository. Its finite certificates use exact integer arithmetic.
Neither component is misrepresented as a Lean proof of the full target.
