# Separate review of the two external examples

Date: 1 December 2026. This reviews the arithmetic and scope of
[`external_note_audit/README.md`](../external_note_audit/README.md) and
`audit_reported_examples.py`. It does not re-research their external
authorship attribution.

**Both mathematical examples and their H1/H2 classifications pass.**

The original checker constructs a complete smallest-prime-factor sieve
through 2,200,000. For each larger input to `factor`, its assertion
`isqrt(n) <= LIMIT` ensures that the trial-prime list covers every
possible prime divisor up to the original square-root bound. Breaking
when `p*p > remainder` is valid after smaller factors are removed; the
remaining integer is then prime. The same argument covers the lower
neighbors, whose square-root bounds are only 20,494 and 568,995.

The divisor enumeration includes every divisor once within each branch,
omits 1 and the whole neighbor, and retains multiplicity when branches
are concatenated. Its vector source is the ordinary prime factorization
of the index. The top-down audit uses the same exact factorization and
divisor routines, but its descending integer source weights are separate
from the memoized vector recurrence.

For an additional implementation-independent check,
`review_external_examples.py` imports none of that code. It enumerates
divisors by testing every integer through the square root, certifies
every displayed prime by the same exhaustive elementary criterion, and
evaluates the complete canonical rational values using Python
`Fraction`. All selected child coordinates and both final products
agree exactly with the original report.

At \(n=420039750\), the composite neighbor is
\(191\cdot607\cdot3623\), while the opposite neighbor is prime. The
largest relevant square is

\[
3623^2=13126129<420039751,
\]

so the input is H2. The three own-prime sums are zero, while
\((v_2(S),v_3(S))=(-23605,-7876)\). The literal reduced product has
6,151 numerator bits and 40,577 denominator bits. This disproves an
own-prime survival assertion even under the squarefree and prime-opposite
restrictions; it does not contradict A277439.

At \(n=323755688688\), the composite neighbor is
\(536443\cdot603523\), and the opposite neighbor is prime. One has

\[
603523^2=364240011529>323755688689=n+1.
\]

Thus **H2 is false**, and the checked large-prime theorem applies.
The two children have 2/3-coordinate pairs \((-1268,741)\) and
\((1268,-741)\), so both low-prime sums are zero. Their two own-prime
sums are both 1. The literal reduced product has 3,354 numerator bits
and 3,303 denominator bits. This example refutes an unrestricted
two-coordinate test, but cannot refute the narrower H2-only candidate.

The independent rational computation used 2,169 distinct canonical
indices across the two examples. Its output is
`external_examples_review.json`. No prefix scan, Lean certification,
or new result about all H2 inputs is claimed.

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/exceptional_square_continuation/review_external_examples.py
```
