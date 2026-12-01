import Mathlib.RingTheory.ZMod.UnitsCyclic
import Mathlib.Tactic.ReduceModChar
import Mathlib.Tactic.NormNum

/-!
Exact, bounded modular certificates for the one-9 endpoint families.
This file assumes no logarithm estimate, imports no conjectural target, and
does not assert the unrestricted OEIS A398769 conjecture.
-/

namespace A398769.RoundTwo

private abbrev Modulus : ℕ := 3 ^ 36

theorem ten_order_mod_three_pow_thirty_six :
    orderOf (10 : ZMod Modulus) = 3 ^ 34 := by
  convert ZMod.orderOf_one_add_mul_prime_pow
    (by decide : Nat.Prime 3) 2 (by decide) (by decide) 1 (by decide) 34 using 1
  all_goals
    norm_num [Modulus]

theorem trailing_nine_root :
    (10 : ZMod Modulus) ^ 4394976900735364 = -17 := by
  reduce_mod_char

theorem leading_nine_root :
    (28 : ZMod Modulus) * (10 : ZMod Modulus) ^ 16403061573741012 = 1 := by
  reduce_mod_char

theorem trailing_nine_modular_exclusion (m : ℕ) (hm : m < 10 ^ 15) :
    ¬ (3 ^ 36 ∣ 10 ^ m + 17) := by
  intro h
  have hz : ((10 ^ m + 17 : ℕ) : ZMod Modulus) = 0 := by
    exact (ZMod.natCast_eq_zero_iff _ _).mpr h
  have heq : (10 : ZMod Modulus) ^ m = (10 : ZMod Modulus) ^ 4394976900735364 := by
    rw [trailing_nine_root]
    simpa using (eq_neg_of_add_eq_zero_left (by simpa using hz))
  have hmord : m < orderOf (10 : ZMod Modulus) := by
    rw [ten_order_mod_three_pow_thirty_six]
    have hc : (10 : ℕ) ^ 15 < 3 ^ 34 := by norm_num
    exact hm.trans hc
  have hrord : 4394976900735364 < orderOf (10 : ZMod Modulus) := by
    rw [ten_order_mod_three_pow_thirty_six]
    norm_num
  have hsame : m = 4394976900735364 := pow_injOn_Iio_orderOf hmord hrord heq
  subst m
  norm_num at hm

theorem leading_nine_modular_exclusion (m : ℕ) (hm : m < 10 ^ 15) :
    ¬ Nat.ModEq (3 ^ 36) (28 * 10 ^ m) 1 := by
  intro h
  have hz : (28 : ZMod Modulus) * (10 : ZMod Modulus) ^ m = 1 := by
    have := (ZMod.natCast_eq_natCast_iff (28 * 10 ^ m) 1 Modulus).mpr h
    simpa using this
  have heq : (10 : ZMod Modulus) ^ m = (10 : ZMod Modulus) ^ 16403061573741012 := by
    have hroot := leading_nine_root
    calc
      (10 : ZMod Modulus) ^ m =
          ((28 : ZMod Modulus) * 10 ^ 16403061573741012) * 10 ^ m := by rw [hroot, one_mul]
      _ = 10 ^ 16403061573741012 * (28 * 10 ^ m) := by
        exact (mul_assoc _ _ _).trans (mul_left_comm _ _ _)
      _ = 10 ^ 16403061573741012 := by rw [hz, mul_one]
  have hmord : m < orderOf (10 : ZMod Modulus) := by
    rw [ten_order_mod_three_pow_thirty_six]
    have hc : (10 : ℕ) ^ 15 < 3 ^ 34 := by norm_num
    exact hm.trans hc
  have hrord : 16403061573741012 < orderOf (10 : ZMod Modulus) := by
    rw [ten_order_mod_three_pow_thirty_six]
    norm_num
  have hsame : m = 16403061573741012 := pow_injOn_Iio_orderOf hmord hrord heq
  subst m
  norm_num at hm

#print axioms ten_order_mod_three_pow_thirty_six
#print axioms trailing_nine_root
#print axioms leading_nine_root
#print axioms trailing_nine_modular_exclusion
#print axioms leading_nine_modular_exclusion

end A398769.RoundTwo
