import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Push


set_option maxHeartbeats 600000

namespace ResearchCheckpoint.A277439.RoughMultiplier


/-- A legal signed source path for the centered universal kernel. -/
inductive SourcePath : ℕ → ℤ → Prop
  | source (A : ℕ) (hA : 0 < A) : SourcePath A 0
  | step {A : ℕ} {B : ℤ} (k : ℕ) (hk : 2 ≤ k) (e : ℤ)
      (he : e = 1 ∨ e = -1) (h : SourcePath A B) :
      SourcePath (k * A) ((k : ℤ) * B + e)

theorem prefix_divisibility {a d P q : ℕ}
    (ha : 0 < a) (hP : 0 < P) (hPd : P ∣ a * d)
    (hq : q.Prime) (hqd : q ∣ d) (hqn : ¬ q ∣ P) :
    P ≤ a * Nat.gcd P d ∧ q * Nat.gcd P d ∣ d := by
  constructor
  · exact Nat.le_of_dvd (Nat.mul_pos ha (Nat.gcd_pos_of_pos_left d hP))
      (Nat.dvd_mul_gcd_iff_dvd_mul.mpr hPd)
  · have hn : ¬ q ∣ Nat.gcd P d := by
      intro h
      exact hqn (dvd_trans h (Nat.gcd_dvd_left P d))
    exact (hq.coprime_iff_not_dvd.mpr hn).mul_dvd_of_dvd_of_dvd
      hqd (Nat.gcd_dvd_right P d)

theorem signed_prefix_bound {P : ℕ} {S e : ℤ}
    (hS : |S| < (P : ℤ)) (he : e = 1 ∨ e = -1) :
    0 < |S + (P : ℤ) * e| ∧ |S + (P : ℤ) * e| < 2 * P := by
  have hs := abs_lt.mp hS
  rcases he with rfl | rfl
  · simp only [mul_one]
    rw [abs_of_pos (show 0 < S + (P : ℤ) by omega)]
    omega
  · simp only [mul_neg, mul_one]
    rw [abs_of_neg (show S + -(P : ℤ) < 0 by omega)]
    omega

theorem sourcePath_prefix_impossible {A : ℕ} {B : ℤ} (path : SourcePath A B) :
    ∀ (a d P q : ℕ) (S b : ℤ),
      0 < a → 0 < d → 0 < P → q.Prime → q ∣ d → 2 * a ≤ q →
      ¬ q ∣ P → a * d = P * A →
      b * (d : ℤ) = (P : ℤ) * B + S →
      |S| < (P : ℤ) → b ≠ 0 → False := by
  induction path with
  | source A hA =>
      intro a d P q S b ha hd hP hq hqd hqa hqn hprod hroot hS hb
      have hPd : P ∣ a * d := ⟨A, hprod⟩
      obtain ⟨hPg, hgd⟩ := prefix_divisibility ha hP hPd hq hqd hqn
      have hqdle := Nat.le_of_dvd hd hgd
      have hscale := Nat.mul_le_mul_right (Nat.gcd P d) hqa
      have hP2 : 2 * P ≤ d := by nlinarith only [hPg, hqdle, hscale]
      have hbi : (1 : ℤ) ≤ |b| := by
        have := abs_pos.mpr hb
        omega
      have hdI : (0 : ℤ) < d := by exact_mod_cast hd
      have hP2I : (2 : ℤ) * P ≤ d := by exact_mod_cast hP2
      have heq : b * (d : ℤ) = S := by simpa using hroot
      have habs := congrArg abs heq
      rw [abs_mul, abs_of_pos hdI] at habs
      have hm := mul_le_mul_of_nonneg_right hbi (le_of_lt hdI)
      simp only [one_mul] at hm
      linarith only [hm, habs, hS, hP2I]
  | @step A B k hk e he path ih =>
      intro a d P q S b ha hd hP hq hqd hqa hqn hprod hroot hS hb
      have hPd : P ∣ a * d := ⟨k * A, hprod⟩
      obtain ⟨hPg, hgd⟩ := prefix_divisibility ha hP hPd hq hqd hqn
      have hsmall := signed_prefix_bound hS he
      have hprod' : a * d = (P * k) * A := by
        simpa [Nat.mul_assoc] using hprod
      have hroot' : b * (d : ℤ) = ((P * k : ℕ) : ℤ) * B +
          (S + (P : ℤ) * e) := by
        push_cast
        nlinarith only [hroot]
      have hnewnot : ¬ q ∣ P * k := by
        intro hdiv
        have hqk : q ∣ k := (hq.dvd_mul.mp hdiv).resolve_left hqn
        have hmul : q * Nat.gcd P d ∣ P * k := by
          simpa [Nat.mul_comm] using Nat.mul_dvd_mul hqk (Nat.gcd_dvd_left P d)
        have hdI : ((q * Nat.gcd P d : ℕ) : ℤ) ∣ (d : ℤ) := by
          exact_mod_cast hgd
        have hmI : ((q * Nat.gcd P d : ℕ) : ℤ) ∣ ((P * k : ℕ) : ℤ) := by
          exact_mod_cast hmul
        have hz : ((q * Nat.gcd P d : ℕ) : ℤ) ∣ S + (P : ℤ) * e := by
          have hsub := dvd_sub (dvd_mul_of_dvd_right hdI b)
            (dvd_mul_of_dvd_left hmI B)
          have hEq : b * (d : ℤ) - ((P * k : ℕ) : ℤ) * B = S + (P : ℤ) * e := by
            linarith only [hroot']
          rw [hEq] at hsub
          exact hsub
        have hbound : 2 * P ≤ q * Nat.gcd P d := by
          have hs := Nat.mul_le_mul_right (Nat.gcd P d) hqa
          nlinarith only [hPg, hs]
        have hboundI : (2 : ℤ) * P ≤ ((q * Nat.gcd P d : ℕ) : ℤ) := by
          exact_mod_cast hbound
        have hle : ((q * Nat.gcd P d : ℕ) : ℤ) ≤ |S + (P : ℤ) * e| := by
          apply Int.le_of_dvd hsmall.1
          rcases le_total 0 (S + (P : ℤ) * e) with hpos | hneg
          · simpa only [abs_of_nonneg hpos] using hz
          · simpa only [abs_of_nonpos hneg] using (dvd_neg.mpr hz)
        omega
      have hPk : 0 < P * k := by positivity
      have hnewS : |S + (P : ℤ) * e| < ((P * k : ℕ) : ℤ) := by
        have hkI : (2 : ℤ) ≤ k := by exact_mod_cast hk
        have hPI : (0 : ℤ) < P := by exact_mod_cast hP
        push_cast
        nlinarith only [hsmall.2, hkI, hPI]
      exact ih a d (P * k) q (S + (P : ℤ) * e) b
        ha hd hPk hq hqd hqa hnewnot hprod' hroot' hnewS hb

theorem no_source_path {a d q : ℕ} {b : ℤ}
    (ha : 0 < a) (hd : 0 < d) (hq : q.Prime)
    (hqd : q ∣ d) (hqa : 2 * a ≤ q) (hb : b ≠ 0) :
    ¬ SourcePath (a * d) (b * (d : ℤ)) := by
  intro path
  apply sourcePath_prefix_impossible path a d 1 q 0 b
    ha hd (by omega) hq hqd hqa
  · exact hq.not_dvd_one
  · simp
  · simp
  · norm_num
  · exact hb

#print axioms no_source_path

end ResearchCheckpoint.A277439.RoughMultiplier
