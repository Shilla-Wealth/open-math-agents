# A398769: global constraints and exact attacks on proposed lemmas

**The canonical conjecture remains unresolved. No counterexample was found.**
This round investigates the arbitrary-length gap rather than claiming that a
larger finite search proves the original statement. The exhaustive bound for
the full alphabet remains 24 digits.

## Results and their scope

| Result | Status and limitation |
|---|---|
| Sparse candidates satisfy `(L mod 6,j mod 42)` in `{(1,39),(3,3),(5,15)}` | Unrestricted Lean theorem; in particular `7` does not divide `j`. No assumption that `9` divides the digit sum is used. |
| With `t=gcd(L,j)` and `a=L/t`, a sparse candidate requires `t<10^9*a^2*(7+log a)^2` | Human proof using Chim's published explicit theorem. Effective for each fixed reduced ratio, but no bound when the degree `a` grows. |
| Coprime exponent pairs can have arbitrarily large `v_7(7*10^L-18*10^j-25)` | Elementary unrestricted construction. The examples deliberately have valuation less than `L-2`, so they are not counterexamples. |
| Proposed normalized inequality `2*v_3(A)<=s_10(A)-1`, for digits `{1,3}` | Exhaustively challenged for all digit sums through 81; no violation. The universal inequality is still unproved. |
| Five corrected fixed digit profiles at lengths 25, 51, 75 and 99 | Exact lattice certificates exclude all assignments within those profiles. They do not exclude every number of any of those lengths. |
| Full digit-count carry models | Exact model and positive-witness checks; numerical infeasibility and time limits are not certificates of absence. |

The [verification overview](verification/README.md) links the proofs, Lean
sources, independent auditors, and precise limitations. The root reviewer
independently rebuilt `SparseResidues.lean`, reran all ten lattice certificate
checks, rechecked all recorded diagnostic and solver witnesses, and checked
the analytic constants against the primary paper.

## The sparse branch still has a two-variable obstruction

The two-five, otherwise-seven family has

```text
F(L,j) = 7*10^L - 18*10^j - 25,
7^(L-2) | F(L,j),   L odd,   0<j<L.
```

The [degree-dependent bound](verification/global_sparse_degree_bound.md)
uses an algebraic root of `7X^a-18X^b-25`, a small Mahler-height bound, and
Chim's explicit two-logarithm estimate. Its degree dependence is retained,
not discarded: for coprime `L,j`, the resulting inequality gives no upper
bound on `L`.

The separate [coprime lifting construction](verification/coprime_lifts.md)
uses `L=84n^2+1`, `j=42n^2+42n+81`, Hensel lifting, and the Chinese remainder
theorem. For every fixed precision `K>=3`, it produces arbitrarily large
coprime pairs with exactly `v_7(F)=K`. Thus a bound depending only on the gcd
would be false. The needed comparison remains valuation versus total length.

## Exact challenge to the pure `{3,9}` route

Writing `N=3A` changes the alphabet to `{1,3}`. The proposed stronger bound

```text
2*v_3(A) <= s_10(A)-1
```

would exclude digit-product divisibility for every multidigit pure `{3,9}`
word. The [cost-balanced meet-in-the-middle search](theory/weighted_mitm.md)
tested all words of digit sum at most 81. Cost 81 alone represents
17,098,272,199,297 words. The split is disjoint and exhaustive; arithmetic
overflow bounds, reconstructed positive witnesses, and fourteen small cases
were independently checked. The large run is exact computation, not a Lean
proof or an independent enumeration of every complete word.

An immediate finite consequence is exclusion of odd multidigit pure
`{3,9}` product-divisible words through length 31. At odd length at most 31,
the normalized digit sum is an odd number at most 93; the only relevant
ones are odd multiples of nine, and the largest is 81. This restricted
consequence does not extend the full-alphabet bound beyond 24.

[Structural counterexamples](theory/structural_obstructions.md) identify
information that a proof must preserve: allowing coefficient 2 breaks the
inequality; grouping tokens loses an unfinished endpoint; full shifted
coefficient valuations can agree while the actual valuation differs; and
the local condition on the base alone is insufficient. None of those
counterexamples is a decimal `{1,3}` violation of the proposed bound.

## Independently certified lattice profiles

The preferred certificates end in `-full5.json`. They include the full
required five-adic suffix, including any factor of five in the digit sum.

| Length | Free positions | Free sevens | Assignments excluded |
|---:|---:|---:|---:|
| 25 | 17 | 8 | 24,310 |
| 25 | 17 | 9 | 24,310 |
| 51 | 29 | 8 | 4,292,145 |
| 75 | 45 | 14 | 166,871,334,960 |
| 99 | 61 | 20 | 6,236,646,703,759,395 |

In each profile the five and nine positions are fixed, and the free
positions receive threes and sevens with the stated count. The independent
auditor reconstructs the lattice, checks the integer basis transformation
and its determinant, and computes exact Gram determinant ratios. It does
not import LLL or SymPy. Three earlier certificates are valid but redundant
because of an elementary five-adic obstruction; they are retained as
research history and distinguished in the audit.

The [computational notes](computation/README.md) also record an exact-floor
repair confined to the LLL worker, all positive controls, numerical negative
results, and short homogeneous carry vectors that prevent a norm-only
argument from automatically covering every length.

## Reproduction and formal boundary

The relevant commands are in each subdirectory README. Large JSON
certificates may be losslessly packaged in the parent continuation archive;
run the parent's `restore_large_artifacts.py` before their verifiers.
Every restored byte is checked against its recorded SHA-256.

`verification/independent-round3-formal-audit.json` records the fresh root
build: two expected public declarations, pinned Lean 4.33.1 and mathlib
revision, standard axioms only, and the unchanged canonical source hash.
The analytic degree bound, coprime construction, and large searches are
not claimed as Lean-formalized. No canonical placeholder is imported as a
proof dependency, and no external solution submission was made.
