import OMAResearch.A277439.ValuationKernel

/-!
Sign and noncancellation properties of the universal kernel at odd first
arguments. This module leaves the frozen valuation-kernel proof unchanged.
-/

set_option maxHeartbeats 1000000

namespace ResearchCheckpoint.A277439

open scoped BigOperators

theorem odd_divisor_and_quotient {a q : ℕ} (ha : Odd a) (hd : q ∣ a) :
    Odd q ∧ Odd (a / q) := by
  apply Nat.odd_mul.mp
  simpa [Nat.mul_div_cancel' hd] using ha

theorem even_quotient_of_odd {u q : ℕ} (hq : Odd q) (hd : q ∣ u) (hu : Even u) :
    Even (u / q) := by
  by_contra hnot
  have hodd : Odd (u / q) := Nat.not_even_iff_odd.mp hnot
  have hprod : Odd u := by
    simpa [Nat.mul_div_cancel' hd] using hq.mul hodd
  exact (Nat.not_odd_iff_even.mpr hu) hprod

theorem odd_quotient {u q : ℕ} (hd : q ∣ u) (hu : Odd u) : Odd (u / q) := by
  have hprod : Odd (q * (u / q)) := by simpa [Nat.mul_div_cancel' hd] using hu
  exact (Nat.odd_mul.mp hprod).2

theorem kernelTerm_sign_of_smaller {a u q : ℕ} (ha : Odd a) (hq : 2 ≤ q)
    (ih : ∀ b < a, Odd b → ∀ s : ℕ,
      (Even s → E b s ≤ 0) ∧ (Odd s → 0 ≤ E b s)) :
    (Even u → kernelTerm a u q ≤ 0) ∧ (Odd u → 0 ≤ kernelTerm a u q) := by
  have hap : 0 < a := ha.pos
  by_cases hd : q ∣ a ∧ q ∣ u
  · rw [kernelTerm, if_pos hd]
    obtain ⟨hqo, hbo⟩ := odd_divisor_and_quotient ha hd.1
    have hs := ih (a / q) (Nat.div_lt_self hap (by omega)) hbo (u / q)
    constructor
    · intro hu
      exact hs.1 (even_quotient_of_odd hqo hd.2 hu)
    · intro hu
      exact hs.2 (odd_quotient hd.2 hu)
  · simp [kernelTerm, hd]

/-- For odd `a`, kernel coefficients have the sign prescribed by the parity
of the second argument. In centered coordinates, this is `(-1)^b`. -/
theorem E_sign_of_odd : ∀ a : ℕ, Odd a → ∀ t : ℕ,
    (Even t → E a t ≤ 0) ∧ (Odd t → 0 ≤ E a t) := by
  intro a
  induction a using Nat.strong_induction_on with
  | h a ih =>
    intro ha t
    by_cases ht0 : t = 0
    · simp [ht0, E_zero]
    have ht : 0 < t := Nat.pos_of_ne_zero ht0
    have hrec := E_recurrence ha.pos ht
    have hterms : ∀ u q : ℕ, q ∈ Finset.Icc 2 a →
        (Even u → kernelTerm a u q ≤ 0) ∧ (Odd u → 0 ≤ kernelTerm a u q) := by
      intro u q hq
      exact kernelTerm_sign_of_smaller ha (Finset.mem_Icc.mp hq).1 ih
    constructor
    · intro heven
      have hm : Odd (t - 1) := Nat.Even.sub_odd (by omega) heven odd_one
      have hp : Odd (t + 1) := heven.add_odd odd_one
      have hsm : (0 : ℤ) ≤ ∑ q ∈ Finset.Icc 2 a, kernelTerm a (t - 1) q :=
        Finset.sum_nonneg (fun q hq => (hterms _ q hq).2 hm)
      have hsp : (0 : ℤ) ≤ ∑ q ∈ Finset.Icc 2 a, kernelTerm a (t + 1) q :=
        Finset.sum_nonneg (fun q hq => (hterms _ q hq).2 hp)
      have hne : a ≠ t := by
        intro heq
        subst t
        exact (Nat.not_even_iff_odd.mpr ha) heven
      rw [if_neg hne] at hrec
      omega
    · intro hodd
      have hm : Even (t - 1) := Nat.Odd.sub_odd hodd odd_one
      have hp : Even (t + 1) := hodd.add_odd odd_one
      have hsm : (∑ q ∈ Finset.Icc 2 a, kernelTerm a (t - 1) q : ℤ) ≤ 0 :=
        Finset.sum_nonpos (fun q hq => (hterms _ q hq).1 hm)
      have hsp : (∑ q ∈ Finset.Icc 2 a, kernelTerm a (t + 1) q : ℤ) ≤ 0 :=
        Finset.sum_nonpos (fun q hq => (hterms _ q hq).1 hp)
      have hsource : (0 : ℤ) ≤ if a = t then 1 else 0 := by split_ifs <;> norm_num
      omega

theorem kernelTerm_sign_of_odd {a u q : ℕ} (ha : Odd a) (hq : 2 ≤ q) :
    (Even u → kernelTerm a u q ≤ 0) ∧ (Odd u → 0 ≤ kernelTerm a u q) := by
  apply kernelTerm_sign_of_smaller ha hq
  intro b hb hbo s
  exact E_sign_of_odd b hbo s

/-- At odd first arguments, a nonzero summand cannot be canceled by the
other branch or by other divisors. -/
theorem kernel_nonzero_of_odd_child {a t q : ℕ} (ha : Odd a) (ht : 0 < t)
    (hq : q ∈ Finset.Icc 2 a)
    (hchild : kernelTerm a (t - 1) q ≠ 0 ∨ kernelTerm a (t + 1) q ≠ 0) :
    E a t ≠ 0 := by
  intro hzero
  have hrec := E_recurrence ha.pos ht
  rw [hzero] at hrec
  rcases Nat.even_or_odd t with heven | hodd
  · have hm : Odd (t - 1) := Nat.Even.sub_odd (by omega) heven odd_one
    have hp : Odd (t + 1) := heven.add_odd odd_one
    have hnm : ∀ i ∈ Finset.Icc 2 a, (0 : ℤ) ≤ kernelTerm a (t - 1) i := by
      intro i hi
      exact (kernelTerm_sign_of_odd ha (Finset.mem_Icc.mp hi).1).2 hm
    have hnp : ∀ i ∈ Finset.Icc 2 a, (0 : ℤ) ≤ kernelTerm a (t + 1) i := by
      intro i hi
      exact (kernelTerm_sign_of_odd ha (Finset.mem_Icc.mp hi).1).2 hp
    have hsm := Finset.sum_nonneg hnm
    have hsp := Finset.sum_nonneg hnp
    have hne : a ≠ t := by
      intro heq
      subst t
      exact (Nat.not_even_iff_odd.mpr ha) heven
    rw [if_neg hne] at hrec
    have hsm0 : (∑ i ∈ Finset.Icc 2 a, kernelTerm a (t - 1) i : ℤ) = 0 := by omega
    have hsp0 : (∑ i ∈ Finset.Icc 2 a, kernelTerm a (t + 1) i : ℤ) = 0 := by omega
    have hqm := (Finset.sum_eq_zero_iff_of_nonneg hnm).mp hsm0 q hq
    have hqp := (Finset.sum_eq_zero_iff_of_nonneg hnp).mp hsp0 q hq
    exact hchild.elim (fun h => h hqm) (fun h => h hqp)
  · have hm : Even (t - 1) := Nat.Odd.sub_odd hodd odd_one
    have hp : Even (t + 1) := hodd.add_odd odd_one
    have hnm : ∀ i ∈ Finset.Icc 2 a, kernelTerm a (t - 1) i ≤ (0 : ℤ) := by
      intro i hi
      exact (kernelTerm_sign_of_odd ha (Finset.mem_Icc.mp hi).1).1 hm
    have hnp : ∀ i ∈ Finset.Icc 2 a, kernelTerm a (t + 1) i ≤ (0 : ℤ) := by
      intro i hi
      exact (kernelTerm_sign_of_odd ha (Finset.mem_Icc.mp hi).1).1 hp
    have hsm := Finset.sum_nonpos hnm
    have hsp := Finset.sum_nonpos hnp
    have hsource : (0 : ℤ) ≤ if a = t then 1 else 0 := by split_ifs <;> norm_num
    have hsm0 : (∑ i ∈ Finset.Icc 2 a, kernelTerm a (t - 1) i : ℤ) = 0 := by omega
    have hsp0 : (∑ i ∈ Finset.Icc 2 a, kernelTerm a (t + 1) i : ℤ) = 0 := by omega
    have hqm := (Finset.sum_eq_zero_iff_of_nonpos hnm).mp hsm0 q hq
    have hqp := (Finset.sum_eq_zero_iff_of_nonpos hnp).mp hsp0 q hq
    exact hchild.elim (fun h => h hqm) (fun h => h hqp)

theorem kernel_nonzero_of_odd_contributing_child {a t q : ℕ}
    (ha : Odd a) (ht : 0 < t) (hq : q ∈ Finset.Icc 2 a) (hqa : q ∣ a)
    (hchild : (q ∣ t - 1 ∧ E (a / q) ((t - 1) / q) ≠ 0) ∨
      (q ∣ t + 1 ∧ E (a / q) ((t + 1) / q) ≠ 0)) : E a t ≠ 0 := by
  apply kernel_nonzero_of_odd_child ha ht hq
  rcases hchild with ⟨hd, he⟩ | ⟨hd, he⟩
  · exact Or.inl (by simpa [kernelTerm, hqa, hd] using he)
  · exact Or.inr (by simpa [kernelTerm, hqa, hd] using he)

end ResearchCheckpoint.A277439

#print axioms ResearchCheckpoint.A277439.E_sign_of_odd
#print axioms ResearchCheckpoint.A277439.kernelTerm_sign_of_odd
#print axioms ResearchCheckpoint.A277439.kernel_nonzero_of_odd_child
#print axioms ResearchCheckpoint.A277439.kernel_nonzero_of_odd_contributing_child
