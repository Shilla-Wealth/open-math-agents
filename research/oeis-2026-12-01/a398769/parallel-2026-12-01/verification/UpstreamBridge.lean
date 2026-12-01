import RotationBounds
import OMAReductions.R_oeis_a398769_R1_H2_R1

/-!
The imported upstream module defines H1 and contains only a reduction of
the original conjecture. This theorem proves H1 itself. The axiom output
confirms that no unproved upstream theorem enters the proof.
-/

theorem A398769.Independent.upstream_necklace_H1 :
    OMA.R_oeis_a398769_R1_H2_R1.H1 :=
  A398769.Independent.necklace_filter_bound

/-- The two hypotheses below remain unproved. This theorem makes the
remaining gap explicit; it is not a proof of the original conjecture. -/
theorem A398769.Independent.remaining_targets_suffice
    (sparse : OMA.R_oeis_a398769_R1.H1)
    (mixed : OMA.R_oeis_a398769_R1_H2_R1.H2) :
    ∀ k : ℕ, k % 2 = 1 →
      (Nat.digits 10 k).prod * (Nat.digits 10 k).sum ∣ k →
      1 ∈ Nat.digits 10 k :=
  OMA.R_oeis_a398769_R1.main sparse
    (OMA.R_oeis_a398769_R1_H2_R1.main
      A398769.Independent.upstream_necklace_H1 mixed)

#print axioms A398769.Independent.upstream_necklace_H1
#print axioms A398769.Independent.remaining_targets_suffice
