import OMAResearch.A277439.GlobalValuation

/-!
Finite valuation certificates whose sums are bounded by the actual support
interval, rather than by the original (possibly enormous) index.
-/

set_option maxHeartbeats 2000000

namespace ResearchCheckpoint.A277439

open OMA.S_oeis_a277439
open scoped BigOperators

/-- Below p², only the first prime-power source can contribute. -/
theorem valuation_eq_aliasValue_of_lt_square {p n : ℕ} [Fact p.Prime]
    (hn : 0 < n) (hsq : n < p ^ 2) :
    padicValRat p (c n) = aliasValue p n := by
  have hp : p.Prime := Fact.out
  rw [valuation_eq_primeAlias hn (le_refl n)]
  calc
    _ = aliasValue (p ^ 1) n := by
      apply Finset.sum_eq_single 1
      · intro r hr hrne
        apply aliasValue_zero_of_lt
        have hr' := Finset.mem_Icc.mp hr
        have hr2 : 2 ≤ r := by omega
        exact lt_of_lt_of_le hsq (pow_le_pow_right₀ hp.one_le hr2)
      · intro hnot
        exact False.elim (hnot (Finset.mem_Icc.mpr ⟨le_refl 1, by omega⟩))
    _ = _ := by simp

/-- The strict lower support endpoint gives the exact finite upper bound. -/
theorem aliasValue_eq_truncated {m n : ℕ} (hm : 2 ≤ m) (hn : 0 < n) :
    aliasValue m n =
      ∑ a ∈ Finset.Icc 1 ((n - 1) / (m - 1)), shiftedKernel m a n := by
  have hm1 : 0 < m - 1 := by omega
  unfold aliasValue
  symm
  apply Finset.sum_subset
  · intro a ha
    have ha' := Finset.mem_Icc.mp ha
    exact Finset.mem_Icc.mpr ⟨ha'.1,
      le_trans ha'.2 (le_trans (Nat.div_le_self _ _) (Nat.sub_le _ _))⟩
  · intro a ha hnot
    have ha' := Finset.mem_Icc.mp ha
    apply shiftedKernel_zero_of_le
    have hmul : ¬ a * (m - 1) ≤ n - 1 := by
      intro hh
      exact hnot (Finset.mem_Icc.mpr ⟨ha'.1, (Nat.le_div_iff_mul_le hm1).mpr hh⟩)
    omega

/-- The requested bounded certificate: at most floor((n-1)/(p-1)) coefficients. -/
theorem valuation_truncated_of_lt_square {p n : ℕ} [Fact p.Prime]
    (hn : 0 < n) (hsq : n < p ^ 2) :
    padicValRat p (c n) =
      ∑ a ∈ Finset.Icc 1 ((n - 1) / (p - 1)),
        globalKernel a ((n : ℤ) - (a : ℤ) * (p : ℤ)) := by
  have hp : p.Prime := Fact.out
  rw [valuation_eq_aliasValue_of_lt_square hn hsq, aliasValue_eq_truncated hp.two_le hn]
  apply Finset.sum_congr rfl
  intro a ha
  exact (globalKernel_eq_shifted hp.two_le).symm

/-- Both support endpoints give a potentially tiny interval of coefficients. -/
theorem aliasValue_eq_support_interval {m n : ℕ} (hm : 2 ≤ m) (hn : 0 < n) :
    aliasValue m n =
      ∑ a ∈ Finset.Icc (n / (m + 1) + 1) ((n - 1) / (m - 1)),
        shiftedKernel m a n := by
  rw [aliasValue_eq_truncated hm hn]
  symm
  apply Finset.sum_subset
  · intro a ha
    have ha' := Finset.mem_Icc.mp ha
    exact Finset.mem_Icc.mpr
      ⟨le_trans (Nat.succ_le_succ (Nat.zero_le _)) ha'.1, ha'.2⟩
  · intro a ha hnot
    have ha' := Finset.mem_Icc.mp ha
    have hlo : a ≤ n / (m + 1) := by
      by_contra hh
      exact hnot (Finset.mem_Icc.mpr ⟨by omega, ha'.2⟩)
    apply shiftedKernel_zero_of_ge hm (by omega)
    exact (Nat.le_div_iff_mul_le (by omega : 0 < m + 1)).mp hlo

/-- Exact valuation from the full support interval, allowing multiple aliases. -/
theorem valuation_support_interval_of_lt_square {p n : ℕ} [Fact p.Prime]
    (hn : 0 < n) (hsq : n < p ^ 2) :
    padicValRat p (c n) =
      ∑ a ∈ Finset.Icc (n / (p + 1) + 1) ((n - 1) / (p - 1)),
        globalKernel a ((n : ℤ) - (a : ℤ) * (p : ℤ)) := by
  have hp : p.Prime := Fact.out
  rw [valuation_eq_aliasValue_of_lt_square hn hsq, aliasValue_eq_support_interval hp.two_le hn]
  apply Finset.sum_congr rfl
  intro a ha
  exact (globalKernel_eq_shifted hp.two_le).symm

/-- A singleton interval is a compact exact valuation certificate. -/
theorem valuation_eq_kernel_of_singleton {p n a : ℕ} [Fact p.Prime]
    (hn : 0 < n) (hsq : n < p ^ 2)
    (hlo : n / (p + 1) + 1 = a) (hhi : (n - 1) / (p - 1) = a) :
    padicValRat p (c n) = globalKernel a ((n : ℤ) - (a : ℤ) * (p : ℤ)) := by
  rw [valuation_support_interval_of_lt_square hn hsq, hlo, hhi]
  simp

/-- Only divisors of gcd(a,u) can contribute to a kernel child sum. -/
theorem kernel_sum_eq_gcd_sum {a u : ℕ} (ha : 0 < a) :
    (∑ q ∈ Finset.Icc 2 a, kernelTerm a u q) =
      ∑ q ∈ Finset.Icc 2 (Nat.gcd a u), kernelTerm a u q := by
  have hgpos : 0 < Nat.gcd a u := Nat.gcd_pos_of_pos_left u ha
  have hgle : Nat.gcd a u ≤ a := Nat.le_of_dvd ha (Nat.gcd_dvd_left a u)
  symm
  apply Finset.sum_subset
  · intro q hq
    have hq' := Finset.mem_Icc.mp hq
    exact Finset.mem_Icc.mpr ⟨hq'.1, le_trans hq'.2 hgle⟩
  · intro q hq hnot
    by_cases hd : q ∣ a ∧ q ∣ u
    · have hqg : q ∣ Nat.gcd a u := Nat.dvd_gcd hd.1 hd.2
      exact False.elim (hnot (Finset.mem_Icc.mpr
        ⟨(Finset.mem_Icc.mp hq).1, Nat.le_of_dvd hgpos hqg⟩))
    · simp [kernelTerm, hd]

theorem kernel_sum_zero_of_gcd_one {a u : ℕ} (ha : 0 < a)
    (hg : Nat.gcd a u = 1) :
    (∑ q ∈ Finset.Icc 2 a, kernelTerm a u q) = 0 := by
  rw [kernel_sum_eq_gcd_sum ha, hg]
  simp

/-- A prime gcd leaves one child, with a proof rather than a quotient scan. -/
theorem kernel_sum_eq_of_gcd_prime {a u r : ℕ} (ha : 0 < a)
    (hr : r.Prime) (hg : Nat.gcd a u = r) :
    (∑ q ∈ Finset.Icc 2 a, kernelTerm a u q) = E (a / r) (u / r) := by
  have hra : r ∣ a := by rw [← hg]; exact Nat.gcd_dvd_left a u
  have hru : r ∣ u := by rw [← hg]; exact Nat.gcd_dvd_right a u
  have hrmem : r ∈ Finset.Icc 2 a :=
    Finset.mem_Icc.mpr ⟨hr.two_le, Nat.le_of_dvd ha hra⟩
  calc
    _ = kernelTerm a u r := by
      apply Finset.sum_eq_single r
      · intro q hq hqr
        by_cases hd : q ∣ a ∧ q ∣ u
        · have hqg : q ∣ r := by rw [← hg]; exact Nat.dvd_gcd hd.1 hd.2
          rcases hr.eq_one_or_self_of_dvd q hqg with hq1 | hqr'
          · have hh := (Finset.mem_Icc.mp hq).1
            omega
          · exact False.elim (hqr hqr')
        · simp [kernelTerm, hd]
      · intro hnot
        exact False.elim (hnot hrmem)
    _ = _ := by simp [kernelTerm, hra, hru]

/-- This form evaluates with gcd-sized, rather than a-sized, sums. -/
theorem E_recurrence_gcd {a t : ℕ} (ha : 0 < a) (ht : 0 < t) :
    E a t = (if a = t then 1 else 0) -
      (∑ q ∈ Finset.Icc 2 (Nat.gcd a (t - 1)), kernelTerm a (t - 1) q) -
      (∑ q ∈ Finset.Icc 2 (Nat.gcd a (t + 1)), kernelTerm a (t + 1) q) := by
  rw [E_recurrence ha ht, kernel_sum_eq_gcd_sum ha, kernel_sum_eq_gcd_sum ha]

theorem E_one_one : E 1 1 = 1 := by
  rw [E_recurrence (by decide) (by decide)]
  norm_num

theorem E_three_two : E 3 2 = -1 := by
  rw [E_recurrence (by decide) (by decide),
    kernel_sum_zero_of_gcd_one (a := 3) (u := 1) (by decide) (by decide),
    kernel_sum_eq_of_gcd_prime (a := 3) (u := 3) (r := 3)
      (by decide) (by norm_num) (by decide)]
  norm_num [E_one_one]

theorem E_seven_five : E 7 5 = 0 := by
  rw [E_recurrence (by decide) (by decide),
    kernel_sum_zero_of_gcd_one (a := 7) (u := 4) (by decide) (by decide),
    kernel_sum_zero_of_gcd_one (a := 7) (u := 6) (by decide) (by decide)]
  norm_num

theorem E_twenty_one_fourteen : E 21 14 = 0 := by
  rw [E_recurrence (by decide) (by decide),
    kernel_sum_zero_of_gcd_one (a := 21) (u := 13) (by decide) (by decide),
    kernel_sum_eq_of_gcd_prime (a := 21) (u := 15) (r := 3)
      (by decide) (by norm_num) (by decide)]
  norm_num [E_seven_five]

theorem E_147_99 : E 147 99 = 1 := by
  rw [E_recurrence (by decide) (by decide),
    kernel_sum_zero_of_gcd_one (a := 147) (u := 100) (by decide) (by decide),
    kernel_sum_eq_gcd_sum (a := 147) (u := 98) (by decide)]
  norm_num [Finset.sum_Icc_succ_top, kernelTerm, E_twenty_one_fourteen, E_three_two]

theorem E_487_486 : E 487 486 = -1 := by
  rw [E_recurrence (by decide) (by decide),
    kernel_sum_zero_of_gcd_one (a := 487) (u := 485) (by decide) (by decide),
    kernel_sum_eq_of_gcd_prime (a := 487) (u := 487) (r := 487)
      (by decide) (by norm_num) (by decide)]
  norm_num [E_one_one]

theorem E_111523_111293 : E 111523 111293 = 1 := by
  rw [E_recurrence (by decide) (by decide),
    kernel_sum_zero_of_gcd_one (a := 111523) (u := 111292) (by decide) (by decide),
    kernel_sum_eq_of_gcd_prime (a := 111523) (u := 111294) (r := 229)
      (by decide) (by norm_num) (by decide)]
  norm_num [E_487_486]

/-- A singleton coefficient certificate rules out a fixed point whenever its
valuation differs from the valuation of the integer index. -/
theorem nonfixed_of_kernel_certificate {p n a : ℕ} [Fact p.Prime]
    (hn : 0 < n) (hsq : n < p ^ 2)
    (hlo : n / (p + 1) + 1 = a) (hhi : (n - 1) / (p - 1) = a)
    (hv : globalKernel a ((n : ℤ) - (a : ℤ) * (p : ℤ)) ≠ (padicValNat p n : ℤ)) :
    c n ≠ (n : ℚ) := by
  intro he
  apply hv
  rw [← valuation_eq_kernel_of_singleton hn hsq hlo hhi, he, padicValRat.of_nat]

/- Lucas certificates: complete factorizations of p-1 and proved modular powers.
No primality oracle or native_decide is used. -/
theorem prime_40572470558401 : Nat.Prime 40572470558401 := by
  apply lucas_primality 40572470558401 (7 : ZMod 40572470558401)
  · reduce_mod_char
  · intro q hq hdiv
    have h2 : Nat.Prime 2 := by norm_num
    have h3 : Nat.Prime 3 := by norm_num
    have h5 : Nat.Prime 5 := by norm_num
    have h11 : Nat.Prime 11 := by norm_num
    have h17 : Nat.Prime 17 := by norm_num
    have h197 : Nat.Prime 197 := by norm_num
    have h199 : Nat.Prime 199 := by norm_num
    have h1153 : Nat.Prime 1153 := by norm_num
    have hf : (40572470558401 : ℕ) - 1 =
        2 ^ 6 * 3 * 5 ^ 2 * 11 * 17 * 197 * 199 * 1153 := by norm_num
    rw [hf] at hdiv
    simp only [hq.dvd_mul,
      hq.prime.dvd_pow_iff_dvd (by decide : (6 : ℕ) ≠ 0),
      hq.prime.dvd_pow_iff_dvd (by decide : (2 : ℕ) ≠ 0),
      Nat.prime_dvd_prime_iff_eq hq h2,
      Nat.prime_dvd_prime_iff_eq hq h3,
      Nat.prime_dvd_prime_iff_eq hq h5,
      Nat.prime_dvd_prime_iff_eq hq h11,
      Nat.prime_dvd_prime_iff_eq hq h17,
      Nat.prime_dvd_prime_iff_eq hq h197,
      Nat.prime_dvd_prime_iff_eq hq h199,
      Nat.prime_dvd_prime_iff_eq hq h1153] at hdiv
    have hc : q = 2 ∨ q = 3 ∨ q = 5 ∨ q = 11 ∨ q = 17 ∨
        q = 197 ∨ q = 199 ∨ q = 1153 := by
      simpa only [or_assoc] using hdiv
    rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    all_goals
      intro h
      reduce_mod_char at h
    all_goals
      have hv := congrArg ZMod.val h
      norm_num [ZMod.val_ofNat, ZMod.val_one_eq_one_mod] at hv

theorem prime_1816716189251 : Nat.Prime 1816716189251 := by
  apply lucas_primality 1816716189251 (2 : ZMod 1816716189251)
  · reduce_mod_char
  · intro q hq hdiv
    have h2 : Nat.Prime 2 := by norm_num
    have h5 : Nat.Prime 5 := by norm_num
    have h193 : Nat.Prime 193 := by norm_num
    have h521 : Nat.Prime 521 := by norm_num
    have h72269 : Nat.Prime 72269 := by norm_num
    have hf : (1816716189251 : ℕ) - 1 =
        2 * 5 ^ 3 * 193 * 521 * 72269 := by norm_num
    rw [hf] at hdiv
    simp only [hq.dvd_mul,
      hq.prime.dvd_pow_iff_dvd (by decide : (3 : ℕ) ≠ 0),
      Nat.prime_dvd_prime_iff_eq hq h2,
      Nat.prime_dvd_prime_iff_eq hq h5,
      Nat.prime_dvd_prime_iff_eq hq h193,
      Nat.prime_dvd_prime_iff_eq hq h521,
      Nat.prime_dvd_prime_iff_eq hq h72269] at hdiv
    have hc : q = 2 ∨ q = 5 ∨ q = 193 ∨ q = 521 ∨ q = 72269 := by
      simpa only [or_assoc] using hdiv
    rcases hc with rfl | rfl | rfl | rfl | rfl
    all_goals
      intro h
      reduce_mod_char at h
    all_goals
      have hv := congrArg ZMod.val h
      norm_num [ZMod.val_ofNat, ZMod.val_one_eq_one_mod] at hv

theorem witness_5964153172084899 :
    padicValRat 40572470558401 (c 5964153172084899) = 1 := by
  let : Fact (Nat.Prime 40572470558401) := ⟨prime_40572470558401⟩
  rw [valuation_eq_kernel_of_singleton
    (p := 40572470558401) (n := 5964153172084899) (a := 147)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)]
  change E 147 99 = 1
  exact E_147_99

theorem witness_202605639573839043 :
    padicValRat 1816716189251 (c 202605639573839043) = 1 := by
  let : Fact (Nat.Prime 1816716189251) := ⟨prime_1816716189251⟩
  rw [valuation_eq_kernel_of_singleton
    (p := 1816716189251) (n := 202605639573839043) (a := 111523)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)]
  change E 111523 111293 = 1
  exact E_111523_111293

theorem nonfixed_5964153172084899 : c 5964153172084899 ≠ (5964153172084899 : ℚ) := by
  intro he
  have hv := witness_5964153172084899
  rw [he] at hv
  change padicValRat 40572470558401 ((5964153172084899 : ℕ) : ℚ) = 1 at hv
  rw [padicValRat.of_nat,
    padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ (40572470558401 : ℕ) ∣ 5964153172084899)] at hv
  norm_num at hv

theorem nonfixed_202605639573839043 : c 202605639573839043 ≠ (202605639573839043 : ℚ) := by
  intro he
  have hv := witness_202605639573839043
  rw [he] at hv
  change padicValRat 1816716189251 ((202605639573839043 : ℕ) : ℚ) = 1 at hv
  rw [padicValRat.of_nat,
    padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ (1816716189251 : ℕ) ∣ 202605639573839043)] at hv
  norm_num at hv

end ResearchCheckpoint.A277439

#print axioms ResearchCheckpoint.A277439.valuation_truncated_of_lt_square
#print axioms ResearchCheckpoint.A277439.valuation_support_interval_of_lt_square
#print axioms ResearchCheckpoint.A277439.valuation_eq_kernel_of_singleton
#print axioms ResearchCheckpoint.A277439.E_147_99
#print axioms ResearchCheckpoint.A277439.E_111523_111293

#print axioms ResearchCheckpoint.A277439.prime_40572470558401
#print axioms ResearchCheckpoint.A277439.prime_1816716189251
#print axioms ResearchCheckpoint.A277439.witness_5964153172084899
#print axioms ResearchCheckpoint.A277439.witness_202605639573839043
#print axioms ResearchCheckpoint.A277439.nonfixed_5964153172084899
#print axioms ResearchCheckpoint.A277439.nonfixed_202605639573839043

#print axioms ResearchCheckpoint.A277439.E_recurrence_gcd
#print axioms ResearchCheckpoint.A277439.nonfixed_of_kernel_certificate
