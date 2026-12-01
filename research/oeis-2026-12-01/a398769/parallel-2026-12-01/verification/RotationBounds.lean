import Repetition
import Growth
import Mathlib.Data.List.Rotate
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.List

/-! Arbitrary-length spacing of cyclic rotations passing the `9 * product`
filter. This module is an auxiliary result, not the A398769 solution. -/

set_option maxHeartbeats 1000000

namespace A398769.Independent

open scoped BigOperators

local instance : Fact (Nat.Prime 7) := ⟨by decide⟩

theorem quotient_gcd_dvd_of_dvd_mul (M D A : ℕ) (hM : 0 < M)
    (hdiv : M ∣ D * A) : M / Nat.gcd M D ∣ A := by
  have hg : 0 < Nat.gcd M D := Nat.gcd_pos_of_pos_left D hM
  apply Nat.Coprime.dvd_of_dvd_mul_right (Nat.coprime_div_gcd_div_gcd hg)
  apply Nat.dvd_of_mul_dvd_mul_right hg
  rw [Nat.div_mul_cancel (Nat.gcd_dvd_left M D), mul_assoc,
    Nat.div_mul_cancel (Nat.gcd_dvd_right M D)]
  simpa [Nat.mul_comm] using hdiv

theorem rotation_value_identity (w : List ℕ) (j : ℕ) (hj : j ≤ w.length) :
    10 ^ j * Nat.ofDigits 10 (w.rotate j) =
      Nat.ofDigits 10 w + (10 ^ w.length - 1) * Nat.ofDigits 10 (w.take j) := by
  have ht : (w.take j).length = j := List.length_take_of_le hj
  have hw := Nat.ofDigits_append (b := 10) (l1 := w.take j) (l2 := w.drop j)
  rw [List.take_append_drop, ht] at hw
  rw [List.rotate_eq_drop_append_take hj, Nat.ofDigits_append, List.length_drop, hw]
  have hpow : 10 ^ j * 10 ^ (w.length - j) = 10 ^ w.length := by
    rw [← pow_add, Nat.add_sub_of_le hj]
  have hp : 1 ≤ 10 ^ w.length := Nat.one_le_pow _ _ (by decide)
  have hp' : 10 ^ w.length - 1 + 1 = 10 ^ w.length := Nat.sub_add_cancel hp
  rw [mul_add, ← mul_assoc, hpow]
  have he := congrArg (fun x => x * Nat.ofDigits 10 (w.take j)) hp'
  nlinarith

theorem rotation_gap_divisor (w : List ℕ) (M j : ℕ) (hM : 0 < M)
    (hj : j ≤ w.length) (h0 : M ∣ Nat.ofDigits 10 w)
    (hjdiv : M ∣ Nat.ofDigits 10 (w.rotate j)) :
    M / Nat.gcd M (10 ^ w.length - 1) ∣ Nat.ofDigits 10 (w.take j) := by
  apply quotient_gcd_dvd_of_dvd_mul M (10 ^ w.length - 1) _ hM
  have hmul := dvd_mul_of_dvd_right hjdiv (10 ^ j)
  rw [rotation_value_identity w j hj] at hmul
  exact (Nat.dvd_add_iff_right h0).mpr hmul

theorem ten_pow_sub_one_three_valuation (l : ℕ) (hl : l ≠ 0) :
    padicValNat 3 (10 ^ l - 1) = 2 + padicValNat 3 l := by
  have h9 : padicValNat 3 9 = 2 := by
    change padicValNat 3 (3 ^ 2) = 2
    rw [padicValNat.prime_pow]
  simpa [h9] using padicValNat.pow_sub_pow (p := 3) (by decide : Odd 3)
    (by decide : (1 : ℕ) < 10) (by decide : 3 ∣ (10 : ℕ) - 1)
    (by decide : ¬ 3 ∣ (10 : ℕ)) hl

theorem ten_pow_sub_one_not_dvd_five (l : ℕ) (hl : l ≠ 0) :
    ¬ 5 ∣ 10 ^ l - 1 := by
  have hm : 10 ^ l % 5 = 0 := by rw [Nat.pow_mod]; simp [hl]
  have hp : 0 < 10 ^ l := by positivity
  omega

theorem digit_product_gcd_dvd_nine_length (w : List ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) :
    Nat.gcd (w.prod * 9) (10 ^ w.length - 1) ∣ 9 * w.length := by
  have hl0 : w.length ≠ 0 := by omega
  have hd0 : 10 ^ w.length - 1 ≠ 0 := by
    have : 1 < (10 : ℕ) ^ w.length := one_lt_pow₀ (by decide) hl0
    omega
  apply (Nat.dvd_iff_prime_pow_dvd_dvd _ _).mpr
  intro p k hp hpk
  by_cases hk : k = 0
  · simp [hk]
  have hpd : p ^ k ∣ 10 ^ w.length - 1 := hpk.trans (Nat.gcd_dvd_right _ _)
  have hpM : p ∣ w.prod * 9 :=
    (dvd_pow_self p hk).trans (hpk.trans (Nat.gcd_dvd_left _ _))
  have hpL : p ∣ (9 :: w).prod := by simpa [Nat.mul_comm] using hpM
  have hw' : ∀ d ∈ 9 :: w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9 := by
    intro d hd
    rcases List.mem_cons.mp hd with rfl | hd
    · simp
    · exact hw d hd
  rcases allowed_prime_divisor (9 :: w) hw' hp hpL with rfl | rfl | rfl
  · have hval := (padicValNat_dvd_iff_le (p := 3) hd0).mp hpd
    rw [ten_pow_sub_one_three_valuation _ hl0] at hval
    apply (padicValNat_dvd_iff_le (p := 3) (mul_ne_zero (by decide) hl0)).mpr
    have h9 : padicValNat 3 9 = 2 := by
      change padicValNat 3 (3 ^ 2) = 2
      rw [padicValNat.prime_pow]
    simpa [padicValNat.mul (by decide : (9 : ℕ) ≠ 0) hl0, h9] using hval
  · exact False.elim (ten_pow_sub_one_not_dvd_five _ hl0 ((dvd_pow_self 5 hk).trans hpd))
  · exact False.elim (ten_pow_odd_not_dvd_seven _ hl ((dvd_pow_self 7 hk).trans hpd))

def rotationModulus (w : List ℕ) : ℕ :=
  w.prod * 9 / Nat.gcd (w.prod * 9) (10 ^ w.length - 1)

theorem rotationModulus_lower_bound (w : List ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) :
    w.prod ≤ w.length * rotationModulus w := by
  have hg : Nat.gcd (w.prod * 9) (10 ^ w.length - 1) ≤ 9 * w.length :=
    Nat.le_of_dvd (by omega) (digit_product_gcd_dvd_nine_length w hw hl)
  have he := Nat.div_mul_cancel (Nat.gcd_dvd_left (w.prod * 9) (10 ^ w.length - 1))
  change rotationModulus w * Nat.gcd (w.prod * 9) (10 ^ w.length - 1) = w.prod * 9 at he
  have hm := Nat.mul_le_mul_left (rotationModulus w) hg
  rw [he] at hm
  nlinarith

theorem ofDigits_pos_of_nonempty (w : List ℕ) (hw : w ≠ [])
    (hd : ∀ d ∈ w, 0 < d) : 0 < Nat.ofDigits 10 w := by
  cases w with
  | nil => contradiction
  | cons a w =>
    have ha := hd a (by simp)
    simp only [Nat.ofDigits_cons]
    omega

theorem rotation_gap_lower_bound (w : List ℕ) (j : ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hj0 : 0 < j) (hj : j ≤ w.length)
    (h0 : w.prod * 9 ∣ Nat.ofDigits 10 w)
    (hjdiv : w.prod * 9 ∣ Nat.ofDigits 10 (w.rotate j)) :
    rotationModulus w < 10 ^ j := by
  have hP : 0 < w.prod := List.prod_pos (fun d hd => by have := hw d hd; omega)
  have hgap := rotation_gap_divisor w (w.prod * 9) j (by positivity) hj h0 hjdiv
  have htlen : (w.take j).length = j := List.length_take_of_le hj
  have htne : w.take j ≠ [] := by intro he; rw [he] at htlen; simp at htlen; omega
  have htpos : 0 < Nat.ofDigits 10 (w.take j) := by
    apply ofDigits_pos_of_nonempty _ htne
    intro d hd; have := hw d (List.mem_of_mem_take hd); omega
  have htle := Nat.le_of_dvd htpos hgap
  have htupper : Nat.ofDigits 10 (w.take j) < 10 ^ j := by
    have hh : Nat.ofDigits 10 (w.take j) < 10 ^ (w.take j).length := by
      apply Nat.ofDigits_lt_base_pow_length (by decide)
      intro d hd; have := hw d (List.mem_of_mem_take hd); omega
    simpa only [htlen] using hh
  exact lt_of_le_of_lt htle htupper

theorem rotationModulus_rotate (w : List ℕ) (i : ℕ) :
    rotationModulus (w.rotate i) = rotationModulus w := by
  unfold rotationModulus
  rw [List.length_rotate, (List.rotate_perm w i).prod_eq]

def GoodOffset (w : List ℕ) (i : ℕ) : Prop :=
  w.prod * 9 ∣ Nat.ofDigits 10 (w.rotate i)

instance (w : List ℕ) (i : ℕ) : Decidable (GoodOffset w i) := inferInstanceAs (Decidable (_ ∣ _))

theorem alphabet_rotate (w : List ℕ) (i : ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9) :
    ∀ d ∈ w.rotate i, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9 := by
  intro d hd
  exact hw d (List.mem_rotate.mp hd)

theorem good_forward_gap (w : List ℕ) (i j : ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hij : i < j) (hj : j < w.length)
    (hiGood : GoodOffset w i) (hjGood : GoodOffset w j) :
    rotationModulus w < 10 ^ (j - i) := by
  rw [← rotationModulus_rotate w i]
  apply rotation_gap_lower_bound (w.rotate i) (j - i) (alphabet_rotate w i hw)
    (by omega) (by simpa only [List.length_rotate] using (show j - i ≤ w.length by omega))
  · simpa only [(List.rotate_perm w i).prod_eq, GoodOffset] using hiGood
  · rw [(List.rotate_perm w i).prod_eq, List.rotate_rotate, Nat.add_sub_of_le hij.le]
    exact hjGood

theorem good_wrap_gap (w : List ℕ) (i j : ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hij : i < j) (hj : j < w.length)
    (hiGood : GoodOffset w i) (hjGood : GoodOffset w j) :
    rotationModulus w < 10 ^ (w.length + i - j) := by
  rw [← rotationModulus_rotate w j]
  apply rotation_gap_lower_bound (w.rotate j) (w.length + i - j) (alphabet_rotate w j hw)
    (by omega) (by simp only [List.length_rotate]; omega)
  · simpa only [(List.rotate_perm w j).prod_eq, GoodOffset] using hjGood
  · rw [(List.rotate_perm w j).prod_eq, List.rotate_rotate,
      show j + (w.length + i - j) = w.length + i by omega,
      ← List.rotate_rotate, List.rotate_length]
    exact hiGood

theorem two_good_offsets_small_modulus (w : List ℕ) (i j : ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hij : i < j) (hj : j < w.length)
    (hiGood : GoodOffset w i) (hjGood : GoodOffset w j) :
    rotationModulus w ^ 2 < 10 ^ w.length := by
  have ha := good_forward_gap w i j hw hij hj hiGood hjGood
  have hb := good_wrap_gap w i j hw hij hj hiGood hjGood
  have hm := Nat.mul_lt_mul_of_lt_of_lt ha hb
  rw [← pow_two, ← pow_add,
    show j - i + (w.length + i - j) = w.length by omega] at hm
  exact hm

theorem three_good_offsets_small_modulus (w : List ℕ) (i j k : ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hij : i < j) (hjk : j < k) (hk : k < w.length)
    (hiGood : GoodOffset w i) (hjGood : GoodOffset w j) (hkGood : GoodOffset w k) :
    rotationModulus w ^ 3 < 10 ^ w.length := by
  have ha := good_forward_gap w i j hw hij (by omega) hiGood hjGood
  have hb := good_forward_gap w j k hw hjk hk hjGood hkGood
  have hc := good_wrap_gap w i k hw (by omega) hk hiGood hkGood
  have hm := Nat.mul_lt_mul_of_lt_of_lt (Nat.mul_lt_mul_of_lt_of_lt ha hb) hc
  have he : rotationModulus w * rotationModulus w * rotationModulus w = rotationModulus w ^ 3 := by ring
  rw [he, ← pow_add, ← pow_add,
    show (j - i + (k - j)) + (w.length + i - k) = w.length by omega] at hm
  exact hm

theorem rotationModulus_cube_lower (w : List ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) (hl5 : 5 ≤ w.length) :
    10 ^ w.length ≤ rotationModulus w ^ 3 := by
  have hp := digit_prod_lower_bound w (fun d hd => by have := hw d hd; omega)
  have hq := rotationModulus_lower_bound w hw hl
  have hpow := Nat.pow_le_pow_left (le_trans hp hq) 3
  rw [mul_pow, ← pow_mul, Nat.mul_comm w.length 3, pow_mul] at hpow
  have hg := rotation_growth w.length hl5
  have hm : w.length ^ 3 * 10 ^ w.length ≤ w.length ^ 3 * rotationModulus w ^ 3 :=
    le_trans hg hpow
  exact Nat.le_of_mul_le_mul_left hm (by positivity)

theorem rotationModulus_square_lower (w : List ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) (hlarge : w.length ^ 2 * 10 ^ w.length ≤ w.prod ^ 2) :
    10 ^ w.length ≤ rotationModulus w ^ 2 := by
  have hq := Nat.pow_le_pow_left (rotationModulus_lower_bound w hw hl) 2
  rw [mul_pow] at hq
  have hm := le_trans hlarge hq
  have hpos : 0 < w.length := by omega
  exact Nat.le_of_mul_le_mul_left hm (pow_pos hpos 2)

theorem no_three_good_offsets (w : List ℕ) (i j k : ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) (hl5 : 5 ≤ w.length)
    (hij : i < j) (hjk : j < k) (hk : k < w.length)
    (hiGood : GoodOffset w i) (hjGood : GoodOffset w j) (hkGood : GoodOffset w k) : False := by
  have hs := three_good_offsets_small_modulus w i j k hw hij hjk hk hiGood hjGood hkGood
  have hb := rotationModulus_cube_lower w hw hl hl5
  omega

theorem no_two_good_offsets_of_large_product (w : List ℕ) (i j : ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) (hlarge : w.length ^ 2 * 10 ^ w.length ≤ w.prod ^ 2)
    (hij : i < j) (hj : j < w.length)
    (hiGood : GoodOffset w i) (hjGood : GoodOffset w j) : False := by
  have hs := two_good_offsets_small_modulus w i j hw hij hj hiGood hjGood
  have hb := rotationModulus_square_lower w hw hl hlarge
  omega

def goodOffsets (w : List ℕ) : List ℕ :=
  (List.range w.length).filter (fun i => decide (GoodOffset w i))

def goodOffsetSet (w : List ℕ) : Finset ℕ := (goodOffsets w).toFinset

theorem mem_goodOffsetSet (w : List ℕ) (i : ℕ) :
    i ∈ goodOffsetSet w ↔ i < w.length ∧ GoodOffset w i := by
  simp [goodOffsetSet, goodOffsets]

theorem goodOffsetSet_card (w : List ℕ) :
    (goodOffsetSet w).card = (goodOffsets w).length :=
  List.toFinset_card_of_nodup (List.nodup_range.filter _)

theorem no_good_short_word (w : List ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) (hshort : w.length < 5) :
    ¬ w.prod * 9 ∣ Nat.ofDigits 10 w := by
  have hlength : w.length = 1 ∨ w.length = 3 := by omega
  rcases hlength with hlength | hlength
  · obtain ⟨a, rfl⟩ := List.length_eq_one_iff.mp hlength
    have ha := hw a (by simp)
    rcases ha with rfl | rfl | rfl | rfl <;> decide
  · obtain ⟨a, b, c, rfl⟩ := List.length_eq_three.mp hlength
    have ha := hw a (by simp)
    have hb := hw b (by simp)
    have hc := hw c (by simp)
    rcases ha with rfl | rfl | rfl | rfl <;>
      rcases hb with rfl | rfl | rfl | rfl <;>
      rcases hc with rfl | rfl | rfl | rfl <;> decide

theorem good_offsets_at_most_two (w : List ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) : (goodOffsets w).length ≤ 2 := by
  rw [← goodOffsetSet_card]
  by_contra! hbig
  obtain ⟨a, b, c, ha, hb, hc, hab, hac, hbc⟩ := Finset.two_lt_card_iff.mp hbig
  obtain ⟨haL, haG⟩ := (mem_goodOffsetSet w a).mp ha
  obtain ⟨hbL, hbG⟩ := (mem_goodOffsetSet w b).mp hb
  obtain ⟨hcL, hcG⟩ := (mem_goodOffsetSet w c).mp hc
  by_cases hshort : w.length < 5
  · have hbad := no_good_short_word (w.rotate a) (alphabet_rotate w a hw)
      (by simpa only [List.length_rotate] using hl) (by simpa only [List.length_rotate] using hshort)
    exact hbad (by simpa only [(List.rotate_perm w a).prod_eq, GoodOffset] using haG)
  · have hl5 : 5 ≤ w.length := by omega
    by_cases hab' : a < b <;> by_cases hac' : a < c <;> by_cases hbc' : b < c
    all_goals first
    | exact no_three_good_offsets w a b c hw hl hl5 (by omega) (by omega) hcL haG hbG hcG
    | exact no_three_good_offsets w a c b hw hl hl5 (by omega) (by omega) hbL haG hcG hbG
    | exact no_three_good_offsets w b a c hw hl hl5 (by omega) (by omega) hcL hbG haG hcG
    | exact no_three_good_offsets w b c a hw hl hl5 (by omega) (by omega) haL hbG hcG haG
    | exact no_three_good_offsets w c a b hw hl hl5 (by omega) (by omega) hbL hcG haG hbG
    | exact no_three_good_offsets w c b a hw hl hl5 (by omega) (by omega) haL hcG hbG haG

theorem good_offsets_at_most_one_of_large_product (w : List ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) (hlarge : w.length ^ 2 * 10 ^ w.length ≤ w.prod ^ 2) :
    (goodOffsets w).length ≤ 1 := by
  rw [← goodOffsetSet_card]
  apply Finset.card_le_one.mpr
  intro a ha b hb
  obtain ⟨haL, haG⟩ := (mem_goodOffsetSet w a).mp ha
  obtain ⟨hbL, hbG⟩ := (mem_goodOffsetSet w b).mp hb
  by_contra hne
  rcases lt_or_gt_of_ne hne with hab | hba
  · exact no_two_good_offsets_of_large_product w a b hw hl hlarge hab hbL haG hbG
  · exact no_two_good_offsets_of_large_product w b a hw hl hlarge hba haL hbG haG

theorem odd_mod_triplet_distinct (l t j : ℕ) (hl : l % 2 = 1)
    (ht : t < l) (hj0 : 0 < j) (hj : j < l) :
    t ≠ (t + j) % l ∧ t ≠ (t + 2 * j) % l ∧
      (t + j) % l ≠ (t + 2 * j) % l := by
  have hnot : ¬ l ∣ j := Nat.not_dvd_of_pos_of_lt hj0 hj
  constructor
  · intro he
    apply hnot
    apply Nat.add_modEq_left_iff.mp
    change (t + j) % l = t % l
    rw [Nat.mod_eq_of_lt ht]
    exact he.symm
  constructor
  · intro he
    have hd : l ∣ 2 * j := Nat.add_modEq_left_iff.mp (show Nat.ModEq l (t + 2 * j) t from by
      change (t + 2 * j) % l = t % l
      rw [Nat.mod_eq_of_lt ht]
      exact he.symm)
    exact hnot ((Nat.coprime_two_right.mpr (Nat.odd_iff.mpr hl)).dvd_of_dvd_mul_left hd)
  · intro he
    have he' : Nat.ModEq l (t + j) (t + 2 * j) := he
    have hc := Nat.ModEq.add_left_cancel' t he'
    have hc' : Nat.ModEq l j (j + j) := by simpa only [two_mul] using hc
    exact hnot (Nat.left_modEq_add_iff.mp hc')

theorem good_shift_of_period (w : List ℕ) (j t : ℕ)
    (hper : w.rotate j = w) (ht : GoodOffset w t) :
    GoodOffset w ((t + j) % w.length) := by
  unfold GoodOffset at ht ⊢
  rw [List.rotate_mod, Nat.add_comm t j, ← List.rotate_rotate, hper]
  exact ht

/-- A nontrivial rotational period would create three good offsets, which
the count theorem excludes. This proves the exact Boolean primitivity
condition used by the upstream reduction. -/
theorem good_offset_implies_rotationally_primitive (w : List ℕ)
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : w.length % 2 = 1) (hne : goodOffsets w ≠ []) :
    (List.range w.length).all (fun i => decide (i = 0 ∨ w.rotate i ≠ w)) = true := by
  have hcard : (goodOffsetSet w).card ≤ 2 := by
    rw [goodOffsetSet_card]
    exact good_offsets_at_most_two w hw hl
  obtain ⟨t, ht⟩ := List.exists_mem_of_ne_nil (goodOffsets w) hne
  have htS : t ∈ goodOffsetSet w := List.mem_toFinset.mpr ht
  obtain ⟨htL, htG⟩ := (mem_goodOffsetSet w t).mp htS
  apply List.all_eq_true.mpr
  intro j hj
  apply decide_eq_true
  by_cases hj0 : j = 0
  · exact Or.inl hj0
  · apply Or.inr
    intro hper
    have hjL : j < w.length := List.mem_range.mp hj
    have hlpos : 0 < w.length := by omega
    have haG := good_shift_of_period w j t hper htG
    have hper2 : w.rotate (2 * j) = w := by
      rw [two_mul, ← List.rotate_rotate, hper, hper]
    have hbG := good_shift_of_period w (2 * j) t hper2 htG
    have haS : (t + j) % w.length ∈ goodOffsetSet w :=
      (mem_goodOffsetSet w _).mpr ⟨Nat.mod_lt _ hlpos, haG⟩
    have hbS : (t + 2 * j) % w.length ∈ goodOffsetSet w :=
      (mem_goodOffsetSet w _).mpr ⟨Nat.mod_lt _ hlpos, hbG⟩
    have hdistinct := odd_mod_triplet_distinct w.length t j hl htL (by omega) hjL
    have hbig : 2 < (goodOffsetSet w).card := Finset.two_lt_card_iff.mpr
      ⟨t, (t + j) % w.length, (t + 2 * j) % w.length,
        htS, haS, hbS, hdistinct.1, hdistinct.2.1, hdistinct.2.2⟩
    omega

/-- Exact proposition of upstream `oeis-a398769.R1.H2.R1.H1`, written
directly to keep all unproved upstream declarations out of dependencies. -/
theorem necklace_filter_bound : ∀ w : List ℕ,
    let offsets := (List.range w.length).filter
      (fun i => decide (w.prod * 9 ∣ Nat.ofDigits 10 (w.rotate i)))
    let limit := if w.length ^ 2 * 10 ^ w.length ≤ w.prod ^ 2 then 1 else 2
    let primitive := (List.range w.length).all
      (fun i => decide (i = 0 ∨ w.rotate i ≠ w))
    (∀ x ∈ w, x = 3 ∨ x = 5 ∨ x = 7 ∨ x = 9) → Odd w.length →
      offsets.length ≤ limit ∧ (offsets ≠ [] → primitive = true) := by
  intro w
  dsimp only
  intro hw hl
  have hl' : w.length % 2 = 1 := Nat.odd_iff.mp hl
  constructor
  · split_ifs with hlarge
    · exact good_offsets_at_most_one_of_large_product w hw hl' hlarge
    · exact good_offsets_at_most_two w hw hl'
  · exact good_offset_implies_rotationally_primitive w hw hl'

end A398769.Independent

#print axioms A398769.Independent.rotation_gap_lower_bound
#print axioms A398769.Independent.digit_product_gcd_dvd_nine_length
#print axioms A398769.Independent.rotationModulus_lower_bound
#print axioms A398769.Independent.good_offsets_at_most_two
#print axioms A398769.Independent.good_offset_implies_rotationally_primitive
#print axioms A398769.Independent.necklace_filter_bound
