# Targeted large-input attack on A277439

**Subsequent completion:** the three budget-limited Pell inputs described
below have now been excluded by a different large-prime method and an
independent signed-path calculation. Thus the combined 97-target batch is
complete: 97 excluded, no counterexamples. See
[`../sparse_witness_review.md`](../sparse_witness_review.md) and
[`../completed_large_target_summary.json`](../completed_large_target_summary.json).
The original runs and their budget limits remain recorded below so that
their individual scope and outputs can be reproduced accurately.

## Outcome

This track explored genuinely new inputs beyond the n<=100,000,000 prefix
sieve. It did not find a counterexample or prove the unrestricted conjecture.

The principal completed result is:

> For every integer 100,000,000<n<=10^18 for which both n-1 and n+1 have
> no prime factor greater than 47, the exact recurrence has c(n)!=n.

There are exactly 84 such inputs in that finite range, under the Pell
enumeration below. All 84 were evaluated, with a nonzero 2- or 3-adic
denominator valuation in every case. The largest is n=2,218,993,446,251.

This is a finite computational result for a **specified smoothness class**,
not a search of every integer through 10^18. It has not been formalized in
Lean, and no claim is made that these bounds are new to the literature.

We also tried the 13 Pell D=2 inputs between 10^8 and 10^18, which have
powerful neighboring integers. Ten were excluded, through
n=1,023,286,908,188,737. Three larger inputs remain unresolved by this run.

Combined: 97 distinct targeted inputs, 94 excluded, 0 joint-zero candidates,
3 unresolved because of a dependency-graph budget. See
`large_target_summary.json` for the consolidated outcome.

## Exact fixed-alphabet enumeration and completeness argument

Let

    S = {2,3,5,7,11,13,17,19,23,29,31,37,41,43,47}.

If n-1 and n+1 are S-smooth, then

    n^2-1 = D*y^2,

where D is the squarefree part of (n-1)(n+1), and therefore D is the product
of a subset of S. D=1 cannot occur for n>1: n^2-1 lies strictly between
(n-1)^2 and n^2. Thus there are 2^15-1=32,767 possible D.

For each such nonsquare D, `smooth_candidates.py` uses continued fractions
of sqrt(D) to find the least positive Pell unit x1+y1*sqrt(D) of norm 1.
All positive solutions of x^2-D*y^2=1 are its positive integer powers.
The script generates those powers in increasing x while x<=10^18.
If the continued-fraction numerator exceeds 10^18 before a norm-1 solution
is found, the fundamental solution already exceeds the bound, so that D
cannot contribute a solution in the requested range.

For every generated x>10^8, the script divides x-1 and x+1 repeatedly by
every prime in S and keeps x only if both residuals are 1. That final test
is exact and eliminates Pell solutions with additional prime factors in y.
Every retained factorization is multiplied back to x-1 or x+1, and the
Pell equation is checked with integer arithmetic. No floating-point
approximation is used in the continued fractions or unit powers.

Consequently every desired n is reached: its squarefree D is in the list,
its Pell solution is a power of the enumerated fundamental norm-1 unit,
and it passes the two exact smoothness tests. Conversely, every retained
input meets the stated range and smoothness conditions.

The complete 84-input list, both neighbor factorizations, D, y, and Pell
power are recorded in `smooth_candidates_47.json`. A preliminary alphabet
through 31 produced nine inputs; these are a subset of the 47-prime run.

## Exact recurrence evaluation

Write

    D(m) = product c(d), over 1<d<m with d dividing m,
    c(n) = n / (D(n-1)*D(n+1)).

For p=2,3, the evaluator computes the signed integer recurrence

    v_p(c(n)) = v_p(n) - sum_(1<d<n-1, d|n-1) v_p(c(d))
                         - sum_(1<d<n+1, d|n+1) v_p(c(d)).

The queried obstruction is S_p(n)=v_p(D(n-1))+v_p(D(n+1)). A nonzero S_p
proves c(n)!=n. A zero S_2 and S_3 would only be a candidate requiring
complete prime-vector analysis, but none was found among completed inputs.

`make_base.cpp` builds exact c2,c3 values through 10,000,000 using checked
signed-32-bit arithmetic. `large_target_scan.py` reads this table and
recursively factors larger arguments, enumerating every proper divisor.
All recursive arguments decrease, because a proper divisor is at most
half its parent. Python uses arbitrary-precision integers. Factorizations
are multiplied back, and each factor is checked prime.

Each Python target has a 15-second and 100,000-new-denominator-node limit.
A limit hit raises an exception and records `unresolved-budget`; no
unfinished value is substituted. Completed subresults remain valid in
the memoization cache. The 97-input initial run finished in about 38 seconds:
91 excluded and six budget-limited. A separate C++ implementation subsequently
resolved three of those six.

The base table was independently cross-checked against 4,369 rows from the
earlier signed-64-bit scan. Its SHA-256 is recorded in the summary. The
binary table is a reproducible local intermediate, not a published artifact.

## Independent large-input verification

`verify_large.cpp` is a separate implementation with checked signed-64-bit
valuation arithmetic, independently generated prime lists, certified trial
division, and a different order of proper-divisor enumeration. It reproduced
four selected Python outputs exactly, including both the largest 47-smooth
input and the largest Pell input completed by the Python run. It then handled
three further Pell inputs. Root neighbor factorizations and the separate
left/right valuations are saved as compact exact computational witnesses.

| n | S_2(n) | S_3(n) | Evaluation |
|---:|---:|---:|---|
| 100,962,049 | 244,506 | -13,232 | Python and independent C++ |
| 3,222,617,399 | 1,843,593 | 180,753 | Python and independent C++ |
| 2,218,993,446,251 | 123,904,150 | 1,636,095 | Python and independent C++ |
| 5,168,247,530,883 | -64,474,587 | -12,696,970 | Python and independent C++ |
| 30,122,754,096,401 | 505,913,032 | 8,939,627 | C++ |
| 175,568,277,047,523 | -832,662,418 | -108,322,831 | C++ |
| 1,023,286,908,188,737 | 4,301,585,387 | 221,315,585 | C++ |

The final S_2 exceeds signed-32-bit range; this is why the recursive verifier
uses checked signed-64-bit arithmetic. The base-table values themselves fit
signed 32 bits, as checked during their generation.

The still-unresolved Pell D=2 inputs are:

* 5,964,153,172,084,899;
* 34,761,632,124,320,657;
* 202,605,639,573,839,043.

Their unresolved status says only that this run stopped before computing
their entire dependency graphs. They are not candidate counterexamples.

## Reproduction

From this directory:

```sh
python smooth_candidates.py 47
g++ -O3 -std=c++17 make_base.cpp -o make_base
./make_base 10000000
python large_target_scan.py
g++ -O3 -std=c++17 verify_large.cpp -o verify_large
./verify_large
./verify_large 30122754096401 175568277047523
./verify_large 1023286908188737
python verify_large_summary.py
```

The last script checks the saved run artifacts and produces the consolidated
summary. To replace saved JSONL witnesses, redirect the corresponding C++
outputs to the filenames used by that script. The trial-division verifier
currently limits roots to 2*10^15, completed denominator nodes to five million,
and elapsed time to 30 seconds. Budget failures terminate with a nonzero exit
and do not produce a witness for the unfinished target.

## Implication for the unrestricted problem

This search specifically attacks the smooth-neighbor cases left outside the
large-prime lemma, rather than repeating a larger consecutive prefix. It
provides tested difficult inputs and exact valuation witnesses. It does not
provide a global obstruction or an unrestricted proof. Increasing a search
bound, even to a large power of ten, cannot replace that missing argument.
