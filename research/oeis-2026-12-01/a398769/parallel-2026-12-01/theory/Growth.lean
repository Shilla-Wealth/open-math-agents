import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.Basic

/-!
Elementary arithmetic inequalities used in the cyclic-rotation bound for
OEIS A398769. These lemmas make no assertion of the full conjecture.
-/

namespace A398769.Independent

/-- The polynomial growth needed to advance the exponential inequality. -/
theorem rotation_growth_step (l : ℕ) (hl : 5 ≤ l) :
    10 * (l + 1)^3 ≤ 27 * l^3 := by
  obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le hl
  calc
    10 * (5 + t + 1)^3 ≤ 10 * (5 + t + 1)^3 +
        (17*t^3 + 225*t^2 + 945*t + 1215) := Nat.le_add_right _ _
    _ = 27 * (5 + t)^3 := by ring

/-- The exponential lower bound holds at every length at least five. -/
theorem rotation_growth (l : ℕ) (hl : 5 ≤ l) :
    l^3 * 10^l ≤ 27^l := by
  induction l, hl using Nat.le_induction with
  | base => norm_num
  | succ l hl ih =>
    calc
      (l + 1)^3 * 10^(l + 1) = (10 * (l + 1)^3) * 10^l := by
        rw [pow_succ]
        ring
      _ ≤ (27 * l^3) * 10^l :=
        Nat.mul_le_mul_right _ (rotation_growth_step l hl)
      _ = 27 * (l^3 * 10^l) := by ring
      _ ≤ 27 * 27^l := Nat.mul_le_mul_left _ ih
      _ = 27^(l + 1) := by rw [pow_succ]; ring

#print axioms rotation_growth_step
#print axioms rotation_growth

end A398769.Independent
