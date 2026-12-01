import OMAResearch.A277439.ValuationKernel

/-!
Unrestricted finite coefficient sums for the canonical valuation recurrence.
This file is separate from the frozen lower-strip development.
-/

set_option maxHeartbeats 2000000

namespace ResearchCheckpoint.A277439

open OMA.S_oeis_a277439
open scoped BigOperators

/-- The natural-coordinate version of C(a,n-a*m). -/
def shiftedKernel (m a n : ℕ) : ℤ := E a (n - a * (m - 1))

theorem shiftedKernel_zero_of_le {m a n : ℕ} (h : n ≤ a * (m - 1)) :
    shiftedKernel m a n = 0 := by
  simp [shiftedKernel, Nat.sub_eq_zero_of_le h, E_zero]

theorem shiftedKernel_zero_of_le_index {m a n : ℕ} (hm : 2 ≤ m) (h : n ≤ a) :
    shiftedKernel m a n = 0 := by
  apply shiftedKernel_zero_of_le
  have hs := Nat.mul_le_mul_left a (show 1 ≤ m - 1 by omega)
  simp only [mul_one] at hs
  exact le_trans h hs

def shiftedTerm (m a k q : ℕ) : ℤ :=
  if q ∣ a ∧ q ∣ k then shiftedKernel m (a / q) (k / q) else 0

theorem shifted_term_of_add {m a k u q : ℕ} (hq : 0 < q)
    (hk : k = a * (m - 1) + u) :
    shiftedTerm m a k q = kernelTerm a u q := by
  by_cases hqa : q ∣ a
  · have hb : q ∣ a * (m - 1) := dvd_mul_of_dvd_left hqa _
    by_cases hqu : q ∣ u
    · have hqk : q ∣ k := by rw [hk]; exact dvd_add hb hqu
      have hdiv : k / q = (a / q) * (m - 1) + u / q := by
        apply Nat.eq_of_mul_eq_mul_left hq
        rw [Nat.mul_div_cancel' hqk, mul_add, ← mul_assoc,
          Nat.mul_div_cancel' hqa, Nat.mul_div_cancel' hqu]
        exact hk
      simp [shiftedTerm, hqa, hqk, kernelTerm, hqu, shiftedKernel, hdiv]
    · have hqk : ¬ q ∣ k := by
        intro hh
        have hs : q ∣ k - a * (m - 1) := Nat.dvd_sub hh hb
        rw [hk, Nat.add_sub_cancel_left] at hs
        exact hqu hs
      simp [shiftedTerm, hqa, hqk, kernelTerm, hqu]
  · simp [shiftedTerm, hqa, kernelTerm]

theorem shifted_term_zero_of_below {m a k q : ℕ} (hq : 2 ≤ q)
    (hk : k ≤ a * (m - 1) + 1) :
    shiftedTerm m a k q = 0 := by
  by_cases hd : q ∣ a ∧ q ∣ k
  · rw [shiftedTerm, if_pos hd]
    apply shiftedKernel_zero_of_le
    have hqa := Nat.mul_div_cancel' hd.1
    have hqk := Nat.mul_div_cancel' hd.2
    have hbase : q * ((a / q) * (m - 1)) = a * (m - 1) := by
      rw [← mul_assoc, hqa]
    by_contra hnot
    have hlt : (a / q) * (m - 1) + 1 ≤ k / q := by omega
    have hs := Nat.mul_le_mul_left q hlt
    rw [mul_add, mul_one, hbase, hqk] at hs
    omega
  · simp [shiftedTerm, hd]

/-- The shifted coefficient recurrence has no strip or prime-square bound. -/
theorem shiftedKernel_recurrence {m a n : ℕ} (hm : 2 ≤ m) (ha : 0 < a) :
    shiftedKernel m a n = (if n = a * m then 1 else 0) -
      (∑ q ∈ Finset.Icc 2 a, shiftedTerm m a (n - 1) q) -
      (∑ q ∈ Finset.Icc 2 a, shiftedTerm m a (n + 1) q) := by
  have hbase : a * (m - 1) + a = a * m := by
    calc
      _ = a * (m - 1 + 1) := by ring
      _ = a * m := by rw [Nat.sub_add_cancel (show 1 ≤ m by omega)]
  by_cases ht : 0 < n - a * (m - 1)
  · have hn : a * (m - 1) < n := Nat.sub_pos_iff_lt.mp ht
    have hn' : n = a * (m - 1) + (n - a * (m - 1)) := by omega
    have hsource : a = n - a * (m - 1) ↔ n = a * m := by omega
    rw [shiftedKernel, E_recurrence ha ht]
    simp only [hsource]
    have hminus : (∑ q ∈ Finset.Icc 2 a, kernelTerm a (n - a * (m - 1) - 1) q) =
        ∑ q ∈ Finset.Icc 2 a, shiftedTerm m a (n - 1) q := by
      apply Finset.sum_congr rfl
      intro q hq
      exact (shifted_term_of_add (by have hh := Finset.mem_Icc.mp hq; omega)
        (show n - 1 = a * (m - 1) + (n - a * (m - 1) - 1) by omega)).symm
    have hplus : (∑ q ∈ Finset.Icc 2 a, kernelTerm a (n - a * (m - 1) + 1) q) =
        ∑ q ∈ Finset.Icc 2 a, shiftedTerm m a (n + 1) q := by
      apply Finset.sum_congr rfl
      intro q hq
      exact (shifted_term_of_add (by have hh := Finset.mem_Icc.mp hq; omega)
        (show n + 1 = a * (m - 1) + (n - a * (m - 1) + 1) by omega)).symm
    rw [hminus, hplus]
  · have hn : n ≤ a * (m - 1) := by omega
    rw [shiftedKernel_zero_of_le hn, if_neg (show n ≠ a * m by omega)]
    have hzero : ∀ k, k ≤ a * (m - 1) + 1 →
        (∑ q ∈ Finset.Icc 2 a, shiftedTerm m a k q) = 0 := by
      intro k hk
      apply Finset.sum_eq_zero
      intro q hq
      exact shifted_term_zero_of_below (Finset.mem_Icc.mp hq).1 hk
    rw [hzero (n - 1) (by omega), hzero (n + 1) (by omega)]
    simp

/-- All aliases for one source modulus, with a uniform finite bound. -/
def aliasValue (m n : ℕ) : ℤ :=
  ∑ a ∈ Finset.Icc 1 n, shiftedKernel m a n

theorem aliasValue_zero_of_lt {m n : ℕ} (hm : n < m) : aliasValue m n = 0 := by
  apply Finset.sum_eq_zero
  intro a ha
  apply shiftedKernel_zero_of_le
  have ha' := (Finset.mem_Icc.mp ha).1
  have hs := Nat.mul_le_mul_right (m - 1) ha'
  simp only [one_mul] at hs
  omega

theorem shifted_sum_extend {m a k N : ℕ} (ha : 0 < a) (haN : a ≤ N) :
    (∑ q ∈ Finset.Icc 2 a, shiftedTerm m a k q) =
      ∑ q ∈ Finset.Icc 2 N, shiftedTerm m a k q := by
  apply Finset.sum_subset
  · intro q hq
    have hh := Finset.mem_Icc.mp hq
    exact Finset.mem_Icc.mpr ⟨hh.1, le_trans hh.2 haN⟩
  · intro q hq hnot
    have hqa : a < q := by
      have hh := Finset.mem_Icc.mp hq
      by_contra hn
      exact hnot (Finset.mem_Icc.mpr ⟨hh.1, by omega⟩)
    have hd : ¬ q ∣ a := Nat.not_dvd_of_pos_of_lt ha hqa
    simp [shiftedTerm, hd]

/-- Reindexing all nonzero weights by a=q*b, including the n+1 boundary. -/
theorem shifted_sum_reindex {m N k q : ℕ} (hm : 2 ≤ m) (hq : 2 ≤ q)
    (hk : k ≤ N + 1) :
    (∑ a ∈ Finset.Icc 1 N, shiftedTerm m a k q) =
      if q ∣ k then aliasValue m (k / q) else 0 := by
  by_cases hqk : q ∣ k
  · rw [if_pos hqk]
    unfold aliasValue
    have hqpos : 0 < q := by omega
    have getdiv : ∀ a, shiftedTerm m a k q ≠ 0 → q ∣ a := by
      intro a hne
      by_contra hh
      simp [shiftedTerm, hh] at hne
    refine Finset.sum_bij_ne_zero (fun a _ _ => a / q) ?_ ?_ ?_ ?_
    · intro a ha hne
      have ha' := Finset.mem_Icc.mp ha
      have hqa := getdiv a hne
      have hpos : 0 < a / q :=
        Nat.div_pos (Nat.le_of_dvd (by omega) hqa) hqpos
      have hv : shiftedKernel m (a / q) (k / q) ≠ 0 := by
        simpa [shiftedTerm, hqa, hqk] using hne
      have hlt : a / q < k / q := by
        by_contra hn
        exact hv (shiftedKernel_zero_of_le_index hm (by omega))
      exact Finset.mem_Icc.mpr ⟨by omega, by omega⟩
    · intro a₁ ha₁ hne₁ a₂ ha₂ hne₂ he
      have h₁ := Nat.mul_div_cancel' (getdiv a₁ hne₁)
      have h₂ := Nat.mul_div_cancel' (getdiv a₂ hne₂)
      rw [he] at h₁
      omega
    · intro b hb hne
      have hb' := Finset.mem_Icc.mp hb
      have hlt : b < k / q := by
        by_contra hn
        exact hne (shiftedKernel_zero_of_le_index hm (by omega))
      have hscaled := Nat.mul_le_mul_left q (show b + 1 ≤ k / q by omega)
      rw [mul_add, mul_one, Nat.mul_div_cancel' hqk] at hscaled
      have ha : q * b ∈ Finset.Icc 1 N :=
        Finset.mem_Icc.mpr ⟨by nlinarith, by omega⟩
      have hval : shiftedTerm m (q * b) k q = shiftedKernel m b (k / q) := by
        simp [shiftedTerm, hqk, Nat.mul_div_cancel_left _ hqpos]
      refine ⟨q * b, ha, ?_, ?_⟩
      · rw [hval]
        exact hne
      · exact Nat.mul_div_cancel_left _ hqpos
    · intro a ha hne
      simp [shiftedTerm, getdiv a hne, hqk]
  · simp [shiftedTerm, hqk]

def divisorSum (f : ℕ → ℤ) (n k : ℕ) : ℤ :=
  ∑ q ∈ Finset.Icc 2 n, if q ∣ k then f (k / q) else 0

theorem shifted_double_sum {m n k : ℕ} (hm : 2 ≤ m) (hk : k ≤ n + 1) :
    (∑ a ∈ Finset.Icc 1 n, ∑ q ∈ Finset.Icc 2 a, shiftedTerm m a k q) =
      divisorSum (aliasValue m) n k := by
  calc
    _ = ∑ a ∈ Finset.Icc 1 n, ∑ q ∈ Finset.Icc 2 n, shiftedTerm m a k q := by
      apply Finset.sum_congr rfl
      intro a ha
      have ha' := Finset.mem_Icc.mp ha
      exact shifted_sum_extend (by omega) ha'.2
    _ = ∑ q ∈ Finset.Icc 2 n, ∑ a ∈ Finset.Icc 1 n, shiftedTerm m a k q :=
      Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro q hq
      exact shifted_sum_reindex hm (Finset.mem_Icc.mp hq).1 hk

theorem alias_source_sum {m n : ℕ} (hm : 2 ≤ m) (hn : 0 < n) :
    (∑ a ∈ Finset.Icc 1 n, if n = a * m then (1 : ℤ) else 0) =
      if m ∣ n then 1 else 0 := by
  by_cases hd : m ∣ n
  · rw [if_pos hd]
    have hmp : 0 < m := by omega
    have hpos : 0 < n / m := Nat.div_pos (Nat.le_of_dvd hn hd) hmp
    have hmem : n / m ∈ Finset.Icc 1 n :=
      Finset.mem_Icc.mpr ⟨by omega, Nat.div_le_self _ _⟩
    have heq : ∀ a : ℕ, n = a * m ↔ a = n / m := by
      intro a
      constructor
      · intro he
        symm
        rw [he, Nat.mul_comm a m, Nat.mul_div_cancel_left _ hmp]
      · intro he
        rw [he, Nat.div_mul_cancel hd]
    simp_rw [heq]
    simp [hmem]
  · rw [if_neg hd]
    apply Finset.sum_eq_zero
    intro a ha
    have he : n ≠ a * m := by
      intro hh
      exact hd ⟨a, by simpa [Nat.mul_comm] using hh⟩
    simp [he]

/-- All overlapping aliases for one modulus obey the full divisor recurrence. -/
theorem aliasValue_recurrence {m n : ℕ} (hm : 2 ≤ m) (hn : 0 < n) :
    aliasValue m n = (if m ∣ n then 1 else 0) -
      divisorSum (aliasValue m) n (n - 1) -
      divisorSum (aliasValue m) n (n + 1) := by
  calc
    _ = ∑ a ∈ Finset.Icc 1 n,
        ((if n = a * m then (1 : ℤ) else 0) -
          (∑ q ∈ Finset.Icc 2 a, shiftedTerm m a (n - 1) q) -
          (∑ q ∈ Finset.Icc 2 a, shiftedTerm m a (n + 1) q)) := by
      apply Finset.sum_congr rfl
      intro a ha
      exact shiftedKernel_recurrence hm (by have hh := Finset.mem_Icc.mp ha; omega)
    _ = _ := by
      rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, alias_source_sum hm hn,
        shifted_double_sum hm (show n - 1 ≤ n + 1 by omega),
        shifted_double_sum hm (show n + 1 ≤ n + 1 by omega)]

theorem prime_power_source_expansion {p k N : ℕ}
    (hp : p.Prime) (hk : 0 < k) (hkN : k ≤ N) :
    (padicValNat p k : ℤ) =
      ∑ r ∈ Finset.Icc 1 N, if p ^ r ∣ k then (1 : ℤ) else 0 := by
  have hbound : padicValNat p k ≤ N :=
    le_trans (le_trans (padicValNat_le_nat_log k) (Nat.log_le_self p k)) hkN
  have hfilter :
      {r ∈ Finset.Icc 1 N | p ^ r ∣ k} = Finset.Icc 1 (padicValNat p k) := by
    ext r
    simp only [Finset.mem_filter, Finset.mem_Icc]
    rw [Nat.pow_dvd_iff_le_padicValNat hp.ne_one (Nat.ne_of_gt hk)]
    omega
  rw [Finset.sum_boole, hfilter, Nat.card_Icc]
  simp

def primeAlias (p N n : ℕ) : ℤ :=
  ∑ r ∈ Finset.Icc 1 N, aliasValue (p ^ r) n

theorem divisorSum_sum {ι : Type*} (s : Finset ι) (f : ι → ℕ → ℤ) (n k : ℕ) :
    (∑ r ∈ s, divisorSum (f r) n k) =
      divisorSum (fun d => ∑ r ∈ s, f r d) n k := by
  unfold divisorSum
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro q hq
  by_cases hd : q ∣ k <;> simp [hd]

theorem prime_power_two_le {p r : ℕ} (hp : p.Prime) (hr : 0 < r) : 2 ≤ p ^ r := by
  have hh := Nat.one_lt_pow (Nat.ne_of_gt hr) hp.one_lt
  omega

theorem primeAlias_recurrence {p N n : ℕ} (hp : p.Prime)
    (hn : 0 < n) (hnN : n ≤ N) :
    primeAlias p N n = (padicValNat p n : ℤ) -
      divisorSum (primeAlias p N) n (n - 1) -
      divisorSum (primeAlias p N) n (n + 1) := by
  unfold primeAlias
  calc
    _ = ∑ r ∈ Finset.Icc 1 N,
        ((if p ^ r ∣ n then (1 : ℤ) else 0) -
          divisorSum (aliasValue (p ^ r)) n (n - 1) -
          divisorSum (aliasValue (p ^ r)) n (n + 1)) := by
      apply Finset.sum_congr rfl
      intro r hr
      exact aliasValue_recurrence
        (prime_power_two_le hp (by have hh := Finset.mem_Icc.mp hr; omega)) hn
    _ = _ := by
      rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib,
        ← prime_power_source_expansion hp hn hnN, divisorSum_sum, divisorSum_sum]

theorem valuation_divisor_recurrence {p n : ℕ} [Fact p.Prime] (hn : 2 ≤ n) :
    padicValRat p (c n) = (padicValNat p n : ℤ) -
      divisorSum (fun d => padicValRat p (c d)) n (n - 1) -
      divisorSum (fun d => padicValRat p (c d)) n (n + 1) := by
  rw [valuation_recurrence_q (by omega)]
  have hs : ∀ k, k ≤ n + 1 →
      (∑ q ∈ Finset.Icc 2 n, padicValRat p (qFactor n k q)) =
        divisorSum (fun d => padicValRat p (c d)) n k := by
    intro k hk
    apply Finset.sum_congr rfl
    intro q hq
    have hg := quotient_guard hn hk (Finset.mem_Icc.mp hq).1
    rw [qFactor, if_pos hg]
    by_cases hd : q ∣ k <;> simp [hd]
  rw [hs (n + 1) (by omega), hs (n - 1) (by omega)]
  ring

theorem divisorSum_congr_below {f g : ℕ → ℤ} {n k : ℕ}
    (hn : 2 ≤ n) (hk : 0 < k) (hkn : k ≤ n + 1)
    (he : ∀ d, 0 < d → d < n → f d = g d) :
    divisorSum f n k = divisorSum g n k := by
  apply Finset.sum_congr rfl
  intro q hq
  have hq' := (Finset.mem_Icc.mp hq).1
  by_cases hd : q ∣ k
  · simp only [if_pos hd]
    apply he
    · exact Nat.div_pos (Nat.le_of_dvd hk hd) (by omega)
    · exact quotient_guard hn hkn hq'
  · simp [hd]

/-- Global prime-power superposition, before restricting each alias band. -/
theorem valuation_eq_primeAlias {p N n : ℕ} [Fact p.Prime]
    (hn : 0 < n) (hnN : n ≤ N) :
    padicValRat p (c n) = primeAlias p N n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    have hp : p.Prime := Fact.out
    by_cases hone : n = 1
    · subst n
      rw [valuation_below_prime hp.one_lt]
      symm
      apply Finset.sum_eq_zero
      intro r hr
      apply aliasValue_zero_of_lt
      have hh := prime_power_two_le hp (show 0 < r by have hrr := Finset.mem_Icc.mp hr; omega)
      omega
    · have hn2 : 2 ≤ n := by omega
      rw [valuation_divisor_recurrence hn2, primeAlias_recurrence hp hn hnN]
      have he : ∀ d, 0 < d → d < n →
          padicValRat p (c d) = primeAlias p N d := by
        intro d hd hdn
        exact ih d hdn hd (by omega)
      rw [divisorSum_congr_below hn2 (show 0 < n - 1 by omega)
        (show n - 1 ≤ n + 1 by omega) he,
        divisorSum_congr_below hn2 (show 0 < n + 1 by omega)
        (show n + 1 ≤ n + 1 by omega) he]

/-- The other endpoint of the universal kernel's finite support. -/
theorem E_zero_of_ge_two_mul : ∀ a : ℕ, 0 < a → ∀ t : ℕ, 2 * a ≤ t → E a t = 0 := by
  intro a
  induction a using Nat.strong_induction_on with
  | h a ih =>
    intro ha t ht
    rw [E_recurrence ha (by omega), if_neg (show a ≠ t by omega)]
    have hs : ∀ u : ℕ, 2 * a ≤ u + 1 →
        (∑ q ∈ Finset.Icc 2 a, kernelTerm a u q) = 0 := by
      intro u hu
      apply Finset.sum_eq_zero
      intro q hq
      have hq' := (Finset.mem_Icc.mp hq).1
      by_cases hd : q ∣ a ∧ q ∣ u
      · rw [kernelTerm, if_pos hd]
        apply ih (a / q) (Nat.div_lt_self ha (by omega))
          (Nat.div_pos (Nat.le_of_dvd ha hd.1) (by omega))
        have hqa := Nat.mul_div_cancel' hd.1
        have hqu := Nat.mul_div_cancel' hd.2
        have hscale : q * (2 * (a / q)) = 2 * a := by
          calc
            _ = 2 * (q * (a / q)) := by ring
            _ = 2 * a := by rw [hqa]
        by_contra hn
        have hb : u / q + 1 ≤ 2 * (a / q) := by omega
        have hh := Nat.mul_le_mul_left q hb
        rw [mul_add, mul_one, hscale, hqu] at hh
        omega
      · simp [kernelTerm, hd]
    rw [hs (t - 1) (by omega), hs (t + 1) (by omega)]
    simp

theorem shiftedKernel_zero_of_ge {m a n : ℕ} (hm : 2 ≤ m) (ha : 0 < a)
    (hn : a * (m + 1) ≤ n) : shiftedKernel m a n = 0 := by
  have hbase : a * (m - 1) + 2 * a = a * (m + 1) := by
    calc
      _ = a * (m - 1 + 2) := by ring
      _ = a * (m + 1) := by rw [show m - 1 + 2 = m + 1 by omega]
  exact E_zero_of_ge_two_mul a ha _ (by omega)

/-- The centered extension C(a,b)=E(a,a+b), with zero for a+b<=0. -/
def globalKernel (a : ℕ) (b : ℤ) : ℤ := E a (Int.toNat ((a : ℤ) + b))

theorem globalKernel_eq_shifted {m a n : ℕ} (hm : 2 ≤ m) :
    globalKernel a ((n : ℤ) - (a : ℤ) * (m : ℤ)) = shiftedKernel m a n := by
  have hmcast : ((m - 1 : ℕ) : ℤ) = (m : ℤ) - 1 := by omega
  have he : (a : ℤ) + ((n : ℤ) - (a : ℤ) * (m : ℤ)) =
      (n : ℤ) - ((a * (m - 1) : ℕ) : ℤ) := by
    push_cast
    rw [hmcast]
    ring
  unfold globalKernel shiftedKernel
  congr 1
  rw [he]
  omega

theorem aliasValue_eq_band {m n : ℕ} (hm : 2 ≤ m) :
    aliasValue m n =
      ∑ a ∈ (Finset.Icc 1 n).filter (fun a => a * (m - 1) < n ∧ n < a * (m + 1)),
        globalKernel a ((n : ℤ) - (a : ℤ) * (m : ℤ)) := by
  calc
    _ = ∑ a ∈ (Finset.Icc 1 n).filter
        (fun a => a * (m - 1) < n ∧ n < a * (m + 1)), shiftedKernel m a n := by
      symm
      apply Finset.sum_subset (Finset.filter_subset _ _)
      intro a ha hnot
      have ha' : 0 < a := by have hh := Finset.mem_Icc.mp ha; omega
      have hband : ¬ (a * (m - 1) < n ∧ n < a * (m + 1)) := by
        intro hh
        exact hnot (Finset.mem_filter.mpr ⟨ha, hh⟩)
      by_cases hlo : a * (m - 1) < n
      · exact shiftedKernel_zero_of_ge hm ha' (by omega)
      · exact shiftedKernel_zero_of_le (by omega)
    _ = _ := by
      apply Finset.sum_congr rfl
      intro a ha
      exact (globalKernel_eq_shifted hm).symm

/-- The unrestricted global prime-valuation alias identity. All bands and all
prime-power sources are retained, so overlapping aliases are allowed. -/
theorem valuation_global_alias {p n : ℕ} [Fact p.Prime] (hn : 0 < n) :
    padicValRat p (c n) =
      ∑ r ∈ (Finset.Icc 1 n).filter (fun r => p ^ r ≤ n),
        ∑ a ∈ (Finset.Icc 1 n).filter
            (fun a => a * (p ^ r - 1) < n ∧ n < a * (p ^ r + 1)),
          globalKernel a ((n : ℤ) - (a : ℤ) * ((p ^ r : ℕ) : ℤ)) := by
  have hp : p.Prime := Fact.out
  rw [valuation_eq_primeAlias hn (le_refl n)]
  calc
    _ = ∑ r ∈ (Finset.Icc 1 n).filter (fun r => p ^ r ≤ n), aliasValue (p ^ r) n := by
      symm
      apply Finset.sum_subset (Finset.filter_subset _ _)
      intro r hr hnot
      apply aliasValue_zero_of_lt
      by_contra hh
      exact hnot (Finset.mem_filter.mpr ⟨hr, by omega⟩)
    _ = _ := by
      apply Finset.sum_congr rfl
      intro r hr
      have hr' := Finset.mem_Icc.mp (Finset.mem_filter.mp hr).1
      exact aliasValue_eq_band (prime_power_two_le hp (by omega))

end ResearchCheckpoint.A277439

#print axioms ResearchCheckpoint.A277439.shiftedKernel_recurrence
#print axioms ResearchCheckpoint.A277439.shifted_sum_reindex
#print axioms ResearchCheckpoint.A277439.prime_power_source_expansion
#print axioms ResearchCheckpoint.A277439.aliasValue_recurrence
#print axioms ResearchCheckpoint.A277439.valuation_eq_primeAlias
#print axioms ResearchCheckpoint.A277439.valuation_global_alias
