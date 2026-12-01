import OMAResearch.A277439.ValuationKernel

/-!
Corollaries using the two extremal coefficients of P_4 and the checked
lower-strip identity. The coefficient values use controlled recurrence proofs.
The original conjecture remains unsolved.
-/

set_option maxHeartbeats 1500000
set_option maxRecDepth 10000

namespace ResearchCheckpoint.A277439

open OMA.S_oeis_a277439

theorem E_four_one : E 4 1 = 1 := by
  have h11 : E 1 1 = 1 := by
    rw [E_recurrence (by decide) (by decide)]
    norm_num
  have h21 : E 2 1 = -1 := by
    rw [E_recurrence (by decide) (by decide)]
    norm_num [Finset.sum_Icc_succ_top, kernelTerm, E_zero, h11]
  rw [E_recurrence (by decide) (by decide)]
  norm_num [Finset.sum_Icc_succ_top, kernelTerm, E_zero, h21]

theorem E_four_seven : E 4 7 = 1 := by
  have h11 : E 1 1 = 1 := by
    rw [E_recurrence (by decide) (by decide)]
    norm_num
  have h12 : E 1 2 = 0 := by
    rw [E_recurrence (by decide) (by decide)]
    norm_num
  have h23 : E 2 3 = -1 := by
    rw [E_recurrence (by decide) (by decide)]
    norm_num [Finset.sum_Icc_succ_top, kernelTerm, h11, h12]
  have h24 : E 2 4 = 0 := by
    rw [E_recurrence (by decide) (by decide)]
    norm_num [Finset.sum_Icc_succ_top, kernelTerm]
  rw [E_recurrence (by decide) (by decide)]
  norm_num [Finset.sum_Icc_succ_top, kernelTerm, h23, h24, h12]

theorem four_prime_minus_three_valuation {p : ℕ} [Fact p.Prime]
    (hp : 7 ≤ p) : padicValRat p (c (4 * p - 3)) = 1 := by
  have h := valuation_lower_strip (p := p) 4 (by omega) 1
    (by omega) (by omega) (by omega)
  rw [E_four_one] at h
  simpa only [show 4 * (p - 1) + 1 = 4 * p - 3 by omega] using h

theorem four_prime_plus_three_valuation {p : ℕ} [Fact p.Prime]
    (hp : 11 ≤ p) : padicValRat p (c (4 * p + 3)) = 1 := by
  have h := valuation_lower_strip (p := p) 4 (by omega) 7
    (by omega) (by omega) (by omega)
  rw [E_four_seven] at h
  simpa only [show 4 * (p - 1) + 7 = 4 * p + 3 by omega] using h

theorem four_prime_minus_three_nonfixed {p : ℕ} [Fact p.Prime]
    (hp : 7 ≤ p) : c (4 * p - 3) ≠ (4 * p - 3 : ℕ) := by
  have h := kernel_obstruction (p := p) (a := 4) (t := 1)
    (by omega) (by omega) (by omega) (by omega) (by omega)
    (by rw [E_four_one]; norm_num)
  simpa only [show 4 * (p - 1) + 1 = 4 * p - 3 by omega] using h

theorem four_prime_plus_three_nonfixed {p : ℕ} [Fact p.Prime]
    (hp : 11 ≤ p) : c (4 * p + 3) ≠ (4 * p + 3 : ℕ) := by
  have h := kernel_obstruction (p := p) (a := 4) (t := 7)
    (by omega) (by omega) (by omega) (by omega) (by omega)
    (by rw [E_four_seven]; norm_num)
  simpa only [show 4 * (p - 1) + 7 = 4 * p + 3 by omega] using h

end ResearchCheckpoint.A277439

#print axioms ResearchCheckpoint.A277439.E_four_one
#print axioms ResearchCheckpoint.A277439.E_four_seven
#print axioms ResearchCheckpoint.A277439.four_prime_minus_three_nonfixed
#print axioms ResearchCheckpoint.A277439.four_prime_plus_three_nonfixed
