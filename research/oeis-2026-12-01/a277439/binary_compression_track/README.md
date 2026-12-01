# Binary compression: a finite obstruction that uses integrality

Date: 1 December 2026. **The original A277439 conjecture and unrestricted
binary odd nonintegrality remain open.** No counterexample was found.
No consecutive prefix was enlarged.

This track excludes two precise compression mechanisms by exact integer
certificates. The second certificate needs rounding and a binary case
split. It therefore supplies a concrete finite example of the additional
information missing from the known feasible box-plus-valuation LP.

## 1. The saved positive odd relation cannot be compressed inside its support

Let T be the 31 odd indices in the saved positive unit relation:

    19,29,47,61,83,99,131,163,165,179,181,187,223,235,251,261,
    323,325,333,337,339,357,445,451,483,501,611,667,669,675,723.

**Exact finite theorem.** Every nonempty subset A of T has a nonintegral
product of its c-values. This covers all binary subsets of this support,
including every threshold or bit-layer compression of its multiplicities.
It does not cover arbitrary additional indices.

Write x_n in {0,1} for the selected terms. If the product were integral,
each prime-valuation sum would be nonnegative. For a particular prime p,
a negative coefficient at n cannot be selected when its absolute value
exceeds the sum of all remaining positive coefficients in that row.
This is an exact consequence of x_n being binary, not a real-cone test.

Four rounds give the following eliminations. Entries in the same round
are eliminated using the support at the start of that round.

| Round | Eliminated indices | Prime | Negative demand per indicated term | Available positive capacity |
| --- | --- | --- | ---: | ---: |
| 1 | 611 | 61 | 2 | 1 |
| 1 | 669 | 67 | 2 | 1 |
| 2 | 445, 667 | 37 | 3 | 2 |
| 3 | 179, 357 | 89 | 1 | 0 |
| 4 | 235 | 59 | 1 | 0 |

For example, the original 67-row is x_667-2*x_669. Since x_667<=1,
nonnegativity forces x_669=0. The 61-row similarly forces x_611=0.

There are 24 columns left. The nonnegative integer prime weights in
`support_capacity_certificate.json` give a weighted valuation at most -1
on **each** of these columns. Hence every nonempty nonnegative combination
of the remaining columns has negative weighted valuation. Since all prime
weights are nonnegative, its product cannot be integral. This completes
the finite proof.

The displayed argument uses seven binary eliminations and one exact
linear separator. An earlier independent Boolean enumeration within the
same 31-column support used 36 binary branches and 37 contradiction
leaves; it is saved in `support_boolean_certificate.json`. It is not
needed for the shorter certificate.

## 2. A genuinely multi-block compression attempt is also excluded

Fix the seed {99}. Allow any collection of the following repair blocks:

- All 732 pairs {p,2p-1} and {p,2p+1}, where p is an odd prime and
  both indices are at most 5001.
- The 30 singleton blocks {n}, n in T excluding 99.

Blocks must be pairwise disjoint and avoid the seed. This last condition
does not remove a companion pair here: 99 has no odd prime companion.
The full block pool has 762 elements. A selected pair always denotes the
product of the two distinct canonical c-values; recursive companion
choices are allowed whenever their index sets remain disjoint.

**Exact finite theorem.** No such collection makes

    c(99) * product_(selected blocks B) product_(n in B) c(n)

an integer.

This pool differs from the previous fixed-{83,165} capacity certificate.
In particular, the present LP relaxation is provably feasible: divide
the saved positive relation by its largest multiplicity 8906678027,
which occurs at 99. Assign these rational coefficients to the singleton
blocks, keep the seed coefficient 1, and give every companion block
coefficient zero. Every valuation then vanishes and every index capacity
is respected. Thus no ordinary linear infeasibility certificate can
exclude this instance using its original constraints alone.

### The exact binary rounding rule

Use a binary variable y_j for each allowed block. Every prime gives an
integer inequality

    sum_j a_j*y_j >= b,

where a_j is the valuation of block j and b is minus the seed valuation.
Disjointness gives one inequality sum_(j containing n) y_j <= 1 for each
index n.

For an integer k>=2, write a_j=k*q_j+r_j with 0<=r_j<k, and choose a set
J of columns with r_j>0. Define

    a'_j = floor(a_j/k)   for j in J,
           ceil(a_j/k)    otherwise,
    b'   = ceil((b - sum_(j in J) r_j)/k).

Then sum_j a'_j*y_j >= b' is valid for every binary solution. Indeed,
rounding up cannot reduce the left side, while rounding down in J loses
at most sum_J r_j/k because 0<=y_j<=1. The resulting left side is an
integer, so the lower bound can be rounded up. This proof also covers
negative original coefficients through Euclidean remainders.

The final certificate uses just eight such cuts, each derived directly
from one original prime row:

| Prime row | k | Blocks rounded down |
| ---: | ---: | --- |
| 73 | 2 | {577,1155} |
| 19 | 4 | {19}, {323}, {723} |
| 19 | 5 | {19}, {323}, {723} |
| 163 | 2 | {163} |
| 19 | 4 | {323}, {339}, {723} |
| 83 | 3 | {333} |
| 181 | 2 | {723} |
| 179 | 2 | {357} |

### One binary case split closes the proof

The certificate splits only on whether singleton {323} is selected.
This index appears in no companion pair in the pool, so the split is
also exactly whether the term c(323) is present.

In each case the certificate forms a nonnegative integer weighted sum
of prime inequalities, capacity inequalities, the eight valid rounding
cuts, and the selected case inequality. It obtains

    sum_j C_j*y_j >= L.

Since 0<=y_j<=1, the same left side is at most sum_j max(C_j,0).
The independently recomputed strict bounds are:

| Case | Required lower bound L | Available upper bound | Contradiction margin |
| --- | ---: | ---: | ---: |
| 323 absent | 761 | 124 | 637 |
| 323 present | 271 | 268 | 3 |

Both cases are impossible. All weights, all 762 columns, the eight cut
descriptions, and the case split are saved in
`seed99_capacity_certificate.json`.

## 3. Independent exact verification

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/binary_compression_track/verify_certificates.py
```

The verifier uses only Python's standard library and exact integers.
It imports no numerical optimizer or discovery code. It independently
rebuilds canonical valuation vectors by smallest-prime-factor source
factorization and forward proper-divisor propagation. Discovery used
memoized trial-divisor recursion instead. The verifier reconstructs the
declared pool, rechecks the original positive unit relation, checks all
capacity eliminations, reconstructs each rounding cut, and checks both
weighted contradictions. Its output is `certificate_checks.json`.

These are exact finite computational certificates, not Lean theorems or
an interval verification of A277439. The verifier must not be described
as checking all binary sets through 5001.

Optional discovery commands, requiring SciPy, are:

```sh
python research/oeis-2026-12-01/a277439/binary_compression_track/companion_compression_attempt.py --seconds 75
python research/oeis-2026-12-01/a277439/binary_compression_track/rounded_capacity_proof.py --seconds 90
python research/oeis-2026-12-01/a277439/binary_compression_track/branch_certificate_search.py --seconds 90
```

The initial MILP reported infeasibility after one node. That status is
only a discovery observation. The subsequent cut search generated 331
valid cuts without itself closing the LP. A single binary split then
produced exact leaf certificates; only eight of the cuts were needed,
and the delivered certificate discards the others. The proof rests on
the exact verifier, independently of the numerical solver's conclusion.

## 4. What this changes, and what it does not

The saved positive unit relation cannot be made binary by taking any
subset of its support. Its maximal-multiplicity seed 99 also cannot be
repaired by any disjoint collection from the declared companion pool and
the other saved-support singletons. These are stronger exclusions than
testing bit layers or one additional block.

The second result shows that exact rounding and a binary case split can
close a finite instance whose original LP relaxation is explicitly
feasible. It does not provide a uniform rule for arbitrary primes or
arbitrary odd index sets. New singleton indices, different fixed seeds,
or other structures may evade this certificate. The full binary problem
through 5001 and the unrestricted original conjecture remain unresolved.
