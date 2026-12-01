import OMAResearch.A277439.CofactorValuation
import OMAResearch.A277439.ValuationKernel

/-! Prime-square valuations from exact support and a bounded endpoint kernel. -/
set_option maxHeartbeats 2000000

namespace ResearchCheckpoint.A277439
open OMA.S_oeis_a277439
open scoped BigOperators

theorem E_endpoint_recurrence {a : ℕ} (ha : 0 < a) :
    E a 1 = (if a = 1 then 1 else 0) - (if 2 ∣ a then E (a / 2) 1 else 0) := by
  have hs : (∑ q ∈ Finset.Icc 2 a, kernelTerm a 2 q) =
      if 2 ∣ a then E (a / 2) 1 else 0 := by
    by_cases hd : 2 ∣ a
    · rw [if_pos hd]
      calc
        _ = kernelTerm a 2 2 := by
          apply Finset.sum_eq_single 2
          · intro q hq hne
            have hq2 := (Finset.mem_Icc.mp hq).1
            have hnd : ¬ q ∣ 2 := by
              intro hdq
              have hqle := Nat.le_of_dvd (by decide : 0 < 2) hdq
              omega
            simp [kernelTerm, hnd]
          · intro hnot
            exact False.elim (hnot (Finset.mem_Icc.mpr ⟨le_rfl, Nat.le_of_dvd ha hd⟩))
        _ = _ := by simp [kernelTerm, hd]
    · rw [if_neg hd]
      apply Finset.sum_eq_zero
      intro q hq
      by_cases hqa : q ∣ a ∧ q ∣ 2
      · have hq2 := (Finset.mem_Icc.mp hq).1
        have hqle := Nat.le_of_dvd (by decide : 0 < 2) hqa.2
        have he : q = 2 := by omega
        exact False.elim (hd (he ▸ hqa.1))
      · simp [kernelTerm, hqa]
  rw [E_recurrence ha (by decide)]
  norm_num only [Nat.sub_self, kernelTerm_zero, Finset.sum_const_zero, sub_zero,
    Nat.reduceAdd]
  rw [hs]

theorem E_endpoint_bounds : ∀ a : ℕ, 0 < a → -1 ≤ E a 1 ∧ E a 1 ≤ 1 := by
  intro a
  induction a using Nat.strong_induction_on with
  | h a ih =>
    intro ha
    rw [E_endpoint_recurrence ha]
    by_cases ha1 : a = 1
    · subst a
      norm_num
    · rw [if_neg ha1]
      by_cases hd : 2 ∣ a
      · rw [if_pos hd]
        have hpos : 0 < a / 2 := Nat.div_pos (Nat.le_of_dvd ha hd) (by decide)
        have hb := ih (a / 2) (Nat.div_lt_self ha (by decide)) hpos
        omega
      · rw [if_neg hd]
        norm_num

theorem valuation_divisor_prime_square_sub_one_zero {p d k : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hk2 : 2 ≤ k) (hprod : k * d = p ^ 2 - 1) :
    padicValRat p (c d) = 0 := by
  have hp : p.Prime := Fact.out
  by_contra hne
  obtain ⟨a, ha, hdlo, hdhi⟩ := valuation_support hne
  have hpm : p - 1 + 1 = p := by omega
  have hpow : p ^ 2 - 1 + 1 = p ^ 2 :=
    Nat.sub_add_cancel (Nat.succ_le_of_lt (pow_pos hp.pos 2))
  have hscaledlo := Nat.mul_lt_mul_of_pos_left hdlo (show 0 < k by omega)
  have hscaledhi := Nat.mul_lt_mul_of_pos_left hdhi (show 0 < k by omega)
  have hAlo : p ≤ k * a := by
    by_contra hb
    have hs := Nat.mul_le_mul_right (p + 1) (show k * a ≤ p - 1 by omega)
    nlinarith
  have hAhi : k * a ≤ p := by
    by_contra hb
    have hs := Nat.mul_le_mul_right (p - 1) (show p + 1 ≤ k * a by omega)
    nlinarith
  have he : k * a = p := by omega
  have hkp : k ∣ p := ⟨a, he.symm⟩
  have hk : k = p := (Nat.dvd_prime_two_le hp hk2).mp hkp
  have hdiv : p ∣ p ^ 2 - 1 := by rw [← hprod, hk]; exact dvd_mul_right p d
  have hdivsq : p ∣ p ^ 2 := dvd_pow (dvd_refl p) (by decide)
  have hone : p ∣ 1 := by
    have hs := Nat.dvd_sub hdivsq hdiv
    have heq : p ^ 2 - (p ^ 2 - 1) = 1 := by omega
    simpa [heq] using hs
  exact hp.not_dvd_one hone

theorem valuation_prime_square_lower_product {p : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) : padicValRat p (properDivisorProduct (p ^ 2 - 1)) = 0 := by
  rw [properDivisorProduct, valuation_product _ _ (by
    intro d hd
    exact c_ne_zero (Nat.pos_of_mem_properDivisors hd))]
  apply Finset.sum_eq_zero
  intro d hd
  exact valuation_divisor_prime_square_sub_one_zero hp3
    (Nat.one_lt_div_of_mem_properDivisors hd)
    (Nat.div_mul_cancel (Nat.mem_properDivisors.mp hd).1)

theorem valuation_prime_square_upper_product {p : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) : padicValRat p (properDivisorProduct (p ^ 2 + 1)) =
      padicValRat p (c ((p ^ 2 + 1) / 2)) := by
  have hp : p.Prime := Fact.out
  have hpmod : p % 2 = 1 := hp.eq_two_or_odd.resolve_left (by omega)
  have heven : 2 ∣ p ^ 2 + 1 := by
    apply Nat.dvd_of_mod_eq_zero
    simp [Nat.add_mod, Nat.pow_mod, hpmod]
  have htwo : 2 * ((p ^ 2 + 1) / 2) = p ^ 2 + 1 := Nat.mul_div_cancel' heven
  have hmem : (p ^ 2 + 1) / 2 ∈ (p ^ 2 + 1).properDivisors := by
    apply Nat.mem_properDivisors.mpr
    exact ⟨Nat.div_dvd_of_dvd heven, by nlinarith⟩
  rw [properDivisorProduct, valuation_product _ _ (by
    intro d hd
    exact c_ne_zero (Nat.pos_of_mem_properDivisors hd))]
  apply Finset.sum_eq_single ((p ^ 2 + 1) / 2)
  · intro d hd hne
    have hq2 := Nat.one_lt_div_of_mem_properDivisors hd
    have hprod := Nat.div_mul_cancel (Nat.mem_properDivisors.mp hd).1
    have hq3 : 3 ≤ (p ^ 2 + 1) / d := by
      by_contra hb
      have he : (p ^ 2 + 1) / d = 2 := by omega
      rw [he] at hprod
      have hd' : d = (p ^ 2 + 1) / 2 := by nlinarith
      exact hne hd'
    exact valuation_divisor_prime_square_add_one_zero hp3 hq3 hprod
  · intro hnot
    exact False.elim (hnot hmem)

theorem valuation_prime_square_upper_endpoint {p : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) : padicValRat p (c ((p ^ 2 + 1) / 2)) = E ((p + 1) / 2) 1 := by
  have hp : p.Prime := Fact.out
  have hpmod : p % 2 = 1 := hp.eq_two_or_odd.resolve_left (by omega)
  have heven : 2 ∣ p ^ 2 + 1 := by
    apply Nat.dvd_of_mod_eq_zero
    simp [Nat.add_mod, Nat.pow_mod, hpmod]
  have hpeven : 2 ∣ p + 1 := by
    apply Nat.dvd_of_mod_eq_zero
    omega
  have htwo : 2 * ((p ^ 2 + 1) / 2) = p ^ 2 + 1 := Nat.mul_div_cancel' heven
  have hpa : 2 * ((p + 1) / 2) = p + 1 := Nat.mul_div_cancel' hpeven
  have hpm : p - 1 + 1 = p := by omega
  have hid : (p ^ 2 + 1) / 2 = ((p + 1) / 2) * (p - 1) + 1 := by nlinarith
  rw [hid]
  exact valuation_lower_strip ((p + 1) / 2) (by omega) 1 (by decide) (by omega) (by omega)

/-- The prime-square formula in its exact endpoint-kernel form. -/
theorem valuation_prime_square_endpoint {p : ℕ} [Fact p.Prime] (hp3 : 3 ≤ p) :
    padicValRat p (c (p ^ 2)) = 2 - E ((p + 1) / 2) 1 := by
  rw [valuation_recurrence_properDivisorProducts (by nlinarith),
    valuation_prime_square_lower_product hp3, valuation_prime_square_upper_product hp3,
    valuation_prime_square_upper_endpoint hp3, padicValNat.prime_pow]
  norm_num

/-- Every odd prime square has strictly positive own-prime valuation. -/
theorem valuation_prime_square_bounds {p : ℕ} [Fact p.Prime] (hp3 : 3 ≤ p) :
    1 ≤ padicValRat p (c (p ^ 2)) ∧ padicValRat p (c (p ^ 2)) ≤ 3 := by
  rw [valuation_prime_square_endpoint hp3]
  have he := E_endpoint_bounds ((p + 1) / 2) (by omega)
  omega

theorem sum_properDivisors_mul_prime {r t : ℕ} (hr : r.Prime) (ht : 0 < t)
    (hrt : ¬ r ∣ t) (f : ℕ → ℤ) :
    (∑ d ∈ (r * t).properDivisors, f d) =
      (∑ d ∈ t.divisors, f d) + ∑ h ∈ t.properDivisors, f (r * h) := by
  have hs := sum_divisors_mul_prime hr ht hrt f
  rw [← Nat.insert_self_properDivisors (Nat.ne_of_gt (Nat.mul_pos hr.pos ht)),
    Finset.sum_insert Nat.self_notMem_properDivisors,
    ← Nat.insert_self_properDivisors (Nat.ne_of_gt ht),
    Finset.sum_insert Nat.self_notMem_properDivisors,
    Finset.sum_insert Nat.self_notMem_properDivisors] at hs
  rw [← Nat.insert_self_properDivisors (Nat.ne_of_gt ht),
    Finset.sum_insert Nat.self_notMem_properDivisors]
  linarith

/-- The repeated largest prime has a strictly positive denominator coordinate. -/
theorem valuation_repeated_largest_prime_product {p q : ℕ} [Fact p.Prime]
    (hq : q.Prime) (hqp : q < p) :
    padicValRat p (properDivisorProduct (p ^ 2 * q)) =
      2 + padicValRat p (c (p ^ 2)) := by
  have hp : p.Prime := Fact.out
  have hqn : ¬ q ∣ p ^ 2 := by
    intro hd
    have hqp' : q ∣ p := hq.dvd_of_dvd_pow hd
    have he : q = p := (Nat.dvd_prime_two_le hp hq.two_le).mp hqp'
    omega
  rw [properDivisorProduct, valuation_product _ _ (by
    intro d hd
    exact c_ne_zero (Nat.pos_of_mem_properDivisors hd))]
  rw [Nat.mul_comm (p ^ 2) q,
    sum_properDivisors_mul_prime hq (pow_pos hp.pos 2) hqn,
    Nat.sum_divisors_prime_pow hp, Nat.properDivisors_prime_pow hp 2, Finset.sum_map]
  have heq : padicValRat p (c (q * p)) = 1 := by
    rw [Nat.mul_comm q p]
    exact valuation_at_prime_multiple_all hq.pos hqp
  have heone : padicValRat p (c 1) = 0 := valuation_below_prime hp.one_lt
  have heq0 : padicValRat p (c q) = 0 := valuation_below_prime hqp
  simp [Finset.sum_range_succ, heq, heone, heq0, valuation_at_prime]
  ring

theorem valuation_repeated_largest_prime_product_pos {p q : ℕ} [Fact p.Prime]
    (hq : q.Prime) (hqp : q < p) :
    3 ≤ padicValRat p (properDivisorProduct (p ^ 2 * q)) := by
  have hp3 : 3 ≤ p := by have := hq.two_le; omega
  rw [valuation_repeated_largest_prime_product hq hqp]
  have hb := valuation_prime_square_bounds (p := p) hp3
  omega

theorem valuation_prime_cube_product {p : ℕ} [Fact p.Prime] (hp3 : 3 ≤ p) :
    padicValRat p (properDivisorProduct (p ^ 3)) =
      1 + padicValRat p (c (p ^ 2)) := by
  have hp : p.Prime := Fact.out
  rw [properDivisorProduct, valuation_product _ _ (by
    intro d hd
    exact c_ne_zero (Nat.pos_of_mem_properDivisors hd)),
    Nat.properDivisors_prime_pow hp 3, Finset.sum_map]
  have heone : padicValRat p (c 1) = 0 := valuation_below_prime hp.one_lt
  simp [Finset.sum_range_succ, heone, valuation_at_prime]

theorem prime_neighbor_product_obstruction {p m n : ℕ} [Fact p.Prime]
    (hn : 2 < n) (hm : padicValRat p (properDivisorProduct m) ≠ 0)
    (hpair : (n - 1 = m ∧ (n + 1).Prime) ∨ (n + 1 = m ∧ (n - 1).Prime)) :
    c n ≠ n := by
  intro he
  have hv := valuation_recurrence_properDivisorProducts (p := p) (n := n) (by omega)
  have he' : padicValRat p (c n) = (padicValNat p n : ℤ) := by
    rw [he, padicValRat.of_nat]
  rw [he'] at hv
  rcases hpair with ⟨hl, hr⟩ | ⟨hr, hl⟩
  · rw [hl, valuation_prime_properDivisorProduct hr] at hv
    apply hm
    omega
  · rw [hr, valuation_prime_properDivisorProduct hl] at hv
    apply hm
    omega

/-- An original-conjecture family with a repeated largest neighboring prime. -/
theorem repeated_largest_prime_neighbor_obstruction {p q n : ℕ} [Fact p.Prime]
    (hq : q.Prime) (hqp : q < p) (hn : 2 < n)
    (hpair : (n - 1 = p ^ 2 * q ∧ (n + 1).Prime) ∨
      (n + 1 = p ^ 2 * q ∧ (n - 1).Prime)) : c n ≠ n := by
  apply prime_neighbor_product_obstruction (p := p) hn _ hpair
  have hv := valuation_repeated_largest_prime_product_pos hq hqp
  omega

/-- The odd prime-cube neighbor family, now against the canonical definition. -/
theorem prime_cube_neighbor_obstruction {p n : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hn : 2 < n)
    (hpair : (n - 1 = p ^ 3 ∧ (n + 1).Prime) ∨
      (n + 1 = p ^ 3 ∧ (n - 1).Prime)) : c n ≠ n := by
  apply prime_neighbor_product_obstruction (p := p) hn _ hpair
  rw [valuation_prime_cube_product hp3]
  have hv := valuation_prime_square_bounds (p := p) hp3
  omega

#print axioms E_endpoint_recurrence
#print axioms E_endpoint_bounds
#print axioms valuation_divisor_prime_square_sub_one_zero
#print axioms valuation_prime_square_endpoint
#print axioms valuation_prime_square_bounds
#print axioms valuation_repeated_largest_prime_product_pos
#print axioms repeated_largest_prime_neighbor_obstruction
#print axioms prime_cube_neighbor_obstruction

end ResearchCheckpoint.A277439
