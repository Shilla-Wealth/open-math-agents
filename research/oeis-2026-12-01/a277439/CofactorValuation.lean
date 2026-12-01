import OMAResearch.A277439.LargePrime

/-!
Exact cofactor decomposition for proper-divisor products of the canonical c.
The prime-multiple input is already proved in LargePrime; only its p=2
endpoint is added here. No canonical main theorem is used.
-/

set_option maxHeartbeats 2000000

namespace ResearchCheckpoint.A277439
open OMA.S_oeis_a277439
open scoped BigOperators

/-- The natural proper-divisor product; the factor c(1)=1 is harmless. -/
def properDivisorProduct (m : ℕ) : ℚ := ∏ d ∈ m.properDivisors, c d

theorem valuation_at_prime_multiple_all {p h : ℕ} [Fact p.Prime]
    (hh : 0 < h) (hhp : h < p) : padicValRat p (c (p * h)) = 1 := by
  have hp : p.Prime := Fact.out
  by_cases hp3 : 3 ≤ p
  · exact valuation_at_prime_multiple hp3 hh hhp
  · have hp2 : p = 2 := by have := hp.two_le; omega
    have hh1 : h = 1 := by omega
    simpa [hh1] using (valuation_at_prime (p := p))

theorem divisors_mul_prime_union {p t : ℕ} (hp : p.Prime) (ht : 0 < t) :
    (p * t).divisors = t.divisors ∪ t.divisors.image (fun h => p * h) := by
  ext d
  simp only [Finset.mem_union, Finset.mem_image, Nat.mem_divisors]
  constructor
  · rintro ⟨hd, _⟩
    by_cases hpd : p ∣ d
    · obtain ⟨h, rfl⟩ := hpd
      right
      refine ⟨h, ⟨?_, Nat.ne_of_gt ht⟩, rfl⟩
      exact (Nat.mul_dvd_mul_iff_left hp.pos).mp hd
    · left
      refine ⟨?_, Nat.ne_of_gt ht⟩
      exact (hp.coprime_iff_not_dvd.mpr hpd).symm.dvd_of_dvd_mul_left hd
  · intro hd
    refine ⟨?_, Nat.ne_of_gt (Nat.mul_pos hp.pos ht)⟩
    rcases hd with hd | ⟨h, hh, rfl⟩
    · exact dvd_mul_of_dvd_right hd.1 p
    · exact Nat.mul_dvd_mul_left p hh.1

theorem divisors_prime_union_disjoint {p t : ℕ} (hpt : ¬ p ∣ t) :
    Disjoint t.divisors (t.divisors.image (fun h => p * h)) := by
  apply Finset.disjoint_left.mpr
  intro d hd hi
  obtain ⟨h, hh, rfl⟩ := Finset.mem_image.mp hi
  exact hpt (dvd_trans (dvd_mul_right p h) (Nat.dvd_of_mem_divisors hd))

theorem sum_divisors_mul_prime {p t : ℕ} (hp : p.Prime) (ht : 0 < t)
    (hpt : ¬ p ∣ t) (f : ℕ → ℤ) :
    (∑ d ∈ (p * t).divisors, f d) =
      (∑ d ∈ t.divisors, f d) + ∑ h ∈ t.divisors, f (p * h) := by
  rw [divisors_mul_prime_union hp ht, Finset.sum_union (divisors_prime_union_disjoint hpt)]
  congr 1
  apply Finset.sum_image
  intro a ha b hb he
  exact Nat.eq_of_mul_eq_mul_left hp.pos he

/-- The exact multiplicative cofactor identity, before valuation bounds. -/
theorem properDivisorProduct_mul_prime {p t : ℕ} [Fact p.Prime]
    (ht : 0 < t) (hpt : ¬ p ∣ t) :
    padicValRat p (properDivisorProduct (p * t)) =
      (∑ d ∈ t.divisors, padicValRat p (c d)) +
        ∑ h ∈ t.properDivisors, padicValRat p (c (p * h)) := by
  have hp : p.Prime := Fact.out
  have hpdt : 0 < p * t := Nat.mul_pos hp.pos ht
  have hv : padicValRat p (properDivisorProduct (p * t)) =
      ∑ d ∈ (p * t).properDivisors, padicValRat p (c d) := by
    apply valuation_product
    intro d hd
    exact c_ne_zero (Nat.pos_of_mem_properDivisors hd)
  rw [hv]
  have hs := sum_divisors_mul_prime hp ht hpt (fun d => padicValRat p (c d))
  rw [← Nat.insert_self_properDivisors (Nat.ne_of_gt hpdt),
    Finset.sum_insert Nat.self_notMem_properDivisors,
    ← Nat.insert_self_properDivisors (Nat.ne_of_gt ht),
    Finset.sum_insert Nat.self_notMem_properDivisors,
    Finset.sum_insert Nat.self_notMem_properDivisors] at hs
  rw [← Nat.insert_self_properDivisors (Nat.ne_of_gt ht),
    Finset.sum_insert Nat.self_notMem_properDivisors]
  linarith

/-- If every proper divisor of the cofactor lies below p, its entire
contribution except the cofactor itself vanishes. -/
theorem cofactor_divisor_sum {p t : ℕ} [Fact p.Prime] (ht : 0 < t)
    (hsmall : ∀ h ∈ t.properDivisors, h < p) :
    (∑ d ∈ t.divisors, padicValRat p (c d)) = padicValRat p (c t) := by
  rw [← Nat.insert_self_properDivisors (Nat.ne_of_gt ht),
    Finset.sum_insert Nat.self_notMem_properDivisors]
  have hz : (∑ d ∈ t.properDivisors, padicValRat p (c d)) = 0 := by
    apply Finset.sum_eq_zero
    intro d hd
    exact valuation_below_prime (hsmall d hd)
  rw [hz, add_zero]

/-- Exact cofactor reduction with a positive proper-divisor count. -/
theorem valuation_cofactor_product {p t : ℕ} [Fact p.Prime]
    (ht : 0 < t) (hpt : ¬ p ∣ t)
    (hsmall : ∀ h ∈ t.properDivisors, h < p) :
    padicValRat p (properDivisorProduct (p * t)) =
      (t.properDivisors.card : ℤ) + padicValRat p (c t) := by
  rw [properDivisorProduct_mul_prime ht hpt, cofactor_divisor_sum ht hsmall]
  have hs : (∑ h ∈ t.properDivisors, padicValRat p (c (p * h))) =
      (t.properDivisors.card : ℤ) := by
    calc
      _ = ∑ h ∈ t.properDivisors, (1 : ℤ) := by
        apply Finset.sum_congr rfl
        intro h hh
        exact valuation_at_prime_multiple_all (Nat.pos_of_mem_properDivisors hh) (hsmall h hh)
      _ = _ := by simp
  rw [hs, add_comm]

/-- The same identity written using tau(t), the number of positive divisors. -/
theorem valuation_cofactor_product_divisor_count {p t : ℕ} [Fact p.Prime]
    (ht : 0 < t) (hpt : ¬ p ∣ t)
    (hsmall : ∀ h ∈ t.properDivisors, h < p) :
    padicValRat p (properDivisorProduct (p * t)) =
      (t.divisors.card : ℤ) - 1 + padicValRat p (c t) := by
  have hc := congrArg Finset.card (Nat.insert_self_properDivisors (Nat.ne_of_gt ht))
  simp only [Finset.card_insert_of_notMem Nat.self_notMem_properDivisors] at hc
  have hc' : (t.properDivisors.card : ℤ) + 1 = (t.divisors.card : ℤ) := by
    exact_mod_cast hc
  rw [valuation_cofactor_product ht hpt hsmall]
  omega

/-- A strictly positive surviving cofactor valuation prevents a unit product. -/
theorem cofactor_product_ne_one {p t : ℕ} [Fact p.Prime]
    (ht : 0 < t) (hpt : ¬ p ∣ t)
    (hsmall : ∀ h ∈ t.properDivisors, h < p)
    (hbound : -(t.properDivisors.card : ℤ) < padicValRat p (c t)) :
    properDivisorProduct (p * t) ≠ 1 := by
  intro he
  have hv := valuation_cofactor_product ht hpt hsmall
  rw [he] at hv
  simp only [padicValRat.one] at hv
  omega

/-- A nonzero factor valuation records an actual proper-divisor edge. -/
theorem factor_nonzero_valuation_data {p n m i : ℕ}
    (hne : padicValRat p (factor n m i) ≠ 0) :
    m / (i + 1) < n ∧ i + 1 ∣ m ∧ padicValRat p (c (m / (i + 1))) ≠ 0 := by
  unfold factor at hne
  split_ifs at hne with hg hd
  · exact ⟨hg, hd, hne⟩
  · simp at hne
  · simp at hne

/-- The guarded indexed product has precisely the nontrivial proper-divisor
valuations, preserving each neighboring branch separately. -/
theorem factor_sum_eq_properDivisor_sum {p n m : ℕ} [Fact p.Prime]
    (hn : 2 ≤ n) (hm : 0 < m) (hmn : m ≤ n + 1) :
    (∑ i ∈ Finset.Icc 1 (n - 1), padicValRat p (factor n m i)) =
      ∑ d ∈ m.properDivisors, padicValRat p (c d) := by
  have hp : p.Prime := Fact.out
  refine Finset.sum_bij_ne_zero (fun i _ _ => m / (i + 1)) ?_ ?_ ?_ ?_
  · intro i hi hne
    have hi' := Finset.mem_Icc.mp hi
    have hs := factor_nonzero_valuation_data hne
    exact Nat.mem_properDivisors.mpr
      ⟨Nat.div_dvd_of_dvd hs.2.1, Nat.div_lt_self hm (by omega)⟩
  · intro i hi hne j hj hjne he
    have hi' := factor_nonzero_valuation_data hne
    have hj' := factor_nonzero_valuation_data hjne
    have hmi := Nat.mul_div_cancel' hi'.2.1
    have hmj := Nat.mul_div_cancel' hj'.2.1
    have hpos : 0 < m / (j + 1) :=
      Nat.div_pos (Nat.le_of_dvd hm hj'.2.1) (by omega)
    rw [he] at hmi
    have hij := Nat.eq_of_mul_eq_mul_right hpos (hmi.trans hmj.symm)
    omega
  · intro d hd hne
    have hd' := Nat.mem_properDivisors.mp hd
    have hdpos := Nat.pos_of_mem_properDivisors hd
    have hq2 : 2 ≤ m / d := Nat.one_lt_div_of_mem_properDivisors hd
    have hmul : m / d * d = m := Nat.div_mul_cancel hd'.1
    have hd2 : 2 ≤ d := by
      by_contra hb
      have hd1 : d = 1 := by omega
      subst d
      exact hne (valuation_below_prime hp.one_lt)
    have hqn : m / d ≤ n := by nlinarith
    have hdn : d < n := by nlinarith
    have hqdiv : m / d ∣ m := Nat.div_dvd_of_dvd hd'.1
    have hquot : m / (m / d) = d := by
      apply Nat.eq_of_mul_eq_mul_left (by omega : 0 < m / d)
      rw [Nat.mul_div_cancel' hqdiv, hmul]
    have hmem : m / d - 1 ∈ Finset.Icc 1 (n - 1) := Finset.mem_Icc.mpr ⟨by omega, by omega⟩
    have hval : factor n m (m / d - 1) = c d := by
      rw [factor, show m / d - 1 + 1 = m / d by omega, hquot,
        if_pos hdn, if_pos hqdiv]
    refine ⟨m / d - 1, hmem, ?_, ?_⟩
    · rw [hval]
      exact hne
    · rw [show m / d - 1 + 1 = m / d by omega, hquot]
  · intro i hi hne
    have hs := factor_nonzero_valuation_data hne
    simp [factor, hs.1, hs.2.1]

/-- Canonical valuation recurrence expressed by the natural proper-divisor
products; this is a theorem about the original guarded definition. -/
theorem valuation_recurrence_properDivisorProducts {p n : ℕ} [Fact p.Prime]
    (hn : 2 ≤ n) :
    padicValRat p (c n) = (padicValNat p n : ℤ) -
      padicValRat p (properDivisorProduct (n - 1)) -
      padicValRat p (properDivisorProduct (n + 1)) := by
  rw [valuation_recurrence (by omega),
    factor_sum_eq_properDivisor_sum hn (by omega) (by omega),
    factor_sum_eq_properDivisor_sum hn (by omega) (by omega)]
  have hv : ∀ m : ℕ, padicValRat p (properDivisorProduct m) =
      ∑ d ∈ m.properDivisors, padicValRat p (c d) := by
    intro m
    apply valuation_product
    intro d hd
    exact c_ne_zero (Nat.pos_of_mem_properDivisors hd)
  rw [hv, hv]
  ring

theorem valuation_prime_properDivisorProduct {p m : ℕ} [Fact p.Prime]
    (hm : m.Prime) : padicValRat p (properDivisorProduct m) = 0 := by
  have hp : p.Prime := Fact.out
  rw [properDivisorProduct, Nat.properDivisors_eq_singleton_one_iff_prime.mpr hm]
  simpa using (valuation_below_prime (p := p) (n := 1) hp.one_lt)

/-- A nonzero cofactor coordinate excludes the original fixed point when
its opposite neighbor is prime. All products use the canonical c. -/
theorem cofactor_prime_neighbor_obstruction {p t n : ℕ} [Fact p.Prime]
    (hn : 2 < n) (ht : 0 < t) (hpt : ¬ p ∣ t)
    (hsmall : ∀ h ∈ t.properDivisors, h < p)
    (hne : (t.properDivisors.card : ℤ) + padicValRat p (c t) ≠ 0)
    (hpair : (n - 1 = p * t ∧ (n + 1).Prime) ∨
      (n + 1 = p * t ∧ (n - 1).Prime)) : c n ≠ n := by
  intro he
  have hv := valuation_recurrence_properDivisorProducts (p := p) (n := n) (by omega)
  have he' : padicValRat p (c n) = (padicValNat p n : ℤ) := by
    rw [he, padicValRat.of_nat]
  rw [he'] at hv
  rcases hpair with ⟨hl, hr⟩ | ⟨hr, hl⟩
  · rw [hl, valuation_prime_properDivisorProduct hr,
      valuation_cofactor_product ht hpt hsmall] at hv
    apply hne
    omega
  · rw [hr, valuation_prime_properDivisorProduct hl,
      valuation_cofactor_product ht hpt hsmall] at hv
    apply hne
    omega

/-- A divisor of p²+1 with cofactor at least three cannot lie in the
p-valuation support. The quotient-two case is deliberately excluded. -/
theorem valuation_divisor_prime_square_add_one_zero {p d k : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hk3 : 3 ≤ k) (hprod : k * d = p ^ 2 + 1) :
    padicValRat p (c d) = 0 := by
  by_contra hne
  obtain ⟨a, ha, hdlo, hdhi⟩ := valuation_support hne
  have hpm : p - 1 + 1 = p := by omega
  have hscaledlo := Nat.mul_lt_mul_of_pos_left hdlo (show 0 < k by omega)
  have hscaledhi := Nat.mul_lt_mul_of_pos_left hdhi (show 0 < k by omega)
  have hAlo : p ≤ k * a := by
    by_contra hb
    have hs := Nat.mul_le_mul_right (p + 1) (show k * a ≤ p - 1 by omega)
    nlinarith
  have hAhi : k * a ≤ p + 1 := by
    by_contra hb
    have hs := Nat.mul_le_mul_right (p - 1) (show p + 2 ≤ k * a by omega)
    nlinarith
  have hkd : k ∣ p ^ 2 + 1 := ⟨d, hprod.symm⟩
  rcases (show k * a = p ∨ k * a = p + 1 by omega) with he | he
  · have hkp : k ∣ p := ⟨a, he.symm⟩
    have hkp2 : k ∣ p ^ 2 := dvd_pow hkp (by decide)
    have hk1 : k ∣ 1 := by
      have hs := Nat.dvd_sub hkd hkp2
      simpa using hs
    have := Nat.le_of_dvd (by decide : 0 < 1) hk1
    omega
  · have hkp : k ∣ p + 1 := ⟨a, he.symm⟩
    have hkprod : k ∣ (p + 1) * (p - 1) := dvd_mul_of_dvd_left hkp _
    have hid : p ^ 2 + 1 - (p + 1) * (p - 1) = 2 := by
      have heq : (p + 1) * (p - 1) + 2 = p ^ 2 + 1 := by nlinarith
      omega
    have hk2 : k ∣ 2 := by simpa [hid] using Nat.dvd_sub hkd hkprod
    have := Nat.le_of_dvd (by decide : 0 < 2) hk2
    omega

#print axioms valuation_at_prime_multiple_all
#print axioms sum_divisors_mul_prime
#print axioms properDivisorProduct_mul_prime
#print axioms cofactor_divisor_sum
#print axioms valuation_cofactor_product
#print axioms valuation_cofactor_product_divisor_count
#print axioms cofactor_product_ne_one
#print axioms factor_sum_eq_properDivisor_sum
#print axioms valuation_recurrence_properDivisorProducts
#print axioms cofactor_prime_neighbor_obstruction
#print axioms valuation_divisor_prime_square_add_one_zero

end ResearchCheckpoint.A277439
