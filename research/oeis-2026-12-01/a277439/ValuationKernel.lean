import OMAResearch.A277439.LargePrime

/-!
A universal integer kernel for p-adic valuations in a strip around multiples
of a prime. The imported H1 development is unchanged.
-/

set_option maxHeartbeats 1500000

namespace ResearchCheckpoint.A277439

open OMA.S_oeis_a277439
open scoped BigOperators

/-- The universal kernel, with an explicit decreasing guard. -/
def E (a t : ℕ) : ℤ :=
  if t = 0 then 0 else
    (if a = t then 1 else 0) -
      (∑ q ∈ Finset.Icc 2 a,
        if h : a / q < a then
          if q ∣ a ∧ q ∣ t - 1 then E (a / q) ((t - 1) / q) else 0
        else 0) -
      (∑ q ∈ Finset.Icc 2 a,
        if h : a / q < a then
          if q ∣ a ∧ q ∣ t + 1 then E (a / q) ((t + 1) / q) else 0
        else 0)
termination_by a

theorem E_zero (a : ℕ) : E a 0 = 0 := by
  rw [E]
  simp

/-- An unguarded summand; the public recurrence has `q>=2` and `a>0`. -/
def kernelTerm (a u q : ℕ) : ℤ :=
  if q ∣ a ∧ q ∣ u then E (a / q) (u / q) else 0

theorem kernelTerm_zero (a q : ℕ) : kernelTerm a 0 q = 0 := by
  simp [kernelTerm, E_zero]

theorem E_recurrence {a t : ℕ} (ha : 0 < a) (ht : 0 < t) :
    E a t = (if a = t then 1 else 0) -
      (∑ q ∈ Finset.Icc 2 a, kernelTerm a (t - 1) q) -
      (∑ q ∈ Finset.Icc 2 a, kernelTerm a (t + 1) q) := by
  rw [E, if_neg (Nat.ne_of_gt ht)]
  congr 1
  · congr 1
    apply Finset.sum_congr rfl
    intro q hq
    have hq' := Finset.mem_Icc.mp hq
    rw [dif_pos (Nat.div_lt_self ha (by omega))]
    rfl
  · apply Finset.sum_congr rfl
    intro q hq
    have hq' := Finset.mem_Icc.mp hq
    rw [dif_pos (Nat.div_lt_self ha (by omega))]
    rfl

def qFactor (n m q : ℕ) : ℚ :=
  if m / q < n then if q ∣ m then c (m / q) else 1 else 1

theorem sum_shift (n : ℕ) (f : ℕ → ℤ) :
    (∑ i ∈ Finset.Icc 1 (n - 1), f (i + 1)) = ∑ q ∈ Finset.Icc 2 n, f q := by
  refine Finset.sum_bij (fun i _ => i + 1) ?_ ?_ ?_ ?_
  · intro i hi
    have hi' := Finset.mem_Icc.mp hi
    exact Finset.mem_Icc.mpr ⟨by omega, by omega⟩
  · intro i hi j hj he
    omega
  · intro q hq
    have hq' := Finset.mem_Icc.mp hq
    refine ⟨q - 1, Finset.mem_Icc.mpr ⟨by omega, by omega⟩, by omega⟩
  · intro i hi
    rfl

theorem valuation_recurrence_q {p n : ℕ} [Fact p.Prime] (hn : 0 < n) :
    padicValRat p (c n) = (padicValNat p n : ℤ) -
      (∑ q ∈ Finset.Icc 2 n, padicValRat p (qFactor n (n + 1) q)) -
      (∑ q ∈ Finset.Icc 2 n, padicValRat p (qFactor n (n - 1) q)) := by
  rw [valuation_recurrence hn]
  have hp₁ := sum_shift n (fun q => padicValRat p (qFactor n (n + 1) q))
  have hp₂ := sum_shift n (fun q => padicValRat p (qFactor n (n - 1) q))
  simpa only [qFactor, factor] using congrArg₂ (fun x y : ℤ => (padicValNat p n : ℤ) - x - y) hp₁ hp₂

/-- Integer support margins force the child's coefficient to equal `a`. -/
theorem strip_coefficient_eq {p a t n d q b : ℕ}
    (hp : 2 ≤ p) (ht : t < p) (hab : 2 * a ≤ p + t + 1)
    (hn : n = a * (p - 1) + t) (hq : 2 ≤ q)
    (hdlo : b * (p - 1) < d) (hdhi : d < b * (p + 1))
    (hstep : n + 1 = q * d ∨ n = q * d + 1) : q * b = a := by
  let A := q * b
  have hpm : p - 1 + 1 = p := by omega
  have hscaledlo := Nat.mul_le_mul_left q (show b * (p - 1) + 1 ≤ d by omega)
  have hscaledhi := Nat.mul_le_mul_left q (show d + 1 ≤ b * (p + 1) by omega)
  have hlo : A * (p - 1) + q ≤ n + 1 := by
    dsimp [A]
    rcases hstep with hs | hs <;> nlinarith
  have hhi : n + q ≤ A * (p + 1) + 1 := by
    dsimp [A]
    rcases hstep with hs | hs <;> nlinarith
  have haident : a * (p - 1) + 2 * a = a * (p + 1) := by
    have hm := congrArg (fun x : ℕ => a * x) hpm
    nlinarith
  change A = a
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · have hm := Nat.mul_le_mul_right (p + 1) (show A + 1 ≤ a by omega)
    nlinarith
  · have hm := Nat.mul_le_mul_right (p - 1) (show a + 1 ≤ A by omega)
    nlinarith

theorem strip_bounds {p a t n : ℕ} (hp : 2 ≤ p) (ha : 0 < a) (ht : 0 < t)
    (htp : t < p) (hab : 2 * a ≤ p + t + 1) (hn : n = a * (p - 1) + t) :
    2 ≤ n ∧ a ≤ n ∧ a ≤ p := by
  have hpm : 1 ≤ p - 1 := by omega
  have hm := Nat.mul_le_mul_left a hpm
  refine ⟨by nlinarith, by nlinarith, by omega⟩

theorem strip_numerator {p a t n : ℕ} [Fact p.Prime]
    (ha : 0 < a) (ht : 0 < t) (htp : t < p) (hab : 2 * a ≤ p + t + 1)
    (hn : n = a * (p - 1) + t) :
    padicValNat p n = if a = t then 1 else 0 := by
  have hp : p.Prime := Fact.out
  have hap := (strip_bounds hp.two_le ha ht htp hab hn).2.2
  have hpm : p - 1 + 1 = p := Nat.sub_add_cancel hp.one_le
  have hident : n + a = p * a + t := by
    have hm := congrArg (fun x : ℕ => a * x) hpm
    nlinarith
  by_cases he : a = t
  · rw [if_pos he]
    have hn' : n = p * a := by omega
    rw [hn', padicValNat.mul hp.ne_zero (Nat.ne_of_gt ha), padicValNat_self,
      padicValNat.eq_zero_of_not_dvd (Nat.not_dvd_of_pos_of_lt ha (by omega))]
  · rw [if_neg he]
    apply padicValNat.eq_zero_of_not_dvd
    intro hd
    have hm := congrArg (fun x : ℕ => x % p) hident
    have hemod : a % p = t := by
      simpa [Nat.add_mod, Nat.mul_mod, Nat.mod_eq_zero_of_dvd hd,
        Nat.mod_eq_of_lt htp] using hm
    by_cases hap' : a = p
    · simp [hap'] at hemod
      omega
    · have halt : a < p := by omega
      rw [Nat.mod_eq_of_lt halt] at hemod
      exact he hemod

theorem kernel_sum_restrict {a n u : ℕ} (ha : 0 < a) (han : a ≤ n) :
    (∑ q ∈ Finset.Icc 2 n, kernelTerm a u q) =
      ∑ q ∈ Finset.Icc 2 a, kernelTerm a u q := by
  symm
  apply Finset.sum_subset
  · intro q hq
    have hq' := Finset.mem_Icc.mp hq
    exact Finset.mem_Icc.mpr ⟨hq'.1, by omega⟩
  · intro q hqn hqa
    have hqn' := Finset.mem_Icc.mp hqn
    have hlt : a < q := by
      by_contra hnot
      apply hqa
      exact Finset.mem_Icc.mpr ⟨hqn'.1, by omega⟩
    have hnd : ¬ q ∣ a := Nat.not_dvd_of_pos_of_lt ha hlt
    simp [kernelTerm, hnd]

theorem quotient_guard {n m q : ℕ} (hn : 2 ≤ n) (hm : m ≤ n + 1) (hq : 2 ≤ q) :
    m / q < n := by
  apply (Nat.div_lt_iff_lt_mul (by omega)).mpr
  have hmul := Nat.mul_le_mul_left n hq
  nlinarith

/-- Each denominator term agrees with its smaller universal-kernel term.
The zero-offset case is excluded by the strict support interval. -/
theorem strip_factor_kernel {p a t n m u q : ℕ} [Fact p.Prime]
    (ha : 0 < a) (ht : 0 < t) (htp : t < p) (hab : 2 * a ≤ p + t + 1)
    (hn : n = a * (p - 1) + t) (hm : m = a * (p - 1) + u)
    (hpair : m = n - 1 ∨ m = n + 1) (hu : u ≤ t + 1) (hq : 2 ≤ q)
    (ih : ∀ b < a, ∀ s : ℕ, 0 < b → 0 < s → s < p → 2 * b ≤ p + s + 1 →
      padicValRat p (c (b * (p - 1) + s)) = E b s) :
    padicValRat p (qFactor n m q) = kernelTerm a u q := by
  have hp : p.Prime := Fact.out
  obtain ⟨hn2, han, hap⟩ := strip_bounds hp.two_le ha ht htp hab hn
  have hmn : m ≤ n + 1 := by rcases hpair with he | he <;> omega
  have hguard : m / q < n := quotient_guard hn2 hmn hq
  have hstep_of : ∀ d : ℕ, q * d = m → n + 1 = q * d ∨ n = q * d + 1 := by
    intro d hd
    rcases hpair with he | he
    · exact Or.inr (by omega)
    · exact Or.inl (by omega)
  by_cases hu0 : u = 0
  · rw [hu0, kernelTerm_zero]
    unfold qFactor
    rw [if_pos hguard]
    split_ifs with hd
    · by_contra hchild
      obtain ⟨b, hb, hlo, hhi⟩ := valuation_support hchild
      have hmul : q * (m / q) = m := Nat.mul_div_cancel' hd
      have hc := strip_coefficient_eq hp.two_le htp hab hn hq hlo hhi (hstep_of _ hmul)
      have hpc : q * (b * (p - 1)) = a * (p - 1) := by
        have hc' := congrArg (fun x : ℕ => x * (p - 1)) hc
        nlinarith
      have hs := Nat.mul_le_mul_left q (show b * (p - 1) + 1 ≤ m / q by omega)
      rw [hu0] at hm
      nlinarith
    · simp
  · have hup : 0 < u := Nat.pos_of_ne_zero hu0
    by_cases hd : q ∣ a ∧ q ∣ u
    · rw [kernelTerm, if_pos hd]
      have hqa : q * (a / q) = a := Nat.mul_div_cancel' hd.1
      have hqu : q * (u / q) = u := Nat.mul_div_cancel' hd.2
      have hmul : q * ((a / q) * (p - 1) + u / q) = m := by
        have hqa' := congrArg (fun x : ℕ => x * (p - 1)) hqa
        nlinarith
      have hdm : q ∣ m := ⟨(a / q) * (p - 1) + u / q, hmul.symm⟩
      have hquot : m / q = (a / q) * (p - 1) + u / q := by
        rw [← hmul, Nat.mul_div_cancel_left _ (by omega)]
      rw [qFactor, if_pos hguard, if_pos hdm, hquot]
      apply ih (a / q) (Nat.div_lt_self ha (by omega)) (u / q)
      · exact Nat.div_pos (Nat.le_of_dvd ha hd.1) (by omega)
      · exact Nat.div_pos (Nat.le_of_dvd hup hd.2) (by omega)
      · exact lt_of_lt_of_le (Nat.div_lt_self hup (by omega)) (by omega)
      · have hsmall := Nat.mul_le_mul_right (a / q) hq
        nlinarith
    · rw [kernelTerm, if_neg hd]
      unfold qFactor
      rw [if_pos hguard]
      split_ifs with hdm
      · by_contra hchild
        obtain ⟨b, hb, hlo, hhi⟩ := valuation_support hchild
        have hmul : q * (m / q) = m := Nat.mul_div_cancel' hdm
        have hc := strip_coefficient_eq hp.two_le htp hab hn hq hlo hhi (hstep_of _ hmul)
        have hpc : q * (b * (p - 1)) = a * (p - 1) := by
          have hc' := congrArg (fun x : ℕ => x * (p - 1)) hc
          nlinarith
        obtain ⟨v, hv⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt hlo)
        have hqv : u = q * v := by
          have hv' := congrArg (fun x : ℕ => q * x) hv
          nlinarith
        exact hd ⟨⟨b, hc.symm⟩, ⟨v, hqv⟩⟩
      · simp

/-- Universal lower-strip valuation identity, including the prime 2. -/
theorem valuation_lower_strip {p : ℕ} [Fact p.Prime] :
    ∀ a : ℕ, 0 < a → ∀ t : ℕ, 0 < t → t < p → 2 * a ≤ p + t + 1 →
      padicValRat p (c (a * (p - 1) + t)) = E a t := by
  intro a
  induction a using Nat.strong_induction_on with
  | h a ih =>
    intro ha t ht htp hab
    have hp : p.Prime := Fact.out
    let n := a * (p - 1) + t
    have hn : n = a * (p - 1) + t := rfl
    obtain ⟨hn2, han, hap⟩ := strip_bounds hp.two_le ha ht htp hab hn
    have hsum : ∀ m u : ℕ, m = a * (p - 1) + u →
        (m = n - 1 ∨ m = n + 1) → u ≤ t + 1 →
        (∑ q ∈ Finset.Icc 2 n, padicValRat p (qFactor n m q)) =
          ∑ q ∈ Finset.Icc 2 a, kernelTerm a u q := by
      intro m u hm hpair hu
      calc
        _ = ∑ q ∈ Finset.Icc 2 n, kernelTerm a u q := by
          apply Finset.sum_congr rfl
          intro q hq
          have hq' := Finset.mem_Icc.mp hq
          apply strip_factor_kernel ha ht htp hab hn hm hpair hu hq'.1
          intro b hb s hbp hsp hsp' hbs
          exact ih b hb hbp s hsp hsp' hbs
        _ = _ := kernel_sum_restrict ha han
    have hplus := hsum (n + 1) (t + 1) (by omega) (Or.inr rfl) (le_refl _)
    have hminus := hsum (n - 1) (t - 1) (by omega) (Or.inl rfl) (by omega)
    have hnum := strip_numerator ha ht htp hab hn
    change padicValRat p (c n) = E a t
    rw [valuation_recurrence_q (by omega), hplus, hminus, hnum, E_recurrence ha ht]
    split_ifs <;> simp <;> ring

/-- A noncentral nonzero kernel coefficient is a prime-valuation witness
against equality in the original A277439 problem. -/
theorem kernel_obstruction {p a t : ℕ} [Fact p.Prime]
    (ha : 0 < a) (ht : 0 < t) (htp : t < p) (hab : 2 * a ≤ p + t + 1)
    (hcentral : a ≠ t) (hkernel : E a t ≠ 0) :
    c (a * (p - 1) + t) ≠ (a * (p - 1) + t : ℕ) := by
  intro heq
  have hv := valuation_lower_strip (p := p) a ha t ht htp hab
  have hnum := strip_numerator (p := p) (n := a * (p - 1) + t)
    ha ht htp hab rfl
  rw [if_neg hcentral] at hnum
  rw [heq, padicValRat.of_nat, hnum] at hv
  exact hkernel (by simpa using hv.symm)

end ResearchCheckpoint.A277439

#print axioms ResearchCheckpoint.A277439.E_recurrence
#print axioms ResearchCheckpoint.A277439.strip_coefficient_eq
#print axioms ResearchCheckpoint.A277439.strip_numerator
#print axioms ResearchCheckpoint.A277439.strip_factor_kernel
#print axioms ResearchCheckpoint.A277439.valuation_lower_strip
#print axioms ResearchCheckpoint.A277439.kernel_obstruction
