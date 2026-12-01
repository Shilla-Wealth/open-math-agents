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
| [A277439](https://lefttosolve.com/p/oeis-a277439) | **Lean-verified large-prime-factor obstruction and exact reduction**; consecutive scan through 100,000,000; nonsquare obstruction through 10,000,000; 97 selected large inputs excluded | Prove a global obstruction in the remaining small-prime-factor case |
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

Further [mathematical notes](a277439/h2_formal_notes.md) develop a universal
valuation strip and exclude the family with one prime-cube neighbor and one
prime neighbor. These newer arguments are **not yet Lean-verified**. Their
finite checks and limitations are stated separately from the checked H1
theorem.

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
