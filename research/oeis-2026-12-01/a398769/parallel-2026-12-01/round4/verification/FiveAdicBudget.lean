import Mathlib.Data.Nat.Digits.Lemmas
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic.NormNum

/-!
Unrestricted five-adic obstruction for decimal words over {3,5,7,9}.
The canonical conjecture is neither imported nor assumed.
-/

namespace A398769.RoundFour

private abbrev Allowed (d : ℕ) : Prop := d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9

private theorem suffixCarry8 (w : List ℕ) (hw : ∀ d ∈ w, Allowed d) :
    ¬ 5 ∣ 256 * Nat.ofDigits 10 w + 239 := by
  cases w with
  | nil => norm_num [Nat.ofDigits]
  | cons d w =>
    intro h
    obtain ⟨q, hq⟩ := h
    have hd := hw d (by simp)
    have ht : ∀ e ∈ w, Allowed e := fun e he => hw e (by simp [he])
    simp only [Nat.ofDigits_cons] at hq
    rcases hd with rfl | rfl | rfl | rfl <;> try omega

private theorem suffixCarry7 (w : List ℕ) (hw : ∀ d ∈ w, Allowed d) :
    ¬ 25 ∣ 128 * Nat.ofDigits 10 w + 43 := by
  cases w with
  | nil => norm_num [Nat.ofDigits]
  | cons d w =>
    intro h
    obtain ⟨q, hq⟩ := h
    have hd := hw d (by simp)
    have ht : ∀ e ∈ w, Allowed e := fun e he => hw e (by simp [he])
    simp only [Nat.ofDigits_cons] at hq
    rcases hd with rfl | rfl | rfl | rfl <;> try omega
    exact suffixCarry8 w ht ⟨q, by omega⟩

private theorem suffixCarry6 (w : List ℕ) (hw : ∀ d ∈ w, Allowed d) :
    ¬ 125 ∣ 64 * Nat.ofDigits 10 w + 23 := by
  cases w with
  | nil => norm_num [Nat.ofDigits]
  | cons d w =>
    intro h
    obtain ⟨q, hq⟩ := h
    have hd := hw d (by simp)
    have ht : ∀ e ∈ w, Allowed e := fun e he => hw e (by simp [he])
    simp only [Nat.ofDigits_cons] at hq
    rcases hd with rfl | rfl | rfl | rfl <;> try omega
    exact suffixCarry7 w ht ⟨q, by omega⟩

private theorem suffixCarry5 (w : List ℕ) (hw : ∀ d ∈ w, Allowed d) :
    ¬ 625 ∣ 32 * Nat.ofDigits 10 w + 19 := by
  cases w with
  | nil => norm_num [Nat.ofDigits]
  | cons d w =>
    intro h
    obtain ⟨q, hq⟩ := h
    have hd := hw d (by simp)
    have ht : ∀ e ∈ w, Allowed e := fun e he => hw e (by simp [he])
    simp only [Nat.ofDigits_cons] at hq
    rcases hd with rfl | rfl | rfl | rfl <;> try omega
    exact suffixCarry6 w ht ⟨q, by omega⟩

private theorem suffixCarry4 (w : List ℕ) (hw : ∀ d ∈ w, Allowed d) :
    ¬ 3125 ∣ 16 * Nat.ofDigits 10 w + 15 := by
  cases w with
  | nil => norm_num [Nat.ofDigits]
  | cons d w =>
    intro h
    obtain ⟨q, hq⟩ := h
    have hd := hw d (by simp)
    have ht : ∀ e ∈ w, Allowed e := fun e he => hw e (by simp [he])
    simp only [Nat.ofDigits_cons] at hq
    rcases hd with rfl | rfl | rfl | rfl <;> try omega
    exact suffixCarry5 w ht ⟨q, by omega⟩

private theorem suffixCarry3 (w : List ℕ) (hw : ∀ d ∈ w, Allowed d) :
    ¬ 15625 ∣ 8 * Nat.ofDigits 10 w + 3 := by
  cases w with
  | nil => norm_num [Nat.ofDigits]
  | cons d w =>
    intro h
    obtain ⟨q, hq⟩ := h
    have hd := hw d (by simp)
    have ht : ∀ e ∈ w, Allowed e := fun e he => hw e (by simp [he])
    simp only [Nat.ofDigits_cons] at hq
    rcases hd with rfl | rfl | rfl | rfl <;> try omega
    exact suffixCarry4 w ht ⟨q, by omega⟩

private theorem suffixCarry2 (w : List ℕ) (hw : ∀ d ∈ w, Allowed d) :
    ¬ 78125 ∣ 4 * Nat.ofDigits 10 w + 3 := by
  cases w with
  | nil => norm_num [Nat.ofDigits]
  | cons d w =>
    intro h
    obtain ⟨q, hq⟩ := h
    have hd := hw d (by simp)
    have ht : ∀ e ∈ w, Allowed e := fun e he => hw e (by simp [he])
    simp only [Nat.ofDigits_cons] at hq
    rcases hd with rfl | rfl | rfl | rfl <;> try omega
    exact suffixCarry3 w ht ⟨q, by omega⟩

private theorem suffixCarry1 (w : List ℕ) (hw : ∀ d ∈ w, Allowed d) :
    ¬ 390625 ∣ 2 * Nat.ofDigits 10 w + 1 := by
  cases w with
  | nil => norm_num [Nat.ofDigits]
  | cons d w =>
    intro h
    obtain ⟨q, hq⟩ := h
    have hd := hw d (by simp)
    have ht : ∀ e ∈ w, Allowed e := fun e he => hw e (by simp [he])
    simp only [Nat.ofDigits_cons] at hq
    rcases hd with rfl | rfl | rfl | rfl <;> try omega
    exact suffixCarry2 w ht ⟨q, by omega⟩

/-- No nonempty decimal word over the counterexample alphabet is divisible by 5^9. -/
theorem word_not_dvd_five_pow_nine (w : List ℕ) (hne : w ≠ [])
    (hw : ∀ d ∈ w, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9) :
    ¬ 5 ^ 9 ∣ Nat.ofDigits 10 w := by
  cases w with
  | nil => exact False.elim (hne rfl)
  | cons d w =>
    intro h
    have hsmall : 5 ∣ d + 10 * Nat.ofDigits 10 w := by
      simpa only [Nat.ofDigits_cons] using
        (dvd_trans (by norm_num : 5 ∣ 5 ^ 9) h)
    obtain ⟨q, hq⟩ := hsmall
    have hd := hw d (by simp)
    have ht : ∀ e ∈ w, Allowed e := fun e he => hw e (by simp [he])
    rcases hd with rfl | rfl | rfl | rfl <;> try omega
    apply suffixCarry1 w ht
    apply Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 5)
    have he : 5 * (2 * Nat.ofDigits 10 w + 1) = 5 + 10 * Nat.ofDigits 10 w := by omega
    rw [he]
    norm_num only [Nat.reduceMul]
    simpa only [Nat.ofDigits_cons, show (5 : ℕ) ^ 9 = 1953125 by norm_num] using h

/-- The list result applies to the actual digits of every positive integer. -/
theorem digits_not_dvd_five_pow_nine (k : ℕ) (hk : 0 < k)
    (hd : ∀ d ∈ Nat.digits 10 k, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9) :
    ¬ 5 ^ 9 ∣ k := by
  have hne : Nat.digits 10 k ≠ [] := by
    intro h
    have hv := Nat.ofDigits_digits 10 k
    rw [h] at hv
    simp only [Nat.ofDigits_nil] at hv
    omega
  simpa only [Nat.ofDigits_digits] using
    word_not_dvd_five_pow_nine (Nat.digits 10 k) hne hd

/-- The corresponding valuation statement has no length bound. -/
theorem digits_five_valuation_le_eight (k : ℕ) (hk : 0 < k)
    (hd : ∀ d ∈ Nat.digits 10 k, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9) :
    padicValNat 5 k ≤ 8 := by
  by_contra! h
  apply digits_not_dvd_five_pow_nine k hk hd
  exact (pow_dvd_pow 5 (by omega : 9 ≤ padicValNat 5 k)).trans pow_padicValNat_dvd

/-- Each occurrence of 5 contributes a factor of 5 to a list's product. -/
theorem five_pow_count_dvd_prod (w : List ℕ) : 5 ^ w.count 5 ∣ w.prod := by
  induction w with
  | nil => simp
  | cons d w ih =>
    by_cases hd : d = 5
    · subst d
      simpa [List.count_cons, pow_succ, Nat.mul_comm] using (mul_dvd_mul_left 5 ih)
    · simpa [List.count_cons, hd, Nat.mul_comm] using ih.trans (dvd_mul_left w.prod d)

/-- Valuation-free strengthening: the count of 5s and any five-power in
    the digit sum must share a total budget of eight. -/
theorem digit_sum_five_power_budget (k e : ℕ) (hk : 0 < k)
    (hd : ∀ d ∈ Nat.digits 10 k, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hdiv : (Nat.digits 10 k).prod * (Nat.digits 10 k).sum ∣ k)
    (hsum : 5 ^ e ∣ (Nat.digits 10 k).sum) :
    (Nat.digits 10 k).count 5 + e ≤ 8 := by
  have hp : 5 ^ ((Nat.digits 10 k).count 5 + e) ∣ k := by
    rw [pow_add]
    exact (mul_dvd_mul (five_pow_count_dvd_prod _) hsum).trans hdiv
  by_contra! hn
  exact digits_not_dvd_five_pow_nine k hk hd
    ((pow_dvd_pow 5 (by omega : 9 ≤ (Nat.digits 10 k).count 5 + e)).trans hp)

theorem digit_sum_five_valuation_budget (k : ℕ) (hk : 0 < k)
    (hd : ∀ d ∈ Nat.digits 10 k, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hdiv : (Nat.digits 10 k).prod * (Nat.digits 10 k).sum ∣ k) :
    (Nat.digits 10 k).count 5 + padicValNat 5 (Nat.digits 10 k).sum ≤ 8 :=
  digit_sum_five_power_budget k _ hk hd hdiv pow_padicValNat_dvd

/-- Direct consequence for a hypothetical counterexample to the exact canonical target. -/
theorem candidate_five_valuation_budget (k : ℕ) (hk : k % 2 = 1)
    (hdiv : (Nat.digits 10 k).prod * (Nat.digits 10 k).sum ∣ k)
    (hOne : 1 ∉ Nat.digits 10 k) :
    (Nat.digits 10 k).count 5 + padicValNat 5 (Nat.digits 10 k).sum ≤ 8 := by
  have digitDvd {d : ℕ} (hd : d ∈ Nat.digits 10 k) : d ∣ k :=
    (List.dvd_prod hd).trans ((dvd_mul_right _ _).trans hdiv)
  have alphabet : ∀ d ∈ Nat.digits 10 k, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9 := by
    intro d hd
    have hodd : d % 2 = 1 := by
      by_contra! hn
      have htwo : 2 ∣ k := dvd_trans (by omega : 2 ∣ d) (digitDvd hd)
      omega
    have hlt := Nat.digits_lt_base (by decide : 1 < 10) hd
    have hne : d ≠ 1 := fun he => hOne (he ▸ hd)
    omega
  exact digit_sum_five_valuation_budget k (by omega) alphabet hdiv

end A398769.RoundFour

#print axioms A398769.RoundFour.word_not_dvd_five_pow_nine
#print axioms A398769.RoundFour.digits_not_dvd_five_pow_nine
#print axioms A398769.RoundFour.digits_five_valuation_le_eight
#print axioms A398769.RoundFour.five_pow_count_dvd_prod
#print axioms A398769.RoundFour.digit_sum_five_power_budget
#print axioms A398769.RoundFour.digit_sum_five_valuation_budget
#print axioms A398769.RoundFour.candidate_five_valuation_budget

