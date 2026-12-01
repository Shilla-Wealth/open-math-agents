# OEIS research checkpoint — 1 December 2026

This branch records an ongoing research attempt on A277439, A398769 and
A401001. **None of the three unrestricted conjectures has been solved by
this work.** The computational results are exact-arithmetic experiments,
with the independent checks described below; they are not Lean certificates
for the full searched ranges. No claim is made that these finite bounds are
new relative to all prior research.

## Results

| Target | Work completed | What remains |
| --- | --- | --- |
| [A277439](https://lefttosolve.com/p/oeis-a277439) | **Six Lean-verified modules, including the unrestricted global valuation identity, two large-input certificates, and the 4p±3 families**; reviewed 20p±14/16 families; consecutive scan through 100,000,000 | Prove a global obstruction in the remaining small-prime-factor case |
| [A398769](https://lefttosolve.com/p/oeis-a398769) | No counterexample through 23 decimal digits, also excluding 24 digits by parity; the 5/7-only branch checked through 10,000,000 digits | A bound valid for arbitrary digit length |
| [A401001](https://lefttosolve.com/p/oeis-a401001) | Exhaustive scan through 100,000,000, plus 1,005,879 selected structured candidates up to 10^18; no counterexample | A structural obstruction or a counterexample outside the tested sets |

The structured A401001 search is not exhaustive through 10^18 and overlaps
the ordinary scan. The 5/7-only A398769 bound does not apply to the mixed
3/9 branch.

## Most promising mathematical development

For A277439, write the rational recurrence as

    c(n) = n / (D(n-1) D(n+1)),
    D(m) = product of c(d) over divisors 1 < d < m of m.

A Lean-checked theorem establishes the following special case: if a composite
neighbor of n has a prime divisor p with p^2 >= n+1, then c(n) != n.
The source is [LargePrime.lean](a277439/LargePrime.lean). It uses the canonical
recurrence and covers both equality at the square threshold and p=2. Its
principal theorem has only the standard Lean axioms `propext`,
`Classical.choice`, and `Quot.sound`; it does not depend on the unproved
canonical `main` theorem or on `sorryAx`.

The [proof guide](a277439/formal_proof_guide.md) explains the checked
divisor-count induction. The original divisor-path argument is in
[large_prime_lemma.md](a277439/large_prime_lemma.md), with a boundary review in
[independent_review.md](a277439/independent_review.md).

More explicitly, when n=ph+epsilon, h>=2, epsilon is -1 or +1, and
n+1<=p^2, write h=2^a u with u odd. The argument yields

    v_p(c(n)) = -((floor(a/2)+1) tau(u) - indicator(a is even)) < 0.

This exact closed-form formula was reviewed and checked against two
independently implemented finite recurrences. **The Lean proof establishes
the valuation bound and non-equality directly; it does not formalize this
closed-form formula.** No claim of originality or external peer review is
made.

The two-valuation scan suggests a stronger sufficient lemma: outside twin
prime centers, the exponents of 2 and 3 in n/c(n) are never both zero. It
holds through 100,000,000 but remains an unproved universal conjecture.
An independently implemented squareclass homomorphism certifies that every
non-twin denominator product through 10,000,000 is nonsquare. Nonzero images
are deterministic certificates of nonsquareness; the searched range is not
a universal proof or a Lean-certified computation.

The targeted continuation excluded every input between 10^8 and 10^18 for
which both neighbors use only primes at most 47: there are 84 such inputs
in that range. A separate Pell family added 13 inputs. **All 97 selected
inputs are now excluded**, including 202,605,639,573,839,043. This does not
verify every integer below that largest input.

Three targets that exceeded the original low-prime recursion budget were
resolved by a new support-pruned evaluator, then independently verified by
a small signed-path kernel and exhaustive trial-division primality checks.
See [the three witnesses and review](a277439/sparse_witness_review.md) and
[completed target summary](a277439/completed_large_target_summary.json).

Two of those individual large witnesses now have complete Lean proofs in
[EfficientValuation.lean](a277439/EfficientValuation.lean):
5,964,153,172,084,899 and 202,605,639,573,839,043. The module proves the
chosen primes with Lucas certificates, reduces the valuation formula to
one kernel coefficient for each input, and proves c(n)!=n without an
unproved primality assumption. The [certificate notes](a277439/efficient_valuation_notes.md)
and [standalone log](a277439/efficient-valuation-check.log) record the
exact scope and standard-only axiom audit. These are two individual
formal certificates; the remaining selected-input computations retain
their earlier exact-arithmetic status.

The universal lower-strip identity is now checked in
[ValuationKernel.lean](a277439/ValuationKernel.lean), with an
[independent review](a277439/independent-track/kernel_review.md). It expresses
v_p(c(a(p-1)+t)) by a small integer kernel E(a,t), under explicit bounds.
For odd a, [KernelParity.lean](a277439/KernelParity.lean) proves that the
kernel's contributing terms cannot cancel: one nonzero child suffices.
Both developments use only the standard Lean axioms. They do not establish
that every unresolved n admits such a prime witness.

Further [mathematical notes](a277439/h2_formal_notes.md) give reflected
formulas and exclude the family with one prime-cube neighbor and one prime
neighbor. Those additional arguments remain **not Lean-verified**; their
scope is separated from the checked modules.

The subsequently derived [global coefficient formula](a277439/power_neighbor_track/README.md)
expresses every prime valuation as a finite sum of the same universal
coefficients over all prime-power sources and all possible bands. Its
[independent review](a277439/independent-track/global_kernel_review.md)
checks the full path correspondence, including overlapping bands and prime
2. The unrestricted identity is now also proved in
[GlobalValuation.lean](a277439/GlobalValuation.lean). The standalone compiler
exited 0, and all six printed axiom dependencies are exactly the standard
three axioms; see the [build notes](a277439/global_valuation_build_notes.md)
and [compiler log](a277439/global-valuation-check.log). This identity does
not by itself prove that one prime coordinate must survive cancellation.

A new [weighted-kernel theorem](a277439/kernel_polynomial_track/WEIGHTED_KERNEL.md)
proves a sign and magnitude bound for each entire Laurent coefficient
polynomial at every positive real argument. Its
[independent review](a277439/kernel_polynomial_track/INDEPENDENT_REVIEW.md)
gives an explicit expansion with nonnegative integer coefficients in the
independent weight increments. This is a reviewed written result, not a
Lean proof or a fixed-index noncancellation theorem. A separate
[affine-lift argument](a277439/affine_descent_track/README.md) identifies
protected root multiplicities and precisely exhibits why its real-variable
specialization argument fails.

The subsequent [coefficient argument](a277439/kernel_polynomial_track/coefficient_bridge.md)
finds the exact support endpoints and a region where coefficients cannot
cancel. It proves that **c(20p-16), c(20p-14), c(20p+14), and c(20p+16)
are nonintegral for every prime p**. For p>=29 the p-valuation is exactly
-1. The 36 smaller cases have explicit exact certificates checked by a
separate original-recurrence implementation. The
[independent family review](a277439/kernel_polynomial_track/FAMILY20_INDEPENDENT_REVIEW.md)
gives a short self-contained coefficient proof and exhibits H2 index 594.
These four families are written proofs, not additional Lean theorems.

The two families in [ExtremalFamilies.lean](a277439/ExtremalFamilies.lean)
are Lean-checked: **c(4p-3)!=4p-3 for every prime p>=7**, and
**c(4p+3)!=4p+3 for every prime p>=11**. Each has p-valuation one while p
does not divide its index. The [standalone log](a277439/extremal-families-check.log)
records exit 0 and the standard-only axiom audit.

Using that formula, a further [reviewed proof](a277439/independent-track/quadratic_family.md)
excludes **both n=2p^2-1 and n=2p^2+1 for every prime p**. For odd p, every
minus instance lies in the residual H2 class; only part of the plus family
does. The independent exact checks cover both signs for 37 primes and
2,816 auxiliary coefficient identities. The infinite conclusions rest on
the written proofs, not those finite checks. These family proofs have not
yet been formalized in Lean.

A separate [power-neighbor search](a277439/power_neighbor_track/README.md)
excluded 160 selected prime-power cases and left 46 eligible cases
unprocessed. It found additional exact cancellations of the original
neighbor primes, then certified non-equality using other primes. Its counts
must not be added to the earlier 97 as if the datasets were disjoint.

## Evidence and reproduction

- **A277439:** [argument](a277439/large_prime_lemma.md),
  [checked Lean proof](a277439/LargePrime.lean),
  [proof guide](a277439/formal_proof_guide.md),
  [independent review](a277439/independent_review.md),
  [scalar sieve](a277439/two_valuations.cpp),
  [scan output](a277439/scan_10000000.txt), and
  [direct rational cross-check](a277439/crosscheck.py), and
  [independent 100-million continuation](a277439/independent-track/README.md).
  The [large-input search](a277439/independent-track/LARGE_SEARCH.md),
  [sparse evaluator](a277439/sparse_prime_witness.py), and
  [independent sparse review](a277439/sparse_witness_review.md) cover the
  selected large targets.
- **A398769:** [complete methods and audit](a398769/README.md),
  [C++ search](a398769/search.cpp),
  [independent Python algorithms](a398769/audit.py), and
  [results](a398769/results.json).
- **A401001:** [complete methods and limitations](a401001/RESULTS.md),
  [search](a401001/search.cpp), and [summary](a401001/summary.json).

For A277439, run these commands from its subdirectory:

```sh
g++ -O3 -std=c++17 two_valuations.cpp -o two_valuations
./two_valuations 10000000 . > scan_10000000.txt
python crosscheck.py
python probe.py 50000
python verify_large_prime_formula.py
python independent_formula_check.py
```

The generated state.pickle is a disposable local intermediate. Load only
the state generated by the supplied probe, not an untrusted pickle. The
large-prime comparison uses exact prime-exponent vectors; floating-point
logarithms in probe.py are diagnostic only and do not determine its result.

The A398769 and A401001 subdirectories contain their own reproduction
commands. Compiled binaries and the generated million-item candidate list
are omitted; the scripts recreate them.

## Formal verification environment

The environment prepared for this attempt uses:

- Lean 4.33.1, release commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`.
- Formal Conjectures at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`.
- Mathlib at `0df444a360eaa60ab8c11dca51a86af692955474`.
- Canonical problem statements copied from this fork's base commit
  `f913553d166da39d9f2aab5fe8043c759ffb6905`.

[DefinitionChecks.lean](DefinitionChecks.lean) contains only small checks
against those canonical definitions. These checks are separate from the
general theorem in LargePrime.lean and the much larger computational scans.
The final compiler and axiom output is recorded in [lean-check.log](lean-check.log).

To run the checks, prepare the pinned project as described in the repository's
VERIFY.md, stage the three canonical statements as OMAStatements modules,
build those modules, and run `lake env lean` on DefinitionChecks.lean. The
canonical target modules themselves contain the venue's unproved `main`
declarations; successful auxiliary checks must not depend on those declarations
or on `sorryAx`.

For the A277439 proof modules, after preparing the pinned project and placing
Lean 4.33.1 on PATH, run
`bash research/oeis-2026-12-01/a277439/verify_lean.sh` from the repository.
The script stages the canonical statement and builds LargePrime,
ValuationKernel, KernelParity, GlobalValuation, EfficientValuation, and
ExtremalFamilies in dependency order, printing their axiom audits. It does
not require an OMAResearch library entry in the Lake file. The first three
modules passed the original full script; each of the three later modules
passed its own standalone compile. The revised six-module script has not
been rerun as one job.

## Next research priority

Focus on composite neighbors whose prime factors all lie below sqrt(n+1).
The full target has not been proved. Preserve the distinction
between a checked lemma, a numerical pattern and a complete solution.
Recheck the upstream repository for new work before preparing a submission.

The remaining class is not empty; n=26 already lies in it. Even a proof that
all tested cases work does not supply the missing assertion for arbitrary
n. Exact failed-route examples and the remaining mathematical gap are
recorded in [H2 notes](a277439/h2_formal_notes.md),
[series and structural notes](a277439/theory/square_boundary_and_series.md),
and [the dependency-prime bound probe](a277439/closure_bound_notes.md).
The [odd-sector analysis](a277439/odd_sector_track/README.md) and
[fresh independent assessment](a277439/fresh_global_notes.md) record further
global deductions and explicit failures of proposed noncancellation rules.
A [focused H2 falsification attempt](a277439/odd_sector_track/h2_falsification/README.md)
found 11 antiparallel sector pairs through 100,000,000, all already in H1.
This leaves H2-only sector separation as an unproved candidate. The concise
[research state](a277439/RESEARCH_STATE.md) identifies the exact outstanding gap.

The later [H2 proof attempt](a277439/odd_sector_track/h2_separation_attempt.md)
derives the exact remaining scalar nonvanishing question and rejects several
gcd and sign shortcuts. In particular, a separately verified
[example at 59,562](a277439/independent-track/balanced_h2_falsification.md)
refutes the fixed determinant sign even in the residue class 0 modulo 6.
It does not refute the original conjecture. The
[quotient-2 elimination](a277439/independent-track/dyadic_elimination.md)
is an exact recurrence transformation, but does not preserve the neighboring
pair needed for descent. A further
[arithmetic attempt](a277439/fresh_arithmetic_attempt.md) gives exact local
squareclass and cofactor identities, while demonstrating why source norm
obstructions can disappear after recursive corrections. Its finite test
through one million supplies no global proof. An
[independent arithmetic audit](a277439/fresh_arithmetic_review.md) validates
the local encodings, all 120 saved survivor squareclasses, and all 360
full Hilbert pairs; it found no defects and did not extend the interval.
The accompanying
[primary-source follow-up](a277439/independent-track/literature_followup.md)
found no applicable resolving theorem in the sources checked.

The [distinct-odd-product route](a277439/integrality_track/README.md) gives
a sufficient reduction covering both parities, plus exact upper-prime-band
capacity constraints. Its stronger nonintegrality assertion is unproved.
The finite mixed-integer solver reports and timed-out cases in that note
must not be promoted to a general theorem or exact infeasibility certificate.

The [next binary-odd pass](a277439/odd_binary_theory_track/README.md) adds
an exact wider-band constraint and a valid conditional descent. Its
required integer completion must avoid all already-selected indices; a
checked example shows why the available prime constraints do not imply
that condition. A targeted 20,416-case repair attempt found no integral
product, within the already unresolved prefix rather than a new scan.
The global noncancellation gap remains the next research priority.
