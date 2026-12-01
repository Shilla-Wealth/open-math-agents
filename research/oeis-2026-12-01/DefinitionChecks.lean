import OMAStatements.S_oeis_a277439
import OMAStatements.S_oeis_a398769
import OMAStatements.S_oeis_a401001
import Mathlib

/-!
Finite checks against the canonical definitions. These are not solutions to
the three infinite conjectures. They check recurrence conventions, auxiliary
claims, and known sequence terms.
-/

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000

namespace ResearchCheckpoint

open OMA.S_oeis_a277439

theorem c_value_1 : c 1 = (1 : ℚ) := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top]

theorem c_value_2 : c 2 = (2 : ℚ) := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1]

theorem c_value_3 : c 3 = (3 : ℚ) / 2 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2]

theorem c_value_4 : c 4 = (4 : ℚ) := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3]

theorem c_value_5 : c 5 = (5 : ℚ) / 6 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4]

theorem c_value_6 : c 6 = (6 : ℚ) := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5]

theorem c_value_7 : c 7 = (7 : ℚ) / 24 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6]

theorem c_value_8 : c 8 = (16 : ℚ) / 3 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7]

theorem c_value_9 : c 9 = (27 : ℚ) / 40 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8]

theorem c_value_10 : c 10 = (20 : ℚ) / 3 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9]

theorem c_value_11 : c 11 = (11 : ℚ) / 120 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10]

theorem c_value_12 : c 12 = (12 : ℚ) := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10, c_value_11]

theorem c_value_13 : c 13 = (13 : ℚ) / 42 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10, c_value_11, c_value_12]

theorem c_value_14 : c 14 = (56 : ℚ) / 5 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10, c_value_11, c_value_12, c_value_13]

theorem c_value_15 : c 15 = (135 : ℚ) / 224 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10, c_value_11, c_value_12, c_value_13, c_value_14]

theorem c_value_16 : c 16 = (64 : ℚ) / 5 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10, c_value_11, c_value_12, c_value_13, c_value_14, c_value_15]

theorem c_value_17 : c 17 = (85 : ℚ) / 2592 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10, c_value_11, c_value_12, c_value_13, c_value_14, c_value_15, c_value_16]

theorem c_value_18 : c 18 = (18 : ℚ) := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10, c_value_11, c_value_12, c_value_13, c_value_14, c_value_15, c_value_16, c_value_17]

theorem recurrence_at_five : c 5 = (5 : ℚ) / 6 := c_value_5

theorem recurrence_at_twenty : c 20 = (320 : ℚ) / 7 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10, c_value_11, c_value_12, c_value_13, c_value_14, c_value_15, c_value_16, c_value_17, c_value_18]

theorem recurrence_at_thirty_five : c 35 = (70 : ℚ) / 1377 := by
  rw [c]
  norm_num [Finset.prod_Icc_succ_top, c_value_1, c_value_2, c_value_3, c_value_4, c_value_5, c_value_6, c_value_7, c_value_8, c_value_9, c_value_10, c_value_11, c_value_12, c_value_13, c_value_14, c_value_15, c_value_16, c_value_17, c_value_18]

theorem digit_product_example :
    (Nat.digits 10 135).prod * (Nat.digits 10 135).sum ∣ 135 := by decide

theorem last_known_digit_sum_example :
    ∀ b : ℕ, 2 ≤ b → b ^ 2 ≤ 1650 →
      ¬ (Nat.digits b 1650).sum.Prime := by
  intro b hb hsq
  have hbound : b ≤ 40 := by nlinarith
  interval_cases b <;> decide

end ResearchCheckpoint

#print axioms ResearchCheckpoint.recurrence_at_five
#print axioms ResearchCheckpoint.recurrence_at_twenty
#print axioms ResearchCheckpoint.recurrence_at_thirty_five
#print axioms ResearchCheckpoint.digit_product_example
#print axioms ResearchCheckpoint.last_known_digit_sum_example
