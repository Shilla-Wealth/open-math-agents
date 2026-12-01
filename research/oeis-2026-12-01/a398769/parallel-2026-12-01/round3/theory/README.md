# Round 3 mathematical track

The original conjecture and the proposed universal weighted valuation
inequality remain unresolved. This directory contains two kinds of work.

## Structural proof attempts

`structural_obstructions.md` records exact reasons that several proposed
relaxations are insufficient:

- Dense positive coefficients bounded by 3 do not suffice: allowing
  coefficient 2 gives small exact counterexamples to the weighted bound.
- Grouping consecutive digit tokens creates partial endpoint coefficient
  2 and loses the bound; an explicit nine-token block has valuation 7.
- Two odd-length words in the exact {1,3} alphabet have identical complete
  shifted coefficient-valuation profiles, but valuations 4 and 12.
- A fixed {1,3}-coefficient polynomial has values of unbounded 3-adic
  valuation at even bases b with b=10 modulo 27. Hence positivity, parity,
  density, and v_3(b-1)=2 alone cannot establish a base-10 bound.

The exact verification code and output are
`verify_structural_obstructions.py` and `structural_obstructions.json`.
The note also assesses two directly checked primary polynomial papers.

## Direct computational attempt to refute the proposed inequality

`weighted_mitm.cpp` tests the inequality at fixed digit sum W with a unique
cost-balanced split. It found no violation at any cost W<=81. The largest
cost alone covers 17,098,272,199,297 words. This is **finite evidence**,
not the missing unrestricted theorem.

- `weighted_mitm.md`: completeness proof, integer-overflow bounds,
  verification scope, and reproduction commands.
- `weighted_mitm_cost*.json`: every tested cost 9,18,...,81.
- `verify_weighted_mitm.py` and `weighted_mitm_verification.json`:
  independent small positive/negative controls and coverage accounting.
- `weighted_mitm_small_checks.json`: the initial small-control run.

The separate `challenge_odd_coefficients.cpp` deliberately widens the
alphabet to all odd decimal digits. It found no violation at costs up to
45; the results and independently checked maximizers/counts are in
`odd_coefficients_results.json`. This failed counterexample attempt does
not justify assuming the broader inequality.

None of these files changes the canonical Lean statement, asserts the
weighted conjecture as a theorem, or claims a complete solution.
