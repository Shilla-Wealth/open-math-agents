import Mathlib.Data.Nat.Digits.Lemmas
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic.NormNum

/-!
A finite counterexample to the proposed simultaneous 3/7 valuation budget.
This is NOT a counterexample to A398769: the required original divisibility
fails. No theorem from the canonical statement file is imported or used.
-/

namespace A398769.RoundFive

def budgetWitness : ℕ := 933993337373333333397

private theorem valuation_eq_of_powers {p n e : ℕ} (hp : p ≠ 1) (hn : n ≠ 0)
    (hlo : p ^ e ∣ n) (hhi : ¬ p ^ (e + 1) ∣ n) :
    padicValNat p n = e := by
  have hl : e ≤ padicValNat p n := (padicValNat_dvd_iff_le_of_ne_one hp hn).mp hlo
  have hh : ¬ e + 1 ≤ padicValNat p n := by
    intro h
    exact hhi ((padicValNat_dvd_iff_le_of_ne_one hp hn).mpr h)
  omega

theorem combined_budget_digits :
    Nat.digits 10 budgetWitness =
      [7, 9, 3, 3, 3, 3, 3, 3, 3, 3, 7, 3, 7, 3, 3, 3, 9, 9, 3, 3, 9] := by
  decide

theorem combined_budget_digit_statistics :
    (Nat.digits 10 budgetWitness).length = 21 ∧
    (Nat.digits 10 budgetWitness).count 3 = 14 ∧
    (Nat.digits 10 budgetWitness).count 5 = 0 ∧
    (Nat.digits 10 budgetWitness).count 7 = 3 ∧
    (Nat.digits 10 budgetWitness).count 9 = 4 ∧
    (Nat.digits 10 budgetWitness).sum = 99 ∧
    (Nat.digits 10 budgetWitness).prod = 10763703445887 := by
  rw [combined_budget_digits]
  decide

theorem combined_budget_number_valuations :
    padicValNat 3 budgetWitness = 13 ∧
    padicValNat 5 budgetWitness = 0 ∧
    padicValNat 7 budgetWitness = 3 := by
  constructor
  · apply valuation_eq_of_powers (by decide) (by decide)
    · norm_num [budgetWitness]
    · norm_num [budgetWitness]
  constructor
  · exact padicValNat.eq_zero_of_not_dvd (by norm_num [budgetWitness])
  · apply valuation_eq_of_powers (by decide) (by decide)
    · norm_num [budgetWitness]
    · norm_num [budgetWitness]

theorem combined_budget_sum_valuations :
    padicValNat 3 (Nat.digits 10 budgetWitness).sum = 2 ∧
    padicValNat 5 (Nat.digits 10 budgetWitness).sum = 0 ∧
    padicValNat 7 (Nat.digits 10 budgetWitness).sum = 0 := by
  have hs := combined_budget_digit_statistics.2.2.2.2.2.1
  rw [hs]
  constructor
  · apply valuation_eq_of_powers (by decide) (by decide)
    · norm_num
    · norm_num
  constructor
  · exact padicValNat.eq_zero_of_not_dvd (by norm_num)
  · exact padicValNat.eq_zero_of_not_dvd (by norm_num)

theorem combined_budget_primary_hypotheses :
    budgetWitness % 2 = 1 ∧
    Odd (Nat.digits 10 budgetWitness).length ∧
    (∀ d ∈ Nat.digits 10 budgetWitness, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9) ∧
    1 ∉ Nat.digits 10 budgetWitness ∧
    9 ∣ (Nat.digits 10 budgetWitness).sum ∧
    5 ^ ((Nat.digits 10 budgetWitness).count 5 +
      padicValNat 5 (Nat.digits 10 budgetWitness).sum) ∣ budgetWitness ∧
    7 ^ ((Nat.digits 10 budgetWitness).count 7 +
      padicValNat 7 (Nat.digits 10 budgetWitness).sum) ∣ budgetWitness ∧
    (Nat.digits 10 budgetWitness).count 5 +
      padicValNat 5 (Nat.digits 10 budgetWitness).sum ≤ 8 := by
  rw [combined_budget_sum_valuations.2.1, combined_budget_sum_valuations.2.2,
    combined_budget_digits]
  norm_num [budgetWitness, List.count_cons]
  exact ⟨10, rfl⟩

theorem combined_budget_inequality_fails :
    ¬ 6 * padicValNat 3 budgetWitness + 9 * (Nat.digits 10 budgetWitness).count 7 ≤
      (Nat.digits 10 budgetWitness).sum + 6 * (Nat.digits 10 budgetWitness).count 5 + 3 := by
  rw [combined_budget_number_valuations.1, combined_budget_digits]
  decide

theorem combined_budget_original_hypothesis_fails :
    ¬ (Nat.digits 10 budgetWitness).prod ∣ budgetWitness ∧
    ¬ (Nat.digits 10 budgetWitness).prod * (Nat.digits 10 budgetWitness).sum ∣
      budgetWitness := by
  rw [combined_budget_digits]
  norm_num [budgetWitness]

/-- The proposed auxiliary statement fails even after all of the listed
    oddness, alphabet, digit-sum, and full five/seven-primary conditions. -/
theorem combined_budget_universal_claim_false :
    ¬ (∀ k : ℕ, k % 2 = 1 → Odd (Nat.digits 10 k).length →
      (∀ d ∈ Nat.digits 10 k, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9) →
      1 ∉ Nat.digits 10 k → 9 ∣ (Nat.digits 10 k).sum →
      5 ^ ((Nat.digits 10 k).count 5 + padicValNat 5 (Nat.digits 10 k).sum) ∣ k →
      7 ^ ((Nat.digits 10 k).count 7 + padicValNat 7 (Nat.digits 10 k).sum) ∣ k →
      (Nat.digits 10 k).count 5 + padicValNat 5 (Nat.digits 10 k).sum ≤ 8 →
      6 * padicValNat 3 k + 9 * (Nat.digits 10 k).count 7 ≤
        (Nat.digits 10 k).sum + 6 * (Nat.digits 10 k).count 5 + 3) := by
  intro h
  rcases combined_budget_primary_hypotheses with ⟨ho, hl, hd, h1, hs, h5, h7, hb⟩
  exact combined_budget_inequality_fails (h budgetWitness ho hl hd h1 hs h5 h7 hb)

end A398769.RoundFive

#print axioms A398769.RoundFive.combined_budget_digits
#print axioms A398769.RoundFive.combined_budget_digit_statistics
#print axioms A398769.RoundFive.combined_budget_number_valuations
#print axioms A398769.RoundFive.combined_budget_sum_valuations
#print axioms A398769.RoundFive.combined_budget_primary_hypotheses
#print axioms A398769.RoundFive.combined_budget_inequality_fails
#print axioms A398769.RoundFive.combined_budget_original_hypothesis_fails
#print axioms A398769.RoundFive.combined_budget_universal_claim_false
