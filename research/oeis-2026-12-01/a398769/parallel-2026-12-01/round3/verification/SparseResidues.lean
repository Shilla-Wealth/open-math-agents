import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases

/-! Unrestricted modulo-49 restrictions for the sparse odd branch. -/

namespace A398769.RoundThree

private theorem decimal_power_period (m period n : ℕ)
    (h : (10 : ZMod m) ^ period = 1) :
    Nat.ModEq m (10 ^ n) (10 ^ (n % period)) := by
  apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
  simpa only [Nat.cast_pow, Nat.cast_ofNat] using pow_eq_pow_mod n h

theorem sparse_mod_forty_nine_classes (L j : ℕ) (hodd : L % 2 = 1)
    (h : Nat.ModEq 49 (7 * 10 ^ L) (18 * 10 ^ j + 25)) :
    (L % 6 = 1 ∧ j % 42 = 39) ∨
    (L % 6 = 3 ∧ j % 42 = 3) ∨
    (L % 6 = 5 ∧ j % 42 = 15) := by
  have hl : Nat.ModEq 49 (7 * 10 ^ L) (7 * 10 ^ (L % 6)) := by
    exact (decimal_power_period 7 6 L (by decide)).mul_left' 7
  have hj := decimal_power_period 49 42 j (by decide)
  have hred : Nat.ModEq 49 (7 * 10 ^ (L % 6)) (18 * 10 ^ (j % 42) + 25) :=
    hl.symm.trans (h.trans ((hj.mul_left 18).add_right 25))
  have hLlim := Nat.mod_lt L (by decide : 0 < 6)
  have hjlim := Nat.mod_lt j (by decide : 0 < 42)
  have hLcases : L % 6 = 1 ∨ L % 6 = 3 ∨ L % 6 = 5 := by omega
  rcases hLcases with hL | hL | hL
  all_goals
    rw [hL] at hred ⊢
    generalize hres : j % 42 = r at hred hjlim ⊢
    interval_cases r <;> norm_num [Nat.ModEq] at hred
    all_goals norm_num

theorem sparse_position_not_dvd_seven (L j : ℕ) (hodd : L % 2 = 1)
    (h : Nat.ModEq 49 (7 * 10 ^ L) (18 * 10 ^ j + 25)) :
    ¬ 7 ∣ j := by
  intro hd
  have hz := Nat.mod_eq_zero_of_dvd hd
  rcases sparse_mod_forty_nine_classes L j hodd h with h1 | h3 | h5 <;> omega

#print axioms sparse_mod_forty_nine_classes
#print axioms sparse_position_not_dvd_seven

end A398769.RoundThree
