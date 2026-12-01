import OMAStatements.S_oeis_a277439
import Mathlib

/-!
The large-prime obstruction H1 for OEIS A277439, including the square boundary,
the direct twin-prime implication, and an exact reduction of the original
target to the explicitly defined remaining proposition H2.

The proof uses the canonical recurrence without changing its definition.
Nonzero valuations lie in intervals around multiples of the prime. This
support condition leaves only one exceptional factor in the neighboring
recurrence, which a divisor-count induction controls. H2 itself is not proved
or assumed by this module, and no lemma invokes the canonical `main` theorem.
-/

set_option maxHeartbeats 1000000

namespace ResearchCheckpoint.A277439

open OMA.S_oeis_a277439
open scoped BigOperators

/-- One guarded factor in the defining recurrence. -/
def factor (n m i : ℕ) : ℚ :=
  if m / (i + 1) < n then
    if i + 1 ∣ m then c (m / (i + 1)) else 1
  else 1

theorem recurrence (n : ℕ) :
    c n = (n : ℚ) /
      (∏ i ∈ Finset.Icc 1 (n - 1), factor n (n + 1) i) /
      (∏ i ∈ Finset.Icc 1 (n - 1), factor n (n - 1) i) := by
  rw [c]
  rfl

theorem factor_pos_of {n m i : ℕ} (hm : 0 < m)
    (ih : ∀ k < n, 0 < k → 0 < c k) : 0 < factor n m i := by
  unfold factor
  split_ifs with hlt hdvd
  · apply ih _ hlt
    exact Nat.div_pos (Nat.le_of_dvd hm hdvd) (by omega)
  · norm_num
  · norm_num

theorem c_pos {n : ℕ} (hn : 0 < n) : 0 < c n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    rw [recurrence]
    apply div_pos
    · apply div_pos
      · exact_mod_cast hn
      · apply Finset.prod_pos
        intro i hi
        exact factor_pos_of (by omega) ih
    · apply Finset.prod_pos
      intro i hi
      have hi' := Finset.mem_Icc.mp hi
      exact factor_pos_of (by omega) ih

theorem c_ne_zero {n : ℕ} (hn : 0 < n) : c n ≠ 0 := ne_of_gt (c_pos hn)

theorem factor_pos {n m i : ℕ} (hm : 0 < m) : 0 < factor n m i :=
  factor_pos_of hm (fun _ _ hk => c_pos hk)

theorem plus_product_pos {n : ℕ} :
    0 < ∏ i ∈ Finset.Icc 1 (n - 1), factor n (n + 1) i := by
  apply Finset.prod_pos
  intro i hi
  exact factor_pos (by omega)

theorem minus_product_pos {n : ℕ} :
    0 < ∏ i ∈ Finset.Icc 1 (n - 1), factor n (n - 1) i := by
  apply Finset.prod_pos
  intro i hi
  have hi' := Finset.mem_Icc.mp hi
  exact factor_pos (by omega)

theorem valuation_product {p : ℕ} [Fact p.Prime] {α : Type*}
    (s : Finset α) (f : α → ℚ) (hf : ∀ i ∈ s, f i ≠ 0) :
    padicValRat p (∏ i ∈ s, f i) = ∑ i ∈ s, padicValRat p (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [Finset.prod_insert ha, Finset.sum_insert ha,
      padicValRat.mul (hf a (by simp))]
    · rw [ih]
      intro i hi
      exact hf i (by simp [hi])
    · apply Finset.prod_ne_zero_iff.mpr
      intro i hi
      exact hf i (by simp [hi])

theorem valuation_recurrence {p n : ℕ} [Fact p.Prime] (hn : 0 < n) :
    padicValRat p (c n) = (padicValNat p n : ℤ) -
      (∑ i ∈ Finset.Icc 1 (n - 1), padicValRat p (factor n (n + 1) i)) -
      (∑ i ∈ Finset.Icc 1 (n - 1), padicValRat p (factor n (n - 1) i)) := by
  have hn' : (n : ℚ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hn)
  have hp₁ := ne_of_gt (plus_product_pos (n := n))
  have hp₂ := ne_of_gt (minus_product_pos (n := n))
  rw [recurrence, padicValRat.div (div_ne_zero hn' hp₁) hp₂,
    padicValRat.div hn' hp₁, padicValRat.of_nat]
  congr 1
  · congr 1
    apply valuation_product
    intro i hi
    exact ne_of_gt (factor_pos (by omega))
  · apply valuation_product
    intro i hi
    have hi' := Finset.mem_Icc.mp hi
    exact ne_of_gt (factor_pos (by omega))

theorem c_zero : c 0 = 0 := by
  rw [recurrence]
  norm_num

theorem valuation_factor_zero_of {p n m i : ℕ}
    (ih : ∀ k < n, padicValRat p (c k) = 0) :
    padicValRat p (factor n m i) = 0 := by
  unfold factor
  split_ifs with hlt hdvd
  · exact ih _ hlt
  · simp
  · simp

/-- No prime greater than the index occurs in the canonical rational term. -/
theorem valuation_below_prime {p n : ℕ} [Fact p.Prime] (hn : n < p) :
    padicValRat p (c n) = 0 := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hz : n = 0
    · simp [hz, c_zero]
    have hpos : 0 < n := Nat.pos_of_ne_zero hz
    rw [valuation_recurrence hpos]
    have hv : padicValNat p n = 0 :=
      padicValNat.eq_zero_of_not_dvd (Nat.not_dvd_of_pos_of_lt hpos hn)
    have hz₁ : (∑ i ∈ Finset.Icc 1 (n - 1),
        padicValRat p (factor n (n + 1) i)) = 0 := by
      apply Finset.sum_eq_zero
      intro i hi
      exact valuation_factor_zero_of (fun k hk => ih k hk (lt_trans hk hn))
    have hz₂ : (∑ i ∈ Finset.Icc 1 (n - 1),
        padicValRat p (factor n (n - 1) i)) = 0 := by
      apply Finset.sum_eq_zero
      intro i hi
      exact valuation_factor_zero_of (fun k hk => ih k hk (lt_trans hk hn))
    simp [hv, hz₁, hz₂]

theorem valuation_factor_zero_of_quotient_lt {p n m i : ℕ} [Fact p.Prime]
    (hq : m / (i + 1) < p) : padicValRat p (factor n m i) = 0 := by
  unfold factor
  split_ifs
  · exact valuation_below_prime hq
  · simp
  · simp

/-- Below the first possible child of index `p`, only the numerator contributes. -/
theorem valuation_eq_nat_of_lt_twice {p n : ℕ} [Fact p.Prime]
    (hn : 0 < n) (hbound : n + 1 < 2 * p) :
    padicValRat p (c n) = (padicValNat p n : ℤ) := by
  have hquot : ∀ i ∈ Finset.Icc 1 (n - 1), (n + 1) / (i + 1) < p := by
    intro i hi
    have hi' := Finset.mem_Icc.mp hi
    apply (Nat.div_lt_iff_lt_mul (by omega)).mpr
    apply lt_of_lt_of_le hbound
    simpa [Nat.mul_comm] using Nat.mul_le_mul_left p (show 2 ≤ i + 1 by omega)
  rw [valuation_recurrence hn]
  have hz₁ : (∑ i ∈ Finset.Icc 1 (n - 1),
      padicValRat p (factor n (n + 1) i)) = 0 := by
    apply Finset.sum_eq_zero
    intro i hi
    exact valuation_factor_zero_of_quotient_lt (hquot i hi)
  have hz₂ : (∑ i ∈ Finset.Icc 1 (n - 1),
      padicValRat p (factor n (n - 1) i)) = 0 := by
    apply Finset.sum_eq_zero
    intro i hi
    apply valuation_factor_zero_of_quotient_lt
    exact lt_of_le_of_lt (Nat.div_le_div_right (show n - 1 ≤ n + 1 by omega)) (hquot i hi)
  simp [hz₁, hz₂]

theorem valuation_at_prime {p : ℕ} [Fact p.Prime] :
    padicValRat p (c p) = 1 := by
  have hp : p.Prime := Fact.out
  have hp2 := hp.two_le
  rw [valuation_eq_nat_of_lt_twice hp.pos (by omega), padicValNat_self]
  norm_num

/-- The intervals that can contain a nonzero `p`-adic valuation. -/
def InPrimeSupport (p n : ℕ) : Prop :=
  ∃ a : ℕ, 0 < a ∧ a * (p - 1) < n ∧ n < a * (p + 1)

theorem inPrimeSupport_of_dvd {p n : ℕ} (hp : p.Prime) (hn : 0 < n)
    (hd : p ∣ n) : InPrimeSupport p n := by
  obtain ⟨a, rfl⟩ := hd
  have ha : 0 < a := by nlinarith
  have hp1 : p - 1 + 1 = p := Nat.sub_add_cancel hp.one_le
  refine ⟨a, ha, ?_, ?_⟩ <;> nlinarith

theorem inPrimeSupport_step {p n d q : ℕ} (hq : 2 ≤ q)
    (hstep : n + 1 = q * d ∨ n = q * d + 1)
    (hd : InPrimeSupport p d) : InPrimeSupport p n := by
  obtain ⟨a, ha, hlo, hhi⟩ := hd
  have hlo' := Nat.mul_le_mul_left q (show a * (p - 1) + 1 ≤ d by omega)
  have hhi' := Nat.mul_le_mul_left q (show d + 1 ≤ a * (p + 1) by omega)
  refine ⟨q * a, Nat.mul_pos (by omega) ha, ?_, ?_⟩
  · rcases hstep with hstep | hstep <;> nlinarith
  · rcases hstep with hstep | hstep <;> nlinarith

/-- A nonzero valuation has an integer approximation to a multiple of `p`.
The proof propagates support through the two separate divisor branches. -/
theorem valuation_support {p n : ℕ} [Fact p.Prime]
    (hne : padicValRat p (c n) ≠ 0) : InPrimeSupport p n := by
  classical
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_contra hnot
    have hpos : 0 < n := by
      by_contra hn
      have : n = 0 := by omega
      simp [this, c_zero] at hne
    have hdiv : ¬ p ∣ n := fun hd => hnot (inPrimeSupport_of_dvd Fact.out hpos hd)
    have hv : padicValNat p n = 0 := padicValNat.eq_zero_of_not_dvd hdiv
    have hzero : ∀ m : ℕ, (m = n + 1 ∨ m = n - 1) →
        ∀ i ∈ Finset.Icc 1 (n - 1), padicValRat p (factor n m i) = 0 := by
      intro m hm i hi
      have hi' := Finset.mem_Icc.mp hi
      unfold factor
      split_ifs with hlt hdvd
      · by_contra hchild
        have hs := ih _ hlt hchild
        have hmul : (i + 1) * (m / (i + 1)) = m := Nat.mul_div_cancel' hdvd
        apply hnot
        apply inPrimeSupport_step (q := i + 1) (d := m / (i + 1)) (by omega) _ hs
        rcases hm with hm | hm
        · left
          omega
        · right
          omega
      · simp
      · simp
    have hz₁ : (∑ i ∈ Finset.Icc 1 (n - 1),
        padicValRat p (factor n (n + 1) i)) = 0 :=
      Finset.sum_eq_zero (hzero _ (Or.inl rfl))
    have hz₂ : (∑ i ∈ Finset.Icc 1 (n - 1),
        padicValRat p (factor n (n - 1) i)) = 0 :=
      Finset.sum_eq_zero (hzero _ (Or.inr rfl))
    rw [valuation_recurrence hpos, hv, hz₁, hz₂] at hne
    norm_num at hne

/-- A supported child near `p*h` must have exactly the same coefficient of `p`.
This includes the square boundary; primality rules out a spurious endpoint. -/
theorem support_coefficient_eq {p n d q a h : ℕ} (hp : p.Prime) (hp3 : 3 ≤ p)
    (hq : 2 ≤ q) (ha : 0 < a)
    (hdlo : a * (p - 1) < d) (hdhi : d < a * (p + 1))
    (hstep : n + 1 = q * d ∨ n = q * d + 1)
    (hbound : n + 1 ≤ p ^ 2) (hnear₁ : p * h ≤ n + 1)
    (hnear₂ : n ≤ p * h + 1) : q * a = h := by
  let A := q * a
  have hpm : p - 1 + 1 = p := Nat.sub_add_cancel hp.one_le
  have hscaledlo := Nat.mul_le_mul_left q (show a * (p - 1) + 1 ≤ d by omega)
  have hscaledhi := Nat.mul_le_mul_left q (show d + 1 ≤ a * (p + 1) by omega)
  have hlo : A * (p - 1) < n := by
    dsimp [A]
    rcases hstep with hs | hs <;> nlinarith
  have hhi : n < A * (p + 1) := by
    dsimp [A]
    rcases hstep with hs | hs <;> nlinarith
  have hident : (p + 1) * (p - 1) + 1 = p ^ 2 := by
    have hm := congrArg (fun x : ℕ => (p + 1) * x) hpm
    nlinarith
  have hAle : A ≤ p := by
    by_contra hnot
    have hm := Nat.mul_le_mul_right (p - 1) (show p + 1 ≤ A by omega)
    nlinarith
  change A = h
  by_cases hAp : A = p
  · have hqdiv : q ∣ p := ⟨a, hAp.symm⟩
    have hqp : q = p := (Nat.dvd_prime_two_le hp hq).mp hqdiv
    have ha1 : a = 1 := by
      dsimp [A] at hAp
      rw [hqp] at hAp
      nlinarith [hp.pos]
    have hdp : d = p := by
      simp only [ha1, one_mul] at hdlo hdhi
      omega
    have hnb : n + 1 = p * p := by
      rcases hstep with hs | hs
      · simpa [hqp, hdp] using hs
      · rw [hqp, hdp] at hs
        nlinarith
    rw [hAp]
    apply le_antisymm
    · by_contra hnot
      have hm := Nat.mul_le_mul_left p (show h + 1 ≤ p by omega)
      nlinarith
    · by_contra hnot
      have hm := Nat.mul_le_mul_left p (show p + 1 ≤ h by omega)
      nlinarith
  · have hAlt : A < p := by omega
    have hAm : A * (p - 1) + A = A * p := by
      have hm := congrArg (fun x : ℕ => A * x) hpm
      nlinarith
    by_contra hne
    rcases lt_or_gt_of_ne hne with hh | hh
    · have hm := Nat.mul_le_mul_left p (show A + 1 ≤ h by omega)
      nlinarith
    · have hm := Nat.mul_le_mul_left p (show h + 1 ≤ A by omega)
      nlinarith

theorem not_support_child_of_multiple {p h d q : ℕ} (hp : p.Prime)
    (hp3 : 3 ≤ p) (hq : 2 ≤ q)
    (hstep : p * h + 1 = q * d ∨ p * h = q * d + 1)
    (hbound : p * h + 1 ≤ p ^ 2) : ¬ InPrimeSupport p d := by
  rintro ⟨a, ha, hlo, hhi⟩
  have hc := support_coefficient_eq (h := h) hp hp3 hq ha hlo hhi hstep hbound
    (by omega) (by omega)
  have hpc := congrArg (fun x : ℕ => p * x) hc
  rcases lt_trichotomy d (p * a) with hd | hd | hd
  · have hm := Nat.mul_le_mul_left q (show d + 1 ≤ p * a by omega)
    rcases hstep with hs | hs <;> nlinarith
  · rcases hstep with hs | hs <;> rw [hd] at hs <;> nlinarith
  · have hm := Nat.mul_le_mul_left q (show p * a + 1 ≤ d by omega)
    rcases hstep with hs | hs <;> nlinarith

/-- A multiple `p*h` below `p²` has valuation exactly one in the recurrence. -/
theorem valuation_at_prime_multiple {p h : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hh : 0 < h) (hhp : h < p) :
    padicValRat p (c (p * h)) = 1 := by
  have hp : p.Prime := Fact.out
  have hn : 0 < p * h := Nat.mul_pos hp.pos hh
  have hbound : p * h + 1 ≤ p ^ 2 := by
    have hm := Nat.mul_le_mul_left p (show h + 1 ≤ p by omega)
    nlinarith
  have hzero : ∀ m : ℕ, (m = p * h + 1 ∨ m = p * h - 1) →
      ∀ i ∈ Finset.Icc 1 (p * h - 1),
        padicValRat p (factor (p * h) m i) = 0 := by
    intro m hm i hi
    have hi' := Finset.mem_Icc.mp hi
    unfold factor
    split_ifs with hlt hdvd
    · by_contra hchild
      have hs := valuation_support hchild
      have hmul : (i + 1) * (m / (i + 1)) = m := Nat.mul_div_cancel' hdvd
      apply not_support_child_of_multiple hp hp3 (q := i + 1) (by omega) _ hbound hs
      rcases hm with hm | hm
      · left
        omega
      · right
        omega
    · simp
    · simp
  have hz₁ : (∑ i ∈ Finset.Icc 1 (p * h - 1),
      padicValRat p (factor (p * h) (p * h + 1) i)) = 0 :=
    Finset.sum_eq_zero (hzero _ (Or.inl rfl))
  have hz₂ : (∑ i ∈ Finset.Icc 1 (p * h - 1),
      padicValRat p (factor (p * h) (p * h - 1) i)) = 0 :=
    Finset.sum_eq_zero (hzero _ (Or.inr rfl))
  have hv : padicValNat p (p * h) = 1 := by
    rw [padicValNat.mul hp.ne_zero (Nat.ne_of_gt hh), padicValNat_self,
      padicValNat.eq_zero_of_not_dvd (Nat.not_dvd_of_pos_of_lt hh hhp)]
  rw [valuation_recurrence hn, hz₁, hz₂, hv]
  norm_num

/-- Indices representing divisors of `h` other than 1. -/
def divisorIndices (h : ℕ) : Finset ℕ :=
  (Finset.Icc 1 (h - 1)).filter (fun i => i + 1 ∣ h)

theorem divisorIndices_eq_filter {h n : ℕ} (hh : 0 < h) (hhn : h ≤ n) :
    (Finset.Icc 1 (n - 1)).filter (fun i => i + 1 ∣ h) = divisorIndices h := by
  ext i
  simp only [divisorIndices, Finset.mem_filter, Finset.mem_Icc]
  constructor
  · rintro ⟨⟨hi, hin⟩, hd⟩
    have hle := Nat.le_of_dvd hh hd
    exact ⟨⟨hi, by omega⟩, hd⟩
  · rintro ⟨⟨hi, hih⟩, hd⟩
    exact ⟨⟨hi, by omega⟩, hd⟩

theorem divisorIndices_card_lt {k h : ℕ} (hk : 0 < k) (hkh : k < h)
    (hd : k ∣ h) : (divisorIndices k).card < (divisorIndices h).card := by
  apply Finset.card_lt_card
  refine Finset.ssubset_iff_subset_ne.mpr ⟨?_, ?_⟩
  · intro i hi
    rcases Finset.mem_filter.mp hi with ⟨hi, hid⟩
    have hi' := Finset.mem_Icc.mp hi
    apply Finset.mem_filter.mpr
    exact ⟨Finset.mem_Icc.mpr ⟨hi'.1, by omega⟩, dvd_trans hid hd⟩
  · intro heq
    have hmem : h - 1 ∈ divisorIndices h := by
      apply Finset.mem_filter.mpr
      refine ⟨Finset.mem_Icc.mpr ⟨by omega, le_rfl⟩, ?_⟩
      have hs : h - 1 + 1 = h := by omega
      rw [hs]
    rw [← heq] at hmem
    have hm := (Finset.mem_Icc.mp (Finset.mem_filter.mp hmem).1).2
    omega

theorem divisorIndices_one : divisorIndices 1 = ∅ := by
  simp [divisorIndices]

/-- The two neighboring indices of a multiple of `p`. -/
def Neighbor (p h n : ℕ) : Prop := n + 1 = p * h ∨ n = p * h + 1

theorem neighbor_near {p h n : ℕ} (hn : Neighbor p h n) :
    p * h ≤ n + 1 ∧ n ≤ p * h + 1 := by
  rcases hn with hn | hn <;> omega

theorem neighbor_bounds {p h n : ℕ} (hp3 : 3 ≤ p) (hh : 0 < h)
    (hn : Neighbor p h n) (hbound : n + 1 ≤ p ^ 2) :
    2 ≤ n ∧ h ≤ n ∧ h ≤ p := by
  obtain ⟨hn₁, hn₂⟩ := neighbor_near hn
  have hm₁ := Nat.mul_le_mul_left p (show 1 ≤ h by omega)
  have hm₂ := Nat.mul_le_mul_right h hp3
  refine ⟨by nlinarith, by nlinarith, ?_⟩
  by_contra hnot
  have hm := Nat.mul_le_mul_left p (show p + 1 ≤ h by omega)
  nlinarith

theorem valuation_same_factor {p h n i : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hh : 0 < h) (hn : Neighbor p h n)
    (hbound : n + 1 ≤ p ^ 2) (hi : i ∈ Finset.Icc 1 (n - 1)) :
    padicValRat p (factor n (p * h) i) = if i + 1 ∣ h then 1 else 0 := by
  have hp : p.Prime := Fact.out
  have hi' := Finset.mem_Icc.mp hi
  obtain ⟨hn₁, hn₂⟩ := neighbor_near hn
  obtain ⟨hn2, hhn, hhp⟩ := neighbor_bounds hp3 hh hn hbound
  by_cases hd : i + 1 ∣ h
  · rw [if_pos hd]
    have hd' : i + 1 ∣ p * h := dvd_mul_of_dvd_right hd p
    have hlt : p * h / (i + 1) < n := by
      apply (Nat.div_lt_iff_lt_mul (by omega)).mpr
      have hm := Nat.mul_le_mul_left n (show 2 ≤ i + 1 by omega)
      nlinarith
    rw [factor, if_pos hlt, if_pos hd', Nat.mul_div_assoc p hd]
    apply valuation_at_prime_multiple hp3
    · exact Nat.div_pos (Nat.le_of_dvd hh hd) (by omega)
    · exact lt_of_lt_of_le (Nat.div_lt_self hh (by omega)) hhp
  · rw [if_neg hd]
    unfold factor
    split_ifs with hlt hdvd
    · by_contra hchild
      obtain ⟨a, ha, hlo, hhi⟩ := valuation_support hchild
      have hmul : (i + 1) * (p * h / (i + 1)) = p * h := Nat.mul_div_cancel' hdvd
      have hstep : n + 1 = (i + 1) * (p * h / (i + 1)) ∨
          n = (i + 1) * (p * h / (i + 1)) + 1 := by
        rcases hn with hn | hn
        · exact Or.inl (by omega)
        · exact Or.inr (by omega)
      have hc := support_coefficient_eq (h := h) hp hp3 (by omega) ha hlo hhi
        hstep hbound hn₁ hn₂
      exact hd ⟨a, hc.symm⟩
    · simp
    · simp

theorem valuation_same_sum {p h n : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hh : 0 < h) (hn : Neighbor p h n)
    (hbound : n + 1 ≤ p ^ 2) :
    (∑ i ∈ Finset.Icc 1 (n - 1), padicValRat p (factor n (p * h) i)) =
      ((divisorIndices h).card : ℤ) := by
  calc
    _ = ∑ i ∈ Finset.Icc 1 (n - 1), (if i + 1 ∣ h then (1 : ℤ) else 0) := by
      apply Finset.sum_congr rfl
      intro i hi
      exact valuation_same_factor hp3 hh hn hbound hi
    _ = _ := by
      rw [Finset.sum_boole, divisorIndices_eq_filter hh (neighbor_bounds hp3 hh hn hbound).2.1]

theorem not_dvd_neighbor {p h n : ℕ} (hp2 : 2 ≤ p) (hn : Neighbor p h n) :
    ¬ p ∣ n := by
  rintro ⟨k, hk⟩
  rcases lt_trichotomy k h with hkh | hkh | hkh
  · have hm := Nat.mul_le_mul_left p (show k + 1 ≤ h by omega)
    rcases hn with hn | hn <;> nlinarith
  · rcases hn with hn | hn <;> rw [hkh] at hk <;> omega
  · have hm := Nat.mul_le_mul_left p (show h + 1 ≤ k by omega)
    rcases hn with hn | hn <;> nlinarith

/-- The other neighbor, opposite the branch whose argument is `p*h`. -/
def opposite (p h n : ℕ) : ℕ := if n + 1 = p * h then n - 1 else n + 1

theorem opposite_cases {p h n : ℕ} (hn : Neighbor p h n) :
    (n + 1 = p * h ∧ opposite p h n = n - 1) ∨
      (n = p * h + 1 ∧ opposite p h n = n + 1) := by
  by_cases he : n + 1 = p * h
  · exact Or.inl ⟨he, by simp [opposite, he]⟩
  · exact Or.inr ⟨hn.resolve_left he, by simp [opposite, he]⟩

theorem valuation_neighbor_recurrence {p h n : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hh : 0 < h) (hn : Neighbor p h n)
    (hbound : n + 1 ≤ p ^ 2) :
    padicValRat p (c n) = -((divisorIndices h).card : ℤ) -
      (∑ i ∈ Finset.Icc 1 (n - 1), padicValRat p (factor n (opposite p h n) i)) := by
  have hnpos : 0 < n := by have := (neighbor_bounds hp3 hh hn hbound).1; omega
  have hv : padicValNat p n = 0 :=
    padicValNat.eq_zero_of_not_dvd (not_dvd_neighbor (by omega) hn)
  have hs := valuation_same_sum hp3 hh hn hbound
  rw [valuation_recurrence hnpos, hv]
  rcases opposite_cases hn with ⟨he, ho⟩ | ⟨he, ho⟩
  · rw [← he] at hs
    rw [ho, hs]
    ring
  · have he' : n - 1 = p * h := by omega
    rw [← he'] at hs
    rw [ho, hs]
    ring

/-- A supported child in the opposite branch has multiplier exactly two. -/
theorem opposite_supported_child {p h n d q a : ℕ} (hp : p.Prime) (hp3 : 3 ≤ p)
    (hh : 0 < h) (hn : Neighbor p h n) (hbound : n + 1 ≤ p ^ 2)
    (hq : 2 ≤ q) (ha : 0 < a)
    (hdlo : a * (p - 1) < d) (hdhi : d < a * (p + 1))
    (hmul : q * d = opposite p h n) :
    q = 2 ∧ h = 2 * a ∧ Neighbor p a d := by
  obtain ⟨hn₁, hn₂⟩ := neighbor_near hn
  have hn2 := (neighbor_bounds hp3 hh hn hbound).1
  have hstep : n + 1 = q * d ∨ n = q * d + 1 := by
    rcases opposite_cases hn with ⟨he, ho⟩ | ⟨he, ho⟩
    · exact Or.inr (by omega)
    · exact Or.inl (by omega)
  have hc := support_coefficient_eq (h := h) hp hp3 hq ha hdlo hdhi hstep hbound hn₁ hn₂
  have hpc : q * (p * a) = p * h := by
    have hm := congrArg (fun x : ℕ => p * x) hc
    nlinarith
  rcases opposite_cases hn with ⟨he, ho⟩ | ⟨he, ho⟩
  · have heq : p * h = q * d + 2 := by omega
    have hlt : d < p * a := by
      by_contra hnot
      have hm := Nat.mul_le_mul_left q (show p * a ≤ d by omega)
      nlinarith
    have hm := Nat.mul_le_mul_left q (show d + 1 ≤ p * a by omega)
    have hq2 : q = 2 := by nlinarith
    refine ⟨hq2, by simpa [hq2] using hc.symm, Or.inl ?_⟩
    rw [hq2] at hpc heq
    nlinarith
  · have heq : q * d = p * h + 2 := by omega
    have hlt : p * a < d := by
      by_contra hnot
      have hm := Nat.mul_le_mul_left q (show d ≤ p * a by omega)
      nlinarith
    have hm := Nat.mul_le_mul_left q (show p * a + 1 ≤ d by omega)
    have hq2 : q = 2 := by nlinarith
    refine ⟨hq2, by simpa [hq2] using hc.symm, Or.inr ?_⟩
    rw [hq2] at hpc heq
    nlinarith

theorem valuation_opposite_factor_zero {p h n i : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hh : 0 < h) (hn : Neighbor p h n)
    (hbound : n + 1 ≤ p ^ 2) (hi : i ∈ Finset.Icc 1 (n - 1)) (hi1 : i ≠ 1) :
    padicValRat p (factor n (opposite p h n) i) = 0 := by
  have hi' := Finset.mem_Icc.mp hi
  unfold factor
  split_ifs with hlt hdvd
  · by_contra hchild
    obtain ⟨a, ha, hlo, hhi⟩ := valuation_support hchild
    have hmul : (i + 1) * (opposite p h n / (i + 1)) = opposite p h n :=
      Nat.mul_div_cancel' hdvd
    have hs := opposite_supported_child Fact.out hp3 hh hn hbound (by omega)
      ha hlo hhi hmul
    omega
  · simp
  · simp

theorem valuation_opposite_sum {p h n : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hh : 0 < h) (hn : Neighbor p h n) (hbound : n + 1 ≤ p ^ 2) :
    (∑ i ∈ Finset.Icc 1 (n - 1), padicValRat p (factor n (opposite p h n) i)) =
      padicValRat p (factor n (opposite p h n) 1) := by
  apply Finset.sum_eq_single 1
  · intro i hi hi1
    exact valuation_opposite_factor_zero hp3 hh hn hbound hi hi1
  · intro hnot
    exfalso
    apply hnot
    have hn2 := (neighbor_bounds hp3 hh hn hbound).1
    exact Finset.mem_Icc.mpr ⟨le_rfl, by omega⟩

/-- A nonzero exceptional factor is a smaller neighboring instance. -/
theorem nonzero_opposite_factor {p h n : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hh : 0 < h) (hn : Neighbor p h n) (hbound : n + 1 ≤ p ^ 2)
    (hne : padicValRat p (factor n (opposite p h n) 1) ≠ 0) :
    ∃ a d : ℕ, 0 < a ∧ a < h ∧ a ∣ h ∧ Neighbor p a d ∧ d + 1 ≤ p ^ 2 ∧
      padicValRat p (factor n (opposite p h n) 1) = padicValRat p (c d) := by
  have hg : opposite p h n / (1 + 1) < n := by
    by_contra hnot
    simp [factor, hnot] at hne
  have hd : 1 + 1 ∣ opposite p h n := by
    by_contra hnot
    simp [factor, hg, hnot] at hne
  have he : factor n (opposite p h n) 1 = c (opposite p h n / (1 + 1)) := by
    simp [factor, hg, hd]
  have hchild : padicValRat p (c (opposite p h n / (1 + 1))) ≠ 0 := by
    simpa [he] using hne
  obtain ⟨a, ha, hlo, hhi⟩ := valuation_support hchild
  have hmul : (1 + 1) * (opposite p h n / (1 + 1)) = opposite p h n :=
    Nat.mul_div_cancel' hd
  obtain ⟨hq, hh2, hnd⟩ := opposite_supported_child Fact.out hp3 hh hn hbound
    (by omega) ha hlo hhi hmul
  refine ⟨a, opposite p h n / (1 + 1), ha, by omega, ?_, hnd, by omega, ?_⟩
  · exact ⟨2, by omega⟩
  · rw [he]

theorem divisorIndices_card_pos {h : ℕ} (hh : 2 ≤ h) :
    0 < (divisorIndices h).card := by
  have hc := divisorIndices_card_lt (k := 1) (by omega) (by omega) (one_dvd h)
  simpa [divisorIndices_one] using hc

/-- The divisor-count induction: the negative valuation is bounded by the
number of divisors of `h` other than 1, and is positive once `h >= 2`.
Only the multiplier-two factor can subtract from that count. If it is
nonzero, its smaller index is controlled by induction and has strictly fewer
divisors. No enumeration of divisor paths is needed. -/
theorem neighbor_valuation_bounds {p : ℕ} [Fact p.Prime] (hp3 : 3 ≤ p) :
    ∀ h : ℕ, 0 < h → ∀ n : ℕ, Neighbor p h n → n + 1 ≤ p ^ 2 →
      0 ≤ -padicValRat p (c n) ∧
      -padicValRat p (c n) ≤ ((divisorIndices h).card : ℤ) ∧
      (2 ≤ h → 0 < -padicValRat p (c n)) := by
  intro h
  induction h using Nat.strong_induction_on with
  | h h ih =>
    intro hh n hn hbound
    have hr := valuation_neighbor_recurrence hp3 hh hn hbound
    rw [valuation_opposite_sum hp3 hh hn hbound] at hr
    by_cases hz : padicValRat p (factor n (opposite p h n) 1) = 0
    · rw [hz] at hr
      have hc : (0 : ℤ) ≤ (divisorIndices h).card := by positivity
      refine ⟨by omega, by omega, ?_⟩
      intro hh2
      have hcpos : (0 : ℤ) < (divisorIndices h).card := by
        exact_mod_cast divisorIndices_card_pos hh2
      omega
    · obtain ⟨a, d, ha, hah, had, hnd, hbd, he⟩ :=
        nonzero_opposite_factor hp3 hh hn hbound hz
      have hind := ih a hah ha d hnd hbd
      have hcard : ((divisorIndices a).card : ℤ) < (divisorIndices h).card := by
        exact_mod_cast divisorIndices_card_lt ha hah had
      rw [he] at hr
      refine ⟨by omega, by omega, ?_⟩
      intro hh2
      omega

theorem large_prime_negative_of_three_le {p h n : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hh : 2 ≤ h) (hn : Neighbor p h n) (hbound : n + 1 ≤ p ^ 2) :
    padicValRat p (c n) < 0 := by
  have hv := (neighbor_valuation_bounds hp3 h (by omega) n hn hbound).2.2 hh
  omega

theorem large_prime_obstruction_of_three_le {p h n : ℕ} [Fact p.Prime]
    (hp3 : 3 ≤ p) (hh : 2 ≤ h) (hn : Neighbor p h n) (hbound : n + 1 ≤ p ^ 2) :
    c n ≠ (n : ℚ) := by
  intro heq
  have hv := large_prime_negative_of_three_le hp3 hh hn hbound
  have hzero : padicValRat p (n : ℚ) = 0 := by
    rw [padicValRat.of_nat,
      padicValNat.eq_zero_of_not_dvd (not_dvd_neighbor (by omega) hn)]
    rfl
  rw [heq, hzero] at hv
  omega

private theorem c_one : c 1 = 1 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top]

private theorem c_two : c 2 = 2 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_one]

private theorem c_three : c 3 = (3 : ℚ) / 2 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_one, c_two]

/-- Large-prime obstruction H1, including the boundary `n+1=p²` and `p=2`.
If a neighbor of `n` is `p*h` with prime `p` and `h>=2`, and `n+1<=p²`,
then the canonical rational recurrence cannot equal its index. -/
theorem large_prime_obstruction {p h n : ℕ} [Fact p.Prime]
    (hh : 2 ≤ h) (hn : Neighbor p h n) (hbound : n + 1 ≤ p ^ 2) :
    c n ≠ (n : ℚ) := by
  by_cases hp3 : 3 ≤ p
  · exact large_prime_obstruction_of_three_le hp3 hh hn hbound
  · have hp : p.Prime := Fact.out
    have hp2 : p = 2 := by have := hp.two_le; omega
    have hn3 : n = 3 := by
      rcases hn with hn | hn <;> simp only [hp2] at hn hbound <;> nlinarith
    subst n
    rw [c_three]
    norm_num

theorem composite_quotient_ge_two {p h m : ℕ} (hp : p.Prime) (hm : 1 < m)
    (hcomp : ¬ m.Prime) (heq : m = p * h) : 2 ≤ h := by
  by_contra hnot
  have hh : h = 0 ∨ h = 1 := by omega
  rcases hh with hh | hh
  · simp [hh] at heq
    omega
  · have hmprime : m.Prime := by simpa [heq, hh] using hp
    exact hcomp hmprime

/-- Natural divisibility form of H1. Either composite neighbor supplies the
prime divisor; its square is compared with the larger neighboring integer. -/
theorem large_prime_obstruction_of_composite_neighbor {p n : ℕ}
    (hp : p.Prime) (hn : 2 < n) (hlarge : n + 1 ≤ p ^ 2)
    (hneighbor : (¬ (n - 1).Prime ∧ p ∣ n - 1) ∨
      (¬ (n + 1).Prime ∧ p ∣ n + 1)) : c n ≠ (n : ℚ) := by
  let : Fact p.Prime := ⟨hp⟩
  rcases hneighbor with ⟨hcomp, hdiv⟩ | ⟨hcomp, hdiv⟩
  · obtain ⟨h, heq⟩ := hdiv
    have hh := composite_quotient_ge_two hp (by omega) hcomp heq
    apply large_prime_obstruction hh (Or.inr (by omega)) hlarge
  · obtain ⟨h, heq⟩ := hdiv
    have hh := composite_quotient_ge_two hp (by omega) hcomp heq
    apply large_prime_obstruction hh (Or.inl heq) hlarge

theorem factor_of_prime {n m i : ℕ} (hm : m.Prime) (hi : 1 ≤ i) :
    factor n m i = 1 := by
  unfold factor
  split_ifs with hlt hdvd
  · have he : i + 1 = m := (Nat.dvd_prime_two_le hm (by omega)).mp hdvd
    rw [he, Nat.div_self hm.pos, c_one]
  · rfl
  · rfl

/-- The easy direction of the original conjecture, proved locally from the
canonical recurrence: two prime neighbors make every denominator factor 1. -/
theorem c_eq_index_of_twin_primes {n : ℕ}
    (hminus : (n - 1).Prime) (hplus : (n + 1).Prime) : c n = (n : ℚ) := by
  have hp₁ : (∏ i ∈ Finset.Icc 1 (n - 1), factor n (n + 1) i) = 1 := by
    apply Finset.prod_eq_one
    intro i hi
    exact factor_of_prime hplus (Finset.mem_Icc.mp hi).1
  have hp₂ : (∏ i ∈ Finset.Icc 1 (n - 1), factor n (n - 1) i) = 1 := by
    apply Finset.prod_eq_one
    intro i hi
    exact factor_of_prime hminus (Finset.mem_Icc.mp hi).1
  rw [recurrence, hp₁, hp₂]
  simp

/-- The residual case left by H1. Every prime factor of each composite
neighbor has square strictly less than `n+1`. Prime neighbors impose no
condition here. -/
def SmallCompositeNeighbors (n : ℕ) : Prop :=
  (¬ (n - 1).Prime → ∀ p : ℕ, p.Prime → p ∣ n - 1 → p ^ 2 < n + 1) ∧
  (¬ (n + 1).Prime → ∀ p : ℕ, p.Prime → p ∣ n + 1 → p ^ 2 < n + 1)

theorem smallCompositeNeighbors_of_equality {n : ℕ} (hn : 2 < n)
    (heq : c n = (n : ℚ)) : SmallCompositeNeighbors n := by
  constructor
  · intro hcomp p hp hd
    by_contra hnot
    have hlarge : n + 1 ≤ p ^ 2 := by omega
    exact large_prime_obstruction_of_composite_neighbor hp hn hlarge (Or.inl ⟨hcomp, hd⟩) heq
  · intro hcomp p hp hd
    by_contra hnot
    have hlarge : n + 1 ≤ p ^ 2 := by omega
    exact large_prime_obstruction_of_composite_neighbor hp hn hlarge (Or.inr ⟨hcomp, hd⟩) heq

/-- H2 is the remaining exclusion, not a proved theorem. It addresses only
non-twin indices whose composite neighbors have no H1-sized prime factor. -/
def RemainingH2 : Prop :=
  ∀ n : ℕ, 2 < n → (¬ (n - 1).Prime ∨ ¬ (n + 1).Prime) →
    SmallCompositeNeighbors n → c n ≠ (n : ℚ)

/-- Exact reduction of the original target to H2. This equivalence does not
assume or invoke the repository's unproved `main` declaration. -/
theorem target_iff_remainingH2 :
    (∀ n : ℕ, 2 < n → (c n = (n : ℚ) ↔ (n - 1).Prime ∧ (n + 1).Prime)) ↔
      RemainingH2 := by
  classical
  constructor
  · intro htarget n hn hnot hsmall heq
    have htwin := (htarget n hn).mp heq
    rcases hnot with hnot | hnot
    · exact hnot htwin.1
    · exact hnot htwin.2
  · intro hH2 n hn
    constructor
    · intro heq
      by_contra hnot
      have hnontwin : ¬ (n - 1).Prime ∨ ¬ (n + 1).Prime := not_and_or.mp hnot
      exact hH2 n hn hnontwin (smallCompositeNeighbors_of_equality hn heq) heq
    · intro htwin
      exact c_eq_index_of_twin_primes htwin.1 htwin.2

end ResearchCheckpoint.A277439

#print axioms ResearchCheckpoint.A277439.c_pos
#print axioms ResearchCheckpoint.A277439.valuation_recurrence
#print axioms ResearchCheckpoint.A277439.valuation_below_prime
#print axioms ResearchCheckpoint.A277439.valuation_eq_nat_of_lt_twice
#print axioms ResearchCheckpoint.A277439.valuation_support
#print axioms ResearchCheckpoint.A277439.support_coefficient_eq
#print axioms ResearchCheckpoint.A277439.valuation_at_prime_multiple
#print axioms ResearchCheckpoint.A277439.divisorIndices_card_lt
#print axioms ResearchCheckpoint.A277439.valuation_neighbor_recurrence
#print axioms ResearchCheckpoint.A277439.opposite_supported_child
#print axioms ResearchCheckpoint.A277439.nonzero_opposite_factor
#print axioms ResearchCheckpoint.A277439.neighbor_valuation_bounds
#print axioms ResearchCheckpoint.A277439.large_prime_obstruction
#print axioms ResearchCheckpoint.A277439.large_prime_obstruction_of_composite_neighbor
#print axioms ResearchCheckpoint.A277439.c_eq_index_of_twin_primes
#print axioms ResearchCheckpoint.A277439.target_iff_remainingH2
