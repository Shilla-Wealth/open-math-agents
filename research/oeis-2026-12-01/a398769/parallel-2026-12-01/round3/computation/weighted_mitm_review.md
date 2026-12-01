# Independent review of the weighted-cost MITM attack

Reviewed implementation: `../theory/weighted_mitm.cpp`, at the SHA-256
recorded in `weighted-mitm-independent-review.json`. The corresponding
large-run records are checked at their recorded hashes.

## Finding

I found no gap in completeness or arithmetic for the supported domain
`9<=W<=81`, W divisible by 9, and tested modulus `3^r` with `1<=r<=41`.
The saved searches exclude an inequality counterexample at each multiple
of 9 through W=81. This is a finite-cost result, not the unrestricted
inequality or the original A398769 statement. I did not repeat the full
production runs; I independently compiled the program and compared
fourteen small cases with a different full-integer enumeration.

## Completeness

For words A with digits 1 and 3, the digit sum is an additive cost W.
Let m=floor(W/2), and cut the word at the first prefix whose cost reaches
or exceeds m. Its cost is m, m+1, or m+2. For the latter two values its
last digit must be 3; deleting that last digit leaves cost m-2 or m-1,
respectively. For cost m, either possible last digit leaves an earlier
cost below m. Positivity of all digit costs proves that these cases are
disjoint and cover every word exactly once.

Suffixes are grouped by both cost and decimal length. For fixed cost s,
the possible lengths have the same parity as s and run in consecutive
steps of two, from the least feasible length to s. The program computes
the prefix multiplied by the first needed power of 10 and then advances
that shift by multiplication by 100. Thus each lookup tests exactly

    prefix*10^(suffix_length) + suffix = 0 (mod 3^r).

Keeping one suffix per residue and length is sufficient for an existence
search: any matching residue supplies a valid witness, even when several
suffixes collide. The code's represented-word counts use the total
number of enumerated suffixes, not the number of stored residues.

The separate recurrence `f(W)=f(W-1)+f(W-3)` confirms each split count
and the sum over the three splits. The cost63 and cost81 metadata agree
with totals 17,572,253,481 and 17,098,272,199,297 respectively.

## Integer bounds

All modular residues are less than `3^41`. Digit appends multiply by 10.
The least feasible suffix length is at most 15 for the supported costs,
so the initial shifted-prefix multiplication is bounded by
`3^41*10^15 < 2^128`. Later shifts multiply a residue only by 100.
The stored half words need at most 42 bits, within `uint64_t`.
The word counts and lookup counters also fit their stated types over
this domain. Unsigned wraparound in the hash mixing affects only bucket
selection; residue equality uses the full 128-bit integer.

The violation threshold is correct: `2*v3(A)>W-1` is equivalent to
`v3(A)>=ceil(W/2)`. With N=3A this is precisely the proposed inequality
`2*v3(N)<=S(N)/3+1` being tested.

## Independent checks and limits

`review_weighted_mitm.py` chooses positions of the digit 3, constructs A
using arbitrary-precision integers, and compares existence against the
compiled MITM program for W=9 and W=18 at precisions 1 through 7. These
fourteen cases include ten with actual hits. Every reported witness is
checked against the independently enumerated set. Large-case split
counts, precisions, and safe multiplication bounds are also checked.

The theory agent subsequently supplied all production multiples of 9
through81, including even costs54 and72, and this review checks their
metadata too. For costs not divisible by9, A congruent to W modulo9
gives v3(A)=0 or1, which directly satisfies the inequality. Therefore
the production result covers all positive costs W<=81, of either parity.
No extrapolation to arbitrary cost is justified.
