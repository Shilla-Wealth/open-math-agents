import Mathlib.Data.Nat.ModEq

/-!
An additional unrestricted congruence filter for the two-5/all-other-7 branch.
This adapts the method of `TwoFives.no_small_sum` in the upstream reduction
`oeis-a398769.R1.H1.R1.lean`, extending its primes 11 and 13 to prime 37.
It does not prove that the sparse branch is empty.
-/

namespace A398769.Independent

/-- An odd sparse candidate with its second five at position `3 mod 6`
cannot be divisible by 37. -/
theorem sparse_not_dvd_thirty_seven {n j k : ℕ} (odd : n % 2 = 1)
    (ph : j = 6 * (j / 6) + 3)
    (value : 9*k + 25 + 18*10^j = 7*10^n) : ¬ 37 ∣ k := by
  have cycle : 10^6 ≡ 1 [MOD 37] := by decide
  have nz : ∀ r : Fin 6, r.val % 2 = 1 →
      (25+18*10^3) % 37 ≠ (7*10^r.val) % 37 := by decide
  intro pk
  have step (a : ℕ) : 10^a ≡ 10^(a%6) [MOD 37] := by
    have eg : a = 6*(a/6)+a%6 := by omega
    conv_lhs => rw [eg, pow_add, pow_mul]
    simpa using (cycle.pow (a/6)).mul_right (10^(a%6))
  have j3 : j % 6 = 3 := by omega
  have ja := step j
  rw [j3] at ja
  have b := (ja.mul_left 18).add_left 25
  have n0 := (Nat.modEq_zero_iff_dvd.mpr pk).mul_left 9
  rw [Nat.mul_zero] at n0
  have sum0 := n0.add (Nat.ModEq.refl (n := 37) (25+18*10^j))
  rw [Nat.zero_add, ← Nat.add_assoc, value] at sum0
  have ne := nz ⟨n%6, Nat.mod_lt _ (by decide)⟩ (by dsimp; omega)
  exact ne ((sum0.trans b).symm.trans ((step n).mul_left 7))

/-- The extra sum factor therefore cannot contain 37 either. -/
theorem sparse_sum_not_dvd_thirty_seven {n j k : ℕ} (odd : n % 2 = 1)
    (ph : j = 6 * (j / 6) + 3)
    (value : 9*k + 25 + 18*10^j = 7*10^n)
    (sum_divides : 7*n-4 ∣ k) : ¬ 37 ∣ 7*n-4 := by
  intro h
  exact sparse_not_dvd_thirty_seven odd ph value (h.trans sum_divides)

#print axioms sparse_not_dvd_thirty_seven
#print axioms sparse_sum_not_dvd_thirty_seven

end A398769.Independent
