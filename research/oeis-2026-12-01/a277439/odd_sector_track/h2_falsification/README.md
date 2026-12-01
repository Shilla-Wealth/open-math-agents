# Focused check of the H2-only sector-separation candidate

Date: 2026-12-01. This is a finite falsification attempt, not a theorem or a
completed proof route.

The preceding `odd_sector_track/README.md` gives an exact positive recurrence
for the odd-coefficient part \(U=(U_2,U_3)\) of the denominator valuation and
shows that it detects every non-twin input except the separately settled
\(n=3\). Write \(V=(S_2,S_3)-U\) for the even-coefficient part.

Global separation fails: the first focused scan found antiparallel pairs, with
ratios on both sides of -1 and with both matching and different 2-adic orders
of their coordinate gcds. Those examples were all already covered by the
large-prime obstruction H1. This motivated testing the more limited candidate:

> For a non-twin index satisfying H2, the nonzero sector vectors U and V never
> point in exactly opposite directions.

This candidate is stronger than the exact exclusion of ratio -1 needed to use
the two prime coordinates. It has **not been proved**.

## Result of the bounded attempt

The checked-int32 sieve was run through \(10^8\), recording only antiparallel
rows. It found 11 such rows in total. Every one independently passed the
memoized recursive valuation/odd-sector check. Exact trial factorization of
both neighbors shows that **all 11 satisfy H1**, hence none is an H2
counterexample to the conditional candidate.

The four rows beyond the earlier \(10^7\) range are:

| n | U | V | V/U | Composite-neighbor factorization giving H1 |
|---:|---|---|---|---|
| 10482810 | (-92, 46) | (242, -121) | -121/46 | n-1 = 1523 · 6883 |
| 67873242 | (-560, 245) | (544, -238) | -34/35 | n-1 = 787 · 86243 |
| 73785483 | (2, 0) | (-23077, 0) | -23077/2 | n-1 = 2 · 36892741 |
| 96632748 | (-688, 288) | (301, -126) | -7/16 | n+1 = 857 · 112757 |

For every listed row, one factor p of a composite neighbor obeys p² ≥ n+1.
The complete exact factorizations and independent recomputed sector vectors
are in `h2_filter_and_verification.json`.

This absence supplies no universal separation argument and does not justify
assuming the candidate. Only 11 antiparallel pairs were observed in the whole
range. The precise open issue remains a proof that H2 prevents exact
even-sector cancellation, or a different prime witness for every H2 input.

## A structural difference in H2

H2 restricts a composite upper neighbor to have at least three prime factors
with multiplicity. A composite lower neighbor has the same property except
for a prime square.

Indeed, for a semiprime m=pq with p≤q, q²≥m. If m=n+1, H1 applies immediately.
If m=n-1, the H2 inequality q²<n+1=pq+2 gives q(q-p)<2, forcing p=q. This
explains why the simplest semiprime examples are irrelevant to H2. It does
not prove sector separation in the remaining divisor patterns.

## Reproduction and resource scope

From this directory, using GCC 14.2.0 and Python 3.12.14:

```sh
g++ -O3 -std=c++20 -Wall -Wextra -Wconversion sector_geometry_h2.cpp -o /tmp/a277439_sector_geometry_h2
/tmp/a277439_sector_geometry_h2 100000000 > sector_geometry_100000000.log
python check_h2_rows.py > h2_filter_check.log
```

`check_h2_rows.py` imports only definitions from the adjacent frozen
`verify_sector_examples.py`; it does not invoke that file's main program.
It uses no sieve state. All factorizations use exact trial division.

Available memory was checked before starting: about 5.1 GiB was free. The four
signed-32-bit arrays and primality bitmap require about 1.5 GiB. The observed
sieve runtime was 56.06 seconds. Signed sums are checked for overflow; sector
determinants and dot products use 128-bit integers. The maximum odd-sector
count was 114,940 and maximum absolute c-valuation was 312,394.

No search beyond this bound was run. No frozen Lean source or earlier
checkpoint output was changed.
