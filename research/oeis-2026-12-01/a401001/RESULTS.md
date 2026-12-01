# A401001: bounded counterexample search

Date: 2026-12-01. Outcome: **no counterexample found; the conjecture remains unproved by this work.**

## Target

Let `s_b(k)` be the sum of the base-`b` digits of a positive integer `k`. The target is:

> If `s_b(k)` is nonprime for every integer base `2 <= b <= floor(sqrt(k))`, then `k <= 1650`.

The sources inspected were [OEIS A401001](https://oeis.org/A401001), its [internal record](https://oeis.org/A401001/internal), the [LeftToSolve problem](https://lefttosolve.com/p/oeis-a401001), and the [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a401001.lean). The OEIS entry, authored by Guido Avagliano on October 12, 2026, reported a test through 50,000 when inspected. This document makes no claim that the computation below is the first such extension.

“Nonprime” includes 0 and 1. The permitted bases include the square-root endpoint when it is an integer. The source Lean statement uses `b ^ 2 <= k`, equivalent to this bound.

## Results

| Search | Exact coverage | Outcome |
| --- | --- | --- |
| Ordinary exhaustive scan | Every positive integer `k <= 100000000` | Exactly the 17 listed OEIS terms; no new term above 1650 |
| Structured scan | 1,005,879 distinct chosen integers in `[1652, 10^18]` | Every candidate has a permitted base with prime digit sum |

The complete exception list through `10^8` is:

```text
1 2 3 4 8 16 64 114 190 204 294 366 378 390 554 1470 1650
```

The structured search is **not exhaustive through `10^18`**. It overlaps the ordinary scan, so the two counts must not be added as if all tested integers were distinct.

The largest smallest witness base in the ordinary scan was 272, achieved at `k = 79734900`, whose base-272 digit sum is the prime 467. In the structured scan the record was base 458 at `k = 81472283982078990`, whose digit sum is the prime 1493. These are observations over the tested sets, not universal bounds.

The search program reported 15.6066 seconds for the ordinary scan and 1.03058 seconds for the structured scan, excluding compilation and candidate generation. These are single-run local wall times, not benchmark claims.

## Candidate generation and rationale

The deterministic generator combines:

- Small multiples of primorials, factorials, and least common multiples of initial intervals.
- Every 7-smooth positive integer up to `10^18` (prime factors only 2, 3, 5, and 7).
- Primorials multiplied by small odd integers and powers of two.
- 100,000 seeded generation attempts for varied smooth integers, with seed 401001.

It then deduplicates and removes integers at most 1650. Exact parameters are in `generate_candidates.py`; stage counts are in `structured_candidates.json`. Stage counts measure newly added values before the final small-integer filter and are not disjoint mathematical classes.

The mathematical motivation is the elementary congruence `s_b(k) == k (mod b-1)`. If a prime divides both `k` and `b-1`, it divides the digit sum, making the sum composite unless the sum equals that prime. Highly divisible integers therefore provide a plausible direction for a counterexample search. This is a search heuristic, not a proof that such integers contain a counterexample or are the hardest possible cases. For even `k`, every odd base has an even digit sum; a prime digit sum in such a base must equal 2.

## Implementation and validation

`search.cpp` checks integer bases in increasing order and stops as soon as it finds a prime digit sum. Its loop condition `b <= k / b` is an overflow-safe version of `b*b <= k`. Digit sums are computed by integer division and remainders, with population count used for base 2. Primality uses an exact sieve through one million and exact trial division above that. All tested integers fit in `uint64_t`.

Stopping at a prime witness is sufficient to exclude a candidate. Any candidate with no witness is tested over its entire permitted base interval. Thus the 17 reported exceptions were fully checked, not merely checked in a fixed prefix of bases.

The separate `verify.py` implementation uses Python arbitrary-precision integers, `math.isqrt`, ordinary repeated division for **all** bases, and `sympy.isprime`. It:

- Independently reproduces the complete qualifying list through 1650.
- Rechecks the exact first witness of all 41 distinct record examples from both logs.
- Rechecks 10,000 structured candidates selected with seed 401001.

All checks passed; details are in `verification.json`. The entire `10^8` scan has **not** been independently repeated in Python or formalized in Lean. These files establish reproducible computational evidence, not a proof of the infinite statement and not a Lean certificate for the finite range.

## Reproduction

Run the following from the directory containing these files. The generated text list is intentionally omitted from version control because the script reproduces it; its local size was about 13 MB. Do not commit the compiled binary either.

```bash
g++ -O3 -march=native -std=c++17 search.cpp -o search
./search scan 100000000 > scan_1e8.log
python generate_candidates.py
./search list structured_candidates.txt > structured.log
python verify.py
```

Observed environment: GCC `g++ (Debian 14.2.0-19) 14.2.0`; Python 3.12.14; SymPy 1.14.0; Linux x86_64. `-march=native` is a local optimization and can be omitted for portability. Python and SymPy are needed only for candidate generation and independent verification, not for the C++ scan.

## Suggested next research step

Further ordinary brute force has diminishing value for the goal of a complete solution. A stronger approach would prove a general structural restriction on a hypothetical counterexample or generate candidates that avoid prime digit sums in a long initial interval of bases. The growing first-witness records offer concrete stress cases, but the present data do not establish a universal small-base bound.

## Files to preserve

Preserve `RESULTS.md`, `search.cpp`, `generate_candidates.py`, `verify.py`, `scan_1e8.log`, `structured.log`, `structured_candidates.json`, `verification.json`, and `summary.json`.

Do not preserve the generated `structured_candidates.txt` or the compiled `search` binary; both can be recreated with the commands above.
