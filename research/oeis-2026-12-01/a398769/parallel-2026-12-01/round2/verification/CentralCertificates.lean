import EdgeNineCertificates
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases

/-!
Kernel-checked modular interval exclusions for the two central-digit families.
There is no hypothesis or axiom representing an analytic logarithm bound.
-/

namespace A398769.RoundTwo

private theorem three_difference (x y : ZMod (3 ^ 36)) :
    (10 * (x + y) + 18) * (x - y) =
      (10 * x ^ 2 + 18 * x - 1) - (10 * y ^ 2 + 18 * y - 1) := by ring

private theorem central_nine_value :
    (10 : ZMod (3 ^ 36)) ^ 4563644819482524 = 106968933597747214 := by
  reduce_mod_char

theorem central_nine_root :
    (10 : ZMod (3 ^ 36)) * (10 ^ 4563644819482524) ^ 2 +
      18 * 10 ^ 4563644819482524 - 1 = 0 := by
  reduce_mod_char

theorem central_nine_modular_exclusion (j : ℕ) (hj : j < 10 ^ 14) :
    ¬ Nat.ModEq (3 ^ 36) (10 * (10 ^ j) ^ 2 + 18 * 10 ^ j) 1 := by
  intro h
  have hz : (10 : ZMod (3 ^ 36)) * (10 ^ j) ^ 2 + 18 * 10 ^ j - 1 = 0 := by
    have hh := (ZMod.natCast_eq_natCast_iff
      (10 * (10 ^ j) ^ 2 + 18 * 10 ^ j) 1 (3 ^ 36)).mpr h
    apply sub_eq_zero.mpr
    simpa only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat, Nat.cast_one] using hh
  have hnot : ¬ 3 ∣ 10 * (10 ^ j + 106968933597747214) + 18 := by
    simp [Nat.dvd_iff_mod_eq_zero, Nat.add_mod, Nat.mul_mod, Nat.pow_mod]
  have hu : IsUnit ((10 : ZMod (3 ^ 36)) *
      (10 ^ j + 106968933597747214) + 18) := by
    have hh := (ZMod.isUnit_natCast_iff_not_dvd_pow
      (by decide : Nat.Prime 3) (by decide : 0 < 36)).mpr hnot
    simpa only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] using hh
  have hroot := central_nine_root
  rw [central_nine_value] at hroot
  have hzero : ((10 : ZMod (3 ^ 36)) * (10 ^ j + 106968933597747214) + 18) *
      (10 ^ j - 106968933597747214) = 0 := by
    rw [three_difference, hz, hroot, sub_self]
  have heq : (10 : ZMod (3 ^ 36)) ^ j = 10 ^ 4563644819482524 := by
    rw [central_nine_value]
    apply sub_eq_zero.mp
    exact hu.mul_left_cancel (by simpa only [mul_zero] using hzero)
  have hjord : j < orderOf (10 : ZMod (3 ^ 36)) := by
    rw [ten_order_mod_three_pow_thirty_six]
    exact hj.trans (by norm_num)
  have hrord : 4563644819482524 < orderOf (10 : ZMod (3 ^ 36)) := by
    rw [ten_order_mod_three_pow_thirty_six]
    norm_num
  have hsame : j = 4563644819482524 := pow_injOn_Iio_orderOf hjord hrord heq
  subst j
  norm_num at hj

theorem central_nine_required_precision_exclusion (j : ℕ) (hpos : 1 ≤ j)
    (hj : j < 10 ^ 14) :
    ¬ Nat.ModEq (3 ^ (2 * j + 3)) (10 * (10 ^ j) ^ 2 + 18 * 10 ^ j) 1 := by
  intro h
  by_cases hsmall : j < 17
  · interval_cases j <;> norm_num [Nat.ModEq] at h
  · exact central_nine_modular_exclusion j hj
      (Nat.ModEq.of_dvd (pow_dvd_pow 3 (by omega : 36 ≤ 2 * j + 3)) h)

theorem ten_order_mod_seven_pow_twenty_three :
    orderOf (10 : ZMod (7 ^ 23)) = 6 * 7 ^ 22 := by
  apply orderOf_eq_of_pow_and_pow_div_prime (by norm_num)
  · reduce_mod_char
  · intro p hp hpd
    have hc : p = 2 ∨ p = 3 ∨ p = 7 := by
      rcases hp.dvd_mul.mp hpd with h6 | h7
      · have h23 : p ∣ 2 * 3 := by simpa using h6
        rcases hp.dvd_mul.mp h23 with h2 | h3
        · exact Or.inl ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h2)
        · exact Or.inr (Or.inl ((Nat.prime_dvd_prime_iff_eq hp (by decide)).mp h3))
      · exact Or.inr (Or.inr ((Nat.prime_dvd_prime_iff_eq hp (by decide)).mp
          (hp.dvd_of_dvd_pow h7)))
    rcases hc with rfl | rfl | rfl <;> reduce_mod_char <;> decide

private theorem seven_difference (x y : ZMod (7 ^ 23)) :
    (70 * (x + y) - 18) * (x - y) =
      (70 * x ^ 2 - 18 * x - 25) - (70 * y ^ 2 - 18 * y - 25) := by ring

private theorem central_five_value :
    (10 : ZMod (7 ^ 23)) ^ 15007579780622412309 = 13310349520749693726 := by
  reduce_mod_char

theorem central_five_root :
    (70 : ZMod (7 ^ 23)) * (10 ^ 15007579780622412309) ^ 2 -
      18 * 10 ^ 15007579780622412309 - 25 = 0 := by
  reduce_mod_char

theorem central_five_modular_exclusion (j : ℕ) (hj : j < 10 ^ 16) :
    ¬ Nat.ModEq (7 ^ 23) (70 * (10 ^ j) ^ 2) (18 * 10 ^ j + 25) := by
  intro h
  have hz : (70 : ZMod (7 ^ 23)) * (10 ^ j) ^ 2 - 18 * 10 ^ j - 25 = 0 := by
    have hh := (ZMod.natCast_eq_natCast_iff
      (70 * (10 ^ j) ^ 2) (18 * 10 ^ j + 25) (7 ^ 23)).mpr h
    have hh' : (70 : ZMod (7 ^ 23)) * (10 ^ j) ^ 2 = 18 * 10 ^ j + 25 := by
      simpa only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] using hh
    rw [hh']
    ring
  have hnot : ¬ 7 ∣ 70 * (10 ^ j + 13310349520749693726) + (7 ^ 23 - 18) := by
    simp [Nat.dvd_iff_mod_eq_zero, Nat.add_mod, Nat.mul_mod]
  have hc : ((7 ^ 23 - 18 : ℕ) : ZMod (7 ^ 23)) = -18 := by reduce_mod_char
  have hu : IsUnit ((70 : ZMod (7 ^ 23)) *
      (10 ^ j + 13310349520749693726) - 18) := by
    have hh := (ZMod.isUnit_natCast_iff_not_dvd_pow
      (by decide : Nat.Prime 7) (by decide : 0 < 23)).mpr hnot
    simpa only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat, hc, sub_eq_add_neg] using hh
  have hroot := central_five_root
  rw [central_five_value] at hroot
  have hzero : ((70 : ZMod (7 ^ 23)) * (10 ^ j + 13310349520749693726) - 18) *
      (10 ^ j - 13310349520749693726) = 0 := by
    rw [seven_difference, hz, hroot, sub_self]
  have heq : (10 : ZMod (7 ^ 23)) ^ j = 10 ^ 15007579780622412309 := by
    rw [central_five_value]
    apply sub_eq_zero.mp
    exact hu.mul_left_cancel (by simpa only [mul_zero] using hzero)
  have hjord : j < orderOf (10 : ZMod (7 ^ 23)) := by
    rw [ten_order_mod_seven_pow_twenty_three]
    exact hj.trans (by norm_num)
  have hrord : 15007579780622412309 < orderOf (10 : ZMod (7 ^ 23)) := by
    rw [ten_order_mod_seven_pow_twenty_three]
    norm_num
  have hsame : j = 15007579780622412309 := pow_injOn_Iio_orderOf hjord hrord heq
  subst j
  norm_num at hj

theorem central_five_required_precision_exclusion (j : ℕ) (hpos : 1 ≤ j)
    (hj : j < 10 ^ 16) :
    ¬ Nat.ModEq (7 ^ (2 * j - 1)) (70 * (10 ^ j) ^ 2) (18 * 10 ^ j + 25) := by
  intro h
  by_cases hsmall : j < 12
  · interval_cases j <;> norm_num [Nat.ModEq] at h
  · exact central_five_modular_exclusion j hj
      (Nat.ModEq.of_dvd (pow_dvd_pow 7 (by omega : 23 ≤ 2 * j - 1)) h)

#print axioms central_nine_root
#print axioms central_nine_modular_exclusion
#print axioms central_nine_required_precision_exclusion
#print axioms ten_order_mod_seven_pow_twenty_three
#print axioms central_five_root
#print axioms central_five_modular_exclusion
#print axioms central_five_required_precision_exclusion

end A398769.RoundTwo
