import Mathlib.Data.Nat.Digits.Div
import Mathlib.Data.List.Prime
import Mathlib.NumberTheory.Multiplicity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.IntervalCases

/-!
An unrestricted obstruction to constructing A398769 counterexamples by
concatenating copies of a fixed decimal block. This is not the full conjecture.
The canonical statement is deliberately not imported: none of its unproved
declarations can enter these proofs.
-/

set_option maxHeartbeats 2000000

namespace A398769.Independent

open scoped BigOperators

local instance : Fact (Nat.Prime 7) := ⟨by decide⟩

/-- Repeat a least-significant-digit-first block `r` times. -/
def repeatDigits (L : List ℕ) : ℕ → List ℕ
  | 0 => []
  | r + 1 => L ++ repeatDigits L r

theorem repeatDigits_prod (L : List ℕ) (r : ℕ) :
    (repeatDigits L r).prod = L.prod ^ r := by
  induction r with
  | zero => simp [repeatDigits]
  | succ r ih => simp [repeatDigits, ih, pow_succ, Nat.mul_comm]

theorem repeatDigits_sum (L : List ℕ) (r : ℕ) :
    (repeatDigits L r).sum = r * L.sum := by
  induction r with
  | zero => simp [repeatDigits]
  | succ r ih => simp [repeatDigits, ih, Nat.add_mul, Nat.add_comm]

theorem repeatDigits_value (L : List ℕ) (r : ℕ) :
    Nat.ofDigits 10 (repeatDigits L r) =
      Nat.ofDigits 10 L * ∑ i ∈ Finset.range r, (10 ^ L.length) ^ i := by
  induction r with
  | zero => simp [repeatDigits]
  | succ r ih =>
    simp only [repeatDigits, Nat.ofDigits_append, ih]
    rw [Finset.sum_range_succ']
    simp only [pow_zero, pow_succ', ← Finset.mul_sum]
    ring

theorem geom_pos (b r : ℕ) (hr : r ≠ 0) :
    0 < ∑ i ∈ Finset.range r, b ^ i := by
  apply Finset.sum_pos'
  · intro i hi; exact Nat.zero_le _
  · exact ⟨0, Finset.mem_range.mpr (Nat.pos_of_ne_zero hr), by simp⟩

/-- A direct consequence of LTE, valid for every repetition count. -/
theorem geom_three_valuation (b r : ℕ) (hb : 1 < b)
    (hdiv : 3 ∣ b - 1) (hnot : ¬ 3 ∣ b) (hr : r ≠ 0) :
    padicValNat 3 (∑ i ∈ Finset.range r, b ^ i) = padicValNat 3 r := by
  have hg : (∑ i ∈ Finset.range r, b ^ i) * (b - 1) = b ^ r - 1 :=
    geom_sum_mul_of_one_le hb.le r
  have hlte := padicValNat.pow_sub_pow (p := 3) (by decide : Odd 3) hb hdiv hnot hr
  simp only [one_pow] at hlte
  rw [← hg, padicValNat.mul (Nat.ne_of_gt (geom_pos b r hr))
    (Nat.sub_ne_zero_of_lt hb)] at hlte
  omega

theorem ten_pow_mod_three (l : ℕ) : 10 ^ l % 3 = 1 := by
  simp [Nat.pow_mod]

theorem decimal_geom_three_valuation (l r : ℕ) (hl : l ≠ 0) (hr : r ≠ 0) :
    padicValNat 3 (∑ i ∈ Finset.range r, (10 ^ l) ^ i) = padicValNat 3 r := by
  apply geom_three_valuation
  · exact one_lt_pow₀ (by decide : 1 < (10 : ℕ)) hl
  · have hmod := ten_pow_mod_three l
    omega
  · have hmod := ten_pow_mod_three l
    omega
  · exact hr

theorem repeatDigits_three_valuation (L : List ℕ) (r : ℕ)
    (hL : L ≠ []) (hN : Nat.ofDigits 10 L ≠ 0) (hr : r ≠ 0) :
    padicValNat 3 (Nat.ofDigits 10 (repeatDigits L r)) =
      padicValNat 3 (Nat.ofDigits 10 L) + padicValNat 3 r := by
  rw [repeatDigits_value, padicValNat.mul hN
    (Nat.ne_of_gt (geom_pos _ r hr)), decimal_geom_three_valuation]
  · simpa using hL
  · exact hr

/-- Necessary 3-adic inequality for any repeated-block candidate. -/
theorem repetition_necessary_three_bound (L : List ℕ) (r : ℕ)
    (hL : L ≠ []) (hN : Nat.ofDigits 10 L ≠ 0)
    (hP : L.prod ≠ 0) (hS : L.sum ≠ 0) (hr : r ≠ 0)
    (hdiv : (repeatDigits L r).prod * (repeatDigits L r).sum ∣
      Nat.ofDigits 10 (repeatDigits L r)) :
    r * padicValNat 3 L.prod + padicValNat 3 L.sum ≤
      padicValNat 3 (Nat.ofDigits 10 L) := by
  have hnrep : Nat.ofDigits 10 (repeatDigits L r) ≠ 0 := by
    rw [repeatDigits_value]
    exact mul_ne_zero hN (Nat.ne_of_gt (geom_pos _ r hr))
  have hval := (padicValNat_dvd_iff_le (p := 3) hnrep).mp
    ((pow_padicValNat_dvd (p := 3)).trans hdiv)
  rw [repeatDigits_prod, repeatDigits_sum,
    padicValNat.mul (pow_ne_zero _ hP) (mul_ne_zero hr hS),
    padicValNat.pow, padicValNat.mul hr hS,
    repeatDigits_three_valuation L r hL hN hr] at hval
  omega

/-- A failure at the prime 3 can never be repaired by repeating the block. -/
theorem repetition_impossible_of_three_deficit (L : List ℕ)
    (hL : L ≠ []) (hN : Nat.ofDigits 10 L ≠ 0)
    (hP : L.prod ≠ 0) (hS : L.sum ≠ 0)
    (hdef : padicValNat 3 (Nat.ofDigits 10 L) <
      padicValNat 3 L.prod + padicValNat 3 L.sum) :
    ∀ r : ℕ, r ≠ 0 →
      ¬ (repeatDigits L r).prod * (repeatDigits L r).sum ∣
        Nat.ofDigits 10 (repeatDigits L r) := by
  intro r hr hdiv
  have hbound := repetition_necessary_three_bound L r hL hN hP hS hr hdiv
  have hmul : padicValNat 3 L.prod ≤ r * padicValNat 3 L.prod := by
    exact Nat.le_mul_of_pos_left _ (Nat.pos_of_ne_zero hr)
  omega

theorem ten_pow_twice_plus_one_mod_seven (u : ℕ) :
    10 ^ (2 * u + 1) % 7 = 3 ∨ 10 ^ (2 * u + 1) % 7 = 6 ∨
      10 ^ (2 * u + 1) % 7 = 5 := by
  induction u with
  | zero => norm_num
  | succ u ih =>
    rw [show 2 * (u + 1) + 1 = (2 * u + 1) + 2 by omega, pow_add]
    rw [Nat.mul_mod, show (10 : ℕ) ^ 2 % 7 = 2 by decide]
    rcases ih with ih | ih | ih <;> rw [ih] <;> norm_num

theorem ten_pow_odd_not_dvd_seven (l : ℕ) (hl : l % 2 = 1) :
    ¬ 7 ∣ 10 ^ l - 1 := by
  obtain ⟨u, hu⟩ : ∃ u : ℕ, l = 2 * u + 1 := ⟨l / 2, by omega⟩
  have hm := ten_pow_twice_plus_one_mod_seven u
  rw [← hu] at hm
  have hpos : 0 < 10 ^ l := by positivity
  omega

/-- At odd block lengths and odd repetition counts the geometric factor
supplies no factor of 7 at all. -/
theorem decimal_geom_not_dvd_seven (l r : ℕ)
    (hl : l % 2 = 1) (hr : r % 2 = 1) :
    ¬ 7 ∣ ∑ i ∈ Finset.range r, (10 ^ l) ^ i := by
  have hpow : 1 ≤ 10 ^ l := Nat.one_le_pow _ _ (by decide)
  have hgeom := geom_sum_mul_of_one_le hpow r
  intro hd
  have hd' := dvd_mul_of_dvd_left hd (10 ^ l - 1)
  rw [hgeom, ← pow_mul] at hd'
  exact ten_pow_odd_not_dvd_seven (l * r) (by simp [Nat.mul_mod, hl, hr]) hd'

theorem repeatDigits_seven_valuation (L : List ℕ) (r : ℕ)
    (hl : L.length % 2 = 1) (hN : Nat.ofDigits 10 L ≠ 0)
    (hr : r % 2 = 1) :
    padicValNat 7 (Nat.ofDigits 10 (repeatDigits L r)) =
      padicValNat 7 (Nat.ofDigits 10 L) := by
  rw [repeatDigits_value,
    padicValNat.mul hN (Nat.ne_of_gt (geom_pos _ r (by omega))),
    padicValNat.eq_zero_of_not_dvd (decimal_geom_not_dvd_seven L.length r hl hr)]
  omega

/-- The independent necessary 7-adic inequality for odd repetitions. -/
theorem repetition_necessary_seven_bound (L : List ℕ) (r : ℕ)
    (hl : L.length % 2 = 1) (hN : Nat.ofDigits 10 L ≠ 0)
    (hP : L.prod ≠ 0) (hS : L.sum ≠ 0) (hr : r % 2 = 1)
    (hdiv : (repeatDigits L r).prod * (repeatDigits L r).sum ∣
      Nat.ofDigits 10 (repeatDigits L r)) :
    r * padicValNat 7 L.prod + padicValNat 7 r + padicValNat 7 L.sum ≤
      padicValNat 7 (Nat.ofDigits 10 L) := by
  have hr0 : r ≠ 0 := by omega
  have hnrep : Nat.ofDigits 10 (repeatDigits L r) ≠ 0 := by
    rw [repeatDigits_value]
    exact mul_ne_zero hN (Nat.ne_of_gt (geom_pos _ r hr0))
  have hval := (padicValNat_dvd_iff_le (p := 7) hnrep).mp
    ((pow_padicValNat_dvd (p := 7)).trans hdiv)
  rw [repeatDigits_prod, repeatDigits_sum,
    padicValNat.mul (pow_ne_zero _ hP) (mul_ne_zero hr0 hS),
    padicValNat.pow, padicValNat.mul hr0 hS,
    repeatDigits_seven_valuation L r hl hN hr] at hval
  omega

theorem decimal_geom_not_dvd_five (l r : ℕ) (hl : l ≠ 0) (hr : r ≠ 0) :
    ¬ 5 ∣ ∑ i ∈ Finset.range r, (10 ^ l) ^ i := by
  have hgeom := geom_sum_mul_of_one_le (Nat.one_le_pow l 10 (by decide)) r
  intro hd
  have hd' := dvd_mul_of_dvd_left hd (10 ^ l - 1)
  rw [hgeom, ← pow_mul] at hd'
  have hpow : 10 ^ (l * r) % 5 = 0 := by
    rw [Nat.pow_mod]
    simp [mul_ne_zero hl hr]
  have hpos : 0 < 10 ^ (l * r) := by positivity
  omega

theorem allowed_prime_divisor (L : List ℕ)
    (hL : ∀ d ∈ L, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    {p : ℕ} (hp : p.Prime) (hdiv : p ∣ L.prod) : p = 3 ∨ p = 5 ∨ p = 7 := by
  obtain ⟨d, hd, hpd⟩ := (hp.prime.dvd_prod_iff).mp hdiv
  have hdpos : 0 < d := by have := hL d hd; omega
  have hple := Nat.le_of_dvd hdpos hpd
  have hdle : d ≤ 9 := by have := hL d hd; omega
  have hdodd : d % 2 = 1 := by have := hL d hd; omega
  have hple9 : p ≤ 9 := le_trans hple hdle
  have hp2 := hp.two_le
  have hp9 : p ≠ 9 := by intro he; subst p; exact (by decide : ¬ Nat.Prime 9) hp
  interval_cases p <;> omega

/-- All possible prime factors are handled, so product divisibility of a
repeated odd word forces this much smaller integer to be divisible too. -/
theorem repeated_product_divides_block_times_count (L : List ℕ) (r : ℕ)
    (hL : ∀ d ∈ L, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : L.length % 2 = 1) (hr : r % 2 = 1)
    (hN : Nat.ofDigits 10 L ≠ 0)
    (hdiv : (repeatDigits L r).prod ∣ Nat.ofDigits 10 (repeatDigits L r)) :
    L.prod ^ r ∣ Nat.ofDigits 10 L * r := by
  have hl0 : L.length ≠ 0 := by omega
  have hr0 : r ≠ 0 := by omega
  have hne : L ≠ [] := by simpa using hl0
  have hg0 : (∑ i ∈ Finset.range r, (10 ^ L.length) ^ i) ≠ 0 :=
    Nat.ne_of_gt (geom_pos _ r hr0)
  have hnr : Nat.ofDigits 10 (repeatDigits L r) ≠ 0 := by
    rw [repeatDigits_value]; exact mul_ne_zero hN hg0
  rw [Nat.dvd_iff_prime_pow_dvd_dvd]
  intro p k hp hpk
  by_cases hk : k = 0
  · simp [hk]
  have hpP : p ∣ L.prod := hp.dvd_of_dvd_pow
    ((dvd_pow_self p hk).trans hpk)
  have hpkN : p ^ k ∣ Nat.ofDigits 10 (repeatDigits L r) := by
    rw [repeatDigits_prod] at hdiv
    exact hpk.trans hdiv
  rcases allowed_prime_divisor L hL hp hpP with rfl | rfl | rfl
  · have hval := (padicValNat_dvd_iff_le (p := 3) hnr).mp hpkN
    apply (padicValNat_dvd_iff_le (p := 3) (mul_ne_zero hN hr0)).mpr
    rw [padicValNat.mul hN hr0]
    simpa [repeatDigits_three_valuation L r hne hN hr0] using hval
  · rw [repeatDigits_value] at hpkN
    have hcop : Nat.Coprime (5 ^ k) (∑ i ∈ Finset.range r, (10 ^ L.length) ^ i) :=
      (hp.coprime_iff_not_dvd.mpr (decimal_geom_not_dvd_five L.length r hl0 hr0)).pow_left k
    exact (hcop.dvd_of_dvd_mul_right hpkN).trans (dvd_mul_right _ _)
  · rw [repeatDigits_value] at hpkN
    have hcop : Nat.Coprime (7 ^ k) (∑ i ∈ Finset.range r, (10 ^ L.length) ^ i) :=
      (hp.coprime_iff_not_dvd.mpr (decimal_geom_not_dvd_seven L.length r hl hr)).pow_left k
    exact (hcop.dvd_of_dvd_mul_right hpkN).trans (dvd_mul_right _ _)

theorem three_times_ten_pow_lt_twentyseven_pow (m : ℕ) (hm : 2 ≤ m) :
    3 * 10 ^ m < 27 ^ m := by
  induction m, hm using Nat.le_induction with
  | base => norm_num
  | succ m hm ih =>
    rw [pow_succ, pow_succ]
    have hp : 0 < 27 ^ m := by positivity
    nlinarith

theorem repeated_digit_lower_bound (m r : ℕ) (hm : 2 ≤ m) (hr : 3 ≤ r) :
    r * 10 ^ m < 3 ^ (m * r) := by
  induction r, hr using Nat.le_induction with
  | base =>
    simpa [Nat.mul_comm m 3, pow_mul] using three_times_ten_pow_lt_twentyseven_pow m hm
  | succ r hr ih =>
    have hp : 3 ≤ 3 ^ m := by
      calc
        3 = 3 ^ 1 := by simp
        _ ≤ 3 ^ m := Nat.pow_le_pow_right (by decide) (by omega)
    calc
      (r + 1) * 10 ^ m ≤ 3 * (r * 10 ^ m) := by
        simpa [Nat.mul_assoc] using
          Nat.mul_le_mul_right (10 ^ m) (show r + 1 ≤ 3 * r by omega)
      _ < 3 * 3 ^ (m * r) := Nat.mul_lt_mul_of_pos_left ih (by decide)
      _ ≤ 3 ^ m * 3 ^ (m * r) := Nat.mul_le_mul_right _ hp
      _ = 3 ^ (m * (r + 1)) := by rw [← pow_add]; congr 1; ring

theorem digit_prod_lower_bound (L : List ℕ) (hL : ∀ d ∈ L, 3 ≤ d) :
    3 ^ L.length ≤ L.prod := by
  induction L with
  | nil => simp
  | cons d L ih =>
    have hd := hL d (by simp)
    have ht := ih (fun e he => hL e (by simp [he]))
    simpa [pow_succ, Nat.mul_comm] using Nat.mul_le_mul hd ht

theorem pow_exceeds_linear (a r : ℕ) (ha : 3 ≤ a) (hr : 3 ≤ r) :
    r * a < a ^ r := by
  induction r, hr using Nat.le_induction with
  | base =>
    have hsq : 9 ≤ a ^ 2 := by nlinarith
    calc
      3 * a < 9 * a := by omega
      _ ≤ a ^ 2 * a := Nat.mul_le_mul_right _ hsq
      _ = a ^ 3 := by ring
  | succ r hr ih =>
    calc
      (r + 1) * a ≤ 3 * (r * a) := by nlinarith
      _ < 3 * a ^ r := Nat.mul_lt_mul_of_pos_left ih (by decide)
      _ ≤ a * a ^ r := Nat.mul_le_mul_right _ ha
      _ = a ^ (r + 1) := by ring

/-- No proper odd repetition over the counterexample alphabet is divisible
even by its digit product. In particular every possible counterexample to
A398769 is a primitive decimal word. -/
theorem no_proper_odd_repetition (L : List ℕ) (r : ℕ)
    (hL : ∀ d ∈ L, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9)
    (hl : L.length % 2 = 1) (hr : r % 2 = 1) (hr3 : 3 ≤ r) :
    ¬ (repeatDigits L r).prod ∣ Nat.ofDigits 10 (repeatDigits L r) := by
  intro hdiv
  have hdlo : ∀ d ∈ L, 3 ≤ d := by intro d hd; have := hL d hd; omega
  have hdhi : ∀ d ∈ L, d < 10 := by intro d hd; have := hL d hd; omega
  have hN : Nat.ofDigits 10 L ≠ 0 := by
    cases L with
    | nil => simp at hl
    | cons d L =>
      have := hdlo d (by simp)
      simp only [Nat.ofDigits_cons]
      omega
  have htransfer := repeated_product_divides_block_times_count L r hL hl hr hN hdiv
  have hle := Nat.le_of_dvd (Nat.mul_pos (Nat.pos_of_ne_zero hN) (by omega)) htransfer
  have hprod := digit_prod_lower_bound L hdlo
  by_cases hm1 : L.length = 1
  · cases L with
    | nil => simp at hm1
    | cons d tl =>
      have htl : tl = [] := by simpa using hm1
      subst tl
      have hd := hdlo d (by simp)
      have hbound := pow_exceeds_linear d r hd hr3
      have hle' : d ^ r ≤ r * d := by
        simpa [Nat.ofDigits, Nat.mul_comm] using hle
      omega
  · have hm2 : 2 ≤ L.length := by omega
    have hvalue : Nat.ofDigits 10 L < 10 ^ L.length :=
      Nat.ofDigits_lt_base_pow_length (by decide) hdhi
    have hlarge := repeated_digit_lower_bound L.length r hm2 hr3
    have hpow := Nat.pow_le_pow_left hprod r
    rw [← pow_mul] at hpow
    have hvalmul : Nat.ofDigits 10 L * r < 10 ^ L.length * r :=
      Nat.mul_lt_mul_of_pos_right hvalue (by omega)
    rw [Nat.mul_comm (10 ^ L.length) r] at hvalmul
    omega

theorem repeatDigits_length (L : List ℕ) (r : ℕ) :
    (repeatDigits L r).length = r * L.length := by
  induction r with
  | zero => simp [repeatDigits]
  | succ r ih => simp [repeatDigits, ih, Nat.add_mul, Nat.add_comm]

theorem mem_repeatDigits_of_mem (L : List ℕ) (r : ℕ) (hr : r ≠ 0)
    {d : ℕ} (hd : d ∈ L) : d ∈ repeatDigits L r := by
  cases r with
  | zero => contradiction
  | succ r => simp [repeatDigits, hd]

theorem odd_sum_odd_length (L : List ℕ) (hL : ∀ d ∈ L, d % 2 = 1) :
    L.sum % 2 = L.length % 2 := by
  induction L with
  | nil => rfl
  | cons d L ih =>
    have hd := hL d (by simp)
    have ht := ih (fun e he => hL e (by simp [he]))
    simp only [List.sum_cons, List.length_cons]
    omega

/-- Corollary stated using exactly the digit product and sum in the canonical
target. It establishes primitivity of a hypothetical counterexample; it does
not establish that the hypothetical counterexample is impossible. -/
theorem candidate_is_primitive (k : ℕ) (hk : k % 2 = 1)
    (hdiv : (Nat.digits 10 k).prod * (Nat.digits 10 k).sum ∣ k)
    (hOne : 1 ∉ Nat.digits 10 k) :
    ∀ (L : List ℕ) (r : ℕ), Nat.digits 10 k = repeatDigits L r → r = 1 := by
  let D := Nat.digits 10 k
  have digitDvd {d : ℕ} (hd : d ∈ D) : d ∣ k :=
    (List.dvd_prod hd).trans ((dvd_mul_right _ _).trans hdiv)
  have sumDvd : D.sum ∣ k := (dvd_mul_left _ _).trans hdiv
  have oddDigits : ∀ d ∈ D, d % 2 = 1 := by
    intro d hd
    by_contra! hn
    have htwo : 2 ∣ k := dvd_trans (by omega : 2 ∣ d) (digitDvd hd)
    omega
  have alphabet : ∀ d ∈ D, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9 := by
    intro d hd
    have hodd := oddDigits d hd
    have hlt := Nat.digits_lt_base (by decide : 1 < 10) hd
    have hne : d ≠ 1 := fun he => hOne (he ▸ hd)
    omega
  have lenOdd : D.length % 2 = 1 := by
    have he := odd_sum_odd_length D oddDigits
    by_contra! hn
    have htwo : 2 ∣ k := dvd_trans (by omega : 2 ∣ D.sum) sumDvd
    omega
  intro L r he
  change D = repeatDigits L r at he
  have hlen : (r * L.length) % 2 = 1 := by
    rw [he, repeatDigits_length] at lenOdd
    exact lenOdd
  have hboth := Nat.odd_mul.mp (Nat.odd_iff.mpr hlen)
  have hr : r % 2 = 1 := Nat.odd_iff.mp hboth.1
  have hl : L.length % 2 = 1 := Nat.odd_iff.mp hboth.2
  by_contra! hne
  have hr3 : 3 ≤ r := by omega
  have hL : ∀ d ∈ L, d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9 := by
    intro d hd
    apply alphabet
    rw [he]
    exact mem_repeatDigits_of_mem L r (by omega) hd
  apply no_proper_odd_repetition L r hL hl hr hr3
  have hprod : D.prod ∣ k := (dvd_mul_right _ _).trans hdiv
  have hvalue : k = Nat.ofDigits 10 (repeatDigits L r) := by
    rw [← he]
    exact (Nat.ofDigits_digits 10 k).symm
  simpa only [he, hvalue] using hprod

end A398769.Independent

#print axioms A398769.Independent.repeatDigits_three_valuation
#print axioms A398769.Independent.repetition_necessary_three_bound
#print axioms A398769.Independent.repetition_impossible_of_three_deficit
#print axioms A398769.Independent.decimal_geom_not_dvd_seven
#print axioms A398769.Independent.repeatDigits_seven_valuation
#print axioms A398769.Independent.repetition_necessary_seven_bound
#print axioms A398769.Independent.repeated_product_divides_block_times_count
#print axioms A398769.Independent.no_proper_odd_repetition
#print axioms A398769.Independent.candidate_is_primitive
