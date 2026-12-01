# Lean verification: unrestricted auxiliary results for A398769

## Scope

**The original conjecture is not proved or disproved.** These files establish
two unrestricted structural results and identify the exact remaining formal
gap. An additional unrestricted congruence filter excludes a factor 37 in
the sparse branch. There is no change to `statements/oeis-a398769.lean`.

1. Every hypothetical counterexample is a **primitive decimal word**: its
   entire digit string cannot consist of repeated copies of a shorter word.
   In fact the proof needs only divisibility by the digit product once the
   alphabet is `{3,5,7,9}` and the length is odd.
2. Among the cyclic rotations of any odd word over this alphabet, at most
   **two offsets** yield a value divisible by nine times the digit product.
   There is at most **one** if `L^2 * 10^L <= P^2`. Any word with such an
   offset is primitive. This proves the exact proposition
   `OMA.R_oeis_a398769_R1_H2_R1.H1` of the saved upstream reduction.

The second result still permits one eligible primitive number, so it cannot
by itself establish the original conjecture.

## Files and theorem map

| File | Main checked theorem | Meaning |
|---|---|---|
| `Repetition.lean` | `no_proper_odd_repetition` | Product divisibility is impossible for a proper odd repetition over `{3,5,7,9}`. |
| `Repetition.lean` | `candidate_is_primitive` | The original target's assumptions, together with absence of digit 1, imply that every repeated-block representation has repetition count 1. |
| `../theory/Growth.lean` | `rotation_growth` | `L^3 * 10^L <= 27^L` for all `L >= 5`. |
| `../theory/SparseFilters.lean` | `sparse_not_dvd_thirty_seven`, `sparse_sum_not_dvd_thirty_seven` | An odd sparse candidate with its second 5 at position `3 mod 6` is not divisible by 37, and therefore neither is its digit sum when that sum divides the value. |
| `RotationBounds.lean` | `necklace_filter_bound` | The exact rotation-count and Boolean primitivity statement of upstream H1. |
| `UpstreamBridge.lean` | `upstream_necklace_H1` | Lean checks the preceding theorem against the imported, unchanged upstream H1 definition. |
| `UpstreamBridge.lean` | `remaining_targets_suffice` | A conditional theorem: the two explicitly named unproved propositions below imply the canonical target. |

All these theorem names are in namespace `A398769.Independent`.

## Why repetition is excluded at every length

Let a block have value `A`, odd length `m`, and digit product `P`. Repeating
it an odd number `r >= 3` of times gives

```
N = A * C,   C = 1 + 10^m + ... + 10^(m(r-1)),   product(N) = P^r.
```

The proof establishes the exact 3-adic identity `v3(C) = v3(r)` by the
lifting-the-exponent theorem. Also, neither 5 nor 7 divides `C`: the
5-adic assertion follows from the constant term, while the 7-adic assertion
uses the fact that no odd power of 10 is 1 modulo 7.

Every prime divisor of `P` is 3, 5, or 7. Consequently,

```
P^r | N  implies  P^r | A*r.
```

When `m >= 2`, the inequalities `P >= 3^m`, `A < 10^m`, and
`r*10^m < 3^(m*r)` contradict that divisibility. For `m = 1`, the block has
value and product equal to a single digit `d >= 3`; the contradiction is
`r*d < d^r`. Both inequalities are proved by induction in Lean.

The file also separately proves the precise necessary valuation bounds for
any repeated candidate:

```
r*v3(P) + v3(S) <= v3(A),
r*v7(P) + v7(r) + v7(S) <= v7(A)   (odd m and odd r).
```

These statements have no upper limit on `m` or `r`.

## Why the cyclic rotation bound holds

For a word of odd length `L`, put

```
M = 9P,   g = gcd(M, 10^L - 1),   Q = M/g.
```

Lean proves `g | 9L`, hence `P <= LQ`. If two eligible offsets have a
positive cyclic gap of `j` positions, the intervening decimal block `B`
satisfies `Q | B`. Its digits are positive, so

```
Q <= B < 10^j.
```

Three good offsets would give three such gaps adding to `L`, hence
`Q^3 < 10^L`. But `P >= 3^L` and the proved growth inequality give the
opposite bound for every `L >= 5`. The remaining odd lengths 1 and 3 are
checked directly in the kernel, covering all four single digits and all
64 three-digit words.

Likewise, two good offsets give `Q^2 < 10^L`; this contradicts
`L^2*10^L <= P^2` and `P <= LQ` when the stronger product bound applies.

The Boolean primitivity conclusion follows without assuming that rotation
values are distinct. A nonzero rotational period of an odd word, together
with one good offset, produces three distinct good offsets. The bound of
two excludes that possibility.

## What remains unproved

The additional prime-37 filter is proved for arbitrary length using the
period of powers of 10 modulo 37. It extends the same style of necessary
conditions in the saved sparse upstream reduction. This removes some
lengths from consideration but leaves the sparse branch unproved.

`remaining_targets_suffice` takes the following two propositions as explicit
**parameters**, and proves that together they imply the original target:

- `OMA.R_oeis_a398769_R1.H1`: exclusion of the surviving sparse case with
  exactly two digits 5 and all other digits 7.
- `OMA.R_oeis_a398769_R1_H2_R1.H2`: exclusion of the remaining eligible
  primitive mixed-digit necklaces after the full digit-product-times-sum
  test and the existing necessary conditions.

Neither parameter is assumed as a new axiom or represented as a proved
theorem. The conditional theorem's conclusion is written literally as

```lean
∀ k : ℕ, k % 2 = 1 →
  (Nat.digits 10 k).prod * (Nat.digits 10 k).sum ∣ k →
  1 ∈ Nat.digits 10 k
```

It is a precise statement of the remaining work, not a complete solution.

## Reproduction and dependency audit

Use Lean **4.33.1** and mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`, as in the checkpoint. Prepare the
repository's Lean project using its existing setup instructions, then run:

```sh
python check_formal.py --project /absolute/path/to/prepared/lean/project --lean /absolute/path/to/lean
```

The script copies the exact saved sources into a fresh temporary build
directory. Before compilation it verifies the pinned SHA-256 hashes of
the canonical statement and original reduction from the checkpoint. It
compiles the unchanged canonical statement and upstream
reductions, followed by the new proofs and the exact type bridge. It does
not modify the prepared Lean project. It records source SHA-256 hashes,
compiler outcomes, and every requested theorem-dependency report in
`formal-audit.json` and `formal-check.log`.

The unified successful run compiles eight modules and audits 21 theorem
dependency reports, including both prime-37 filter theorems.

The canonical source retains its upstream placeholder. The proof dependency
audit is the relevant safeguard: every audited new theorem depends only
on the standard Lean axioms `propext`, `Classical.choice`, and `Quot.sound`
(some use fewer). None depends on `sorryAx`, an added axiom, `native_decide`,
or the unproved canonical `main` theorem.

The source files use selective Mathlib imports so the check does not need
to load the whole library.

## Provenance

The rotation-count target comes from the upstream reduction saved at
`../upstream/oeis-a398769.R1.H2.R1.lean`; it is not a weakened replacement
for the canonical conjecture. The human arguments are also recorded in
`../theory/primitive_words.md` and `../theory/rotation_spacing.md`.
No claim of originality or external acceptance is made.

The 3-adic lifting step uses mathlib's proved `padicValNat.pow_sub_pow`
in [NumberTheory/Multiplicity.lean](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/Multiplicity.lean).
