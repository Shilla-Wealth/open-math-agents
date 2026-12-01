import OMAResearch.A277439.PrimeSquareValuation

/-! Partial divisor-closure consequences of the checked large-prime support theorem. -/
set_option maxHeartbeats 1000000

namespace ResearchCheckpoint.A277439
open OMA.S_oeis_a277439
open scoped BigOperators

/-- Below the prime-square threshold, divisors of an index next to a
multiple of the prime have zero valuation. This includes the upper boundary. -/
theorem valuation_divisor_of_large_prime_neighbor_zero {p h m d k : ℕ}
    [Fact p.Prime] (hp3 : 3 ≤ p) (hk2 : 2 ≤ k)
    (hprod : k * d = m) (hnear : Neighbor p h m) (hbound : m + 1 ≤ p ^ 2) :
    padicValRat p (c d) = 0 := by
  have hp : p.Prime := Fact.out
  rcases hnear with hnear | hnear
  · by_cases hedge : p * h = p ^ 2
    · have hm : m = p ^ 2 - 1 := by omega
      apply valuation_divisor_prime_square_sub_one_zero hp3 hk2
      omega
    · by_contra hv
      apply not_support_child_of_multiple (h := h) (d := d) (q := k)
        hp hp3 hk2 _ _ (valuation_support hv)
      · right
        omega
      · omega
  · by_contra hv
    apply not_support_child_of_multiple (h := h) (d := d) (q := k)
      hp hp3 hk2 _ _ (valuation_support hv)
    · left
      omega
    · omega

/-- Taking the complete proper-divisor product introduces no coordinate
at this neighboring large prime. -/
theorem valuation_properDivisorProduct_of_large_prime_neighbor_zero
    {p h m : ℕ} [Fact p.Prime] (hp3 : 3 ≤ p)
    (hnear : Neighbor p h m) (hbound : m + 1 ≤ p ^ 2) :
    padicValRat p (properDivisorProduct m) = 0 := by
  rw [properDivisorProduct, valuation_product _ _ (by
    intro d hd
    exact c_ne_zero (Nat.pos_of_mem_properDivisors hd))]
  apply Finset.sum_eq_zero
  intro d hd
  exact valuation_divisor_of_large_prime_neighbor_zero hp3
    (Nat.one_lt_div_of_mem_properDivisors hd)
    (Nat.div_mul_cancel (Nat.mem_properDivisors.mp hd).1) hnear hbound

/-- The valuation of the full divisor product is the top term's valuation. -/
theorem valuation_fullDivisorProduct_of_large_prime_neighbor
    {p h m : ℕ} [Fact p.Prime] (hp3 : 3 ≤ p) (hm : 0 < m)
    (hnear : Neighbor p h m) (hbound : m + 1 ≤ p ^ 2) :
    padicValRat p (∏ d ∈ m.divisors, c d) = padicValRat p (c m) := by
  rw [valuation_product _ _ (by
    intro d hd
    exact c_ne_zero (Nat.pos_of_mem_divisors hd)),
    ← Nat.insert_self_properDivisors (Nat.ne_of_gt hm),
    Finset.sum_insert Nat.self_notMem_properDivisors]
  have hz : (∑ d ∈ m.properDivisors, padicValRat p (c d)) = 0 := by
    rw [← valuation_product _ _ (by
      intro d hd
      exact c_ne_zero (Nat.pos_of_mem_properDivisors hd))]
    exact valuation_properDivisorProduct_of_large_prime_neighbor_zero hp3 hnear hbound
  rw [hz, add_zero]

/-- A neighboring large-prime obstruction survives passage to all divisors. -/
theorem valuation_fullDivisorProduct_large_prime_negative
    {p h m : ℕ} [Fact p.Prime] (hp3 : 3 ≤ p) (hm : 0 < m) (hh : 2 ≤ h)
    (hnear : Neighbor p h m) (hbound : m + 1 ≤ p ^ 2) :
    padicValRat p (∏ d ∈ m.divisors, c d) < 0 := by
  rw [valuation_fullDivisorProduct_of_large_prime_neighbor hp3 hm hnear hbound]
  exact large_prime_negative_of_three_le hp3 hh hnear hbound

/-- For a prime power, adjoining the next proper divisor adds exactly its valuation. -/
theorem valuation_prime_power_product_succ {p q : ℕ} [Fact p.Prime]
    (hq : q.Prime) (j : ℕ) :
    padicValRat p (properDivisorProduct (q ^ (j + 1))) =
      padicValRat p (c (q ^ j)) + padicValRat p (properDivisorProduct (q ^ j)) := by
  have hs (k : ℕ) : padicValRat p (properDivisorProduct (q ^ k)) =
      ∑ i ∈ Finset.range k, padicValRat p (c (q ^ i)) := by
    rw [properDivisorProduct, valuation_product _ _ (by
      intro d hd
      exact c_ne_zero (Nat.pos_of_mem_properDivisors hd)),
      Nat.properDivisors_prime_pow hq k, Finset.sum_map]
    rfl
  rw [hs (j + 1), hs j, Finset.sum_range_succ]
  ring

/-- A large prime at the top proper power cannot cancel against earlier powers. -/
theorem valuation_prime_power_product_large_prime_negative
    {p q h j : ℕ} [Fact p.Prime] (hp3 : 3 ≤ p) (hq : q.Prime)
    (hh : 2 ≤ h) (hnear : Neighbor p h (q ^ j)) (hbound : q ^ j + 1 ≤ p ^ 2) :
    padicValRat p (properDivisorProduct (q ^ (j + 1))) < 0 := by
  rw [valuation_prime_power_product_succ hq j,
    valuation_properDivisorProduct_of_large_prime_neighbor_zero hp3 hnear hbound,
    add_zero]
  exact large_prime_negative_of_three_le hp3 hh hnear hbound

/-- Conditional exclusion against the original canonical recurrence. -/
theorem prime_power_neighbor_large_prime_obstruction
    {p q h j n : ℕ} [Fact p.Prime] (hp3 : 3 ≤ p) (hq : q.Prime)
    (hh : 2 ≤ h) (hnear : Neighbor p h (q ^ j)) (hbound : q ^ j + 1 ≤ p ^ 2)
    (hn : 2 < n)
    (hpair : (n - 1 = q ^ (j + 1) ∧ (n + 1).Prime) ∨
      (n + 1 = q ^ (j + 1) ∧ (n - 1).Prime)) : c n ≠ n := by
  apply prime_neighbor_product_obstruction (p := p) hn _ hpair
  have hv := valuation_prime_power_product_large_prime_negative hp3 hq hh hnear hbound
  omega

#print axioms valuation_divisor_of_large_prime_neighbor_zero
#print axioms valuation_properDivisorProduct_of_large_prime_neighbor_zero
#print axioms valuation_fullDivisorProduct_of_large_prime_neighbor
#print axioms valuation_fullDivisorProduct_large_prime_negative
#print axioms valuation_prime_power_product_succ
#print axioms valuation_prime_power_product_large_prime_negative
#print axioms prime_power_neighbor_large_prime_obstruction

end ResearchCheckpoint.A277439
