# Direct challenge to the weighted inequality by cost-balanced MITM

## Exact finite result and scope

The proposed unrestricted statement remains unproved:

    2*v_3(A) <= s_10(A)-1 for decimal words over {1,3}.

The computation here attempted to refute it. It found **no violation for
any word with digit sum at most 81**. This is a finite result about a
proposed lemma, not an unrestricted proof or a solution to A398769.

The largest tested cost alone represents 17,098,272,199,297 words. A
meet-in-the-middle search handles them through three products of much
smaller sets. This replaces complete-word enumeration with an exact
congruence calculation; it does not replace the missing infinite argument.

## 1. Which costs and moduli must be checked?

Let W=s_10(A). Since A=W modulo 9, a violation with W>=3 must have
W divisible by 9; if 9 does not divide W then v_3(A)<=1, which satisfies
the proposed inequality. The smaller costs are immediate.

At cost W, violation is exactly

    A=0 modulo 3^ceil(W/2).

We check every multiple of 9 up to 81. The exact number of words of
cost W is

    C(W)=sum_(d=0)^floor(W/3) binom(W-2d,d),

where d counts digits equal to 3. Equivalently C(0)=1 and
C(W)=C(W-1)+C(W-3), with negative arguments assigned zero.

## 2. A unique three-way split covers every word

Put q=floor(W/2). Split a word immediately after the first prefix whose
cost reaches q. Since the digit costs are 1 and 3, the prefix cost is
one of q,q+1,q+2. If it exceeds q, its last digit must be 3. Conversely,
every prefix of cost q, and every prefix of cost q+1 or q+2 ending in 3,
has its previous prefix cost below q and gives exactly that first crossing.

Thus the following three Cartesian products are disjoint and exhaustive:

| Prefix family | Suffix cost | Number of prefix words |
|---|---:|---:|
| Cost q, any final digit | W-q | C(q) |
| Cost q+1, final digit 3 | W-q-1 | C(q-2) |
| Cost q+2, final digit 3 | W-q-2 | C(q-1) |

The implementation checks that their combined represented count is C(W).

For each suffix cost, the suffixes are grouped by decimal length ell.
Store their residues y modulo M=3^ceil(W/2). A prefix of residue x can
complete a multiple of M precisely when the suffix group contains

    y=-x*10^ell modulo M.

Retaining one suffix for each residue and length preserves existence,
even if two suffixes have equal residues. Therefore an empty match set
is an exhaustive exclusion at that cost.

## 3. Arithmetic and independent checks

At cost 81 the modulus is 3^41, so multiplying two arbitrary residues
could overflow an unsigned 128-bit integer. The implementation does not
perform that multiplication. Within a suffix cost, lengths increase by
two. Its least possible suffix length is at most 15. The first shifted
prefix uses x*10^ell with ell<=15; each subsequent shift multiplies the
previous residue by 100. Thus every intermediate product is bounded by

    3^41*10^15 < 2^128.

Generating either half only multiplies a residue by 10. Each half has at
most 42 digits, so the binary encoding of the positions of its 3s fits
in a 64-bit integer. These bounds are checked independently by the Python
verification script.

Fourteen independent brute-force comparisons at costs 9 and 18 test
moduli 3^r for r=1,...,7. Ten of those cases contain positive witnesses,
so the tests do not only compare empty search results. Every reported
witness is reconstructed and tested as a full Python integer. The Python
checker also verifies the complete-word counts, three split sizes,
lookup counts, moduli, and coverage identities in all nine production
result files.

The large-cost exclusions rely on the exact C++ computation. The Python
checks independently validate the algorithm on small instances and
check all production coverage accounting; they do not independently
enumerate the 17 trillion cost-81 words. No Lean verification of the
large search is claimed.

## 4. Reproduction

```sh
g++ -O3 -std=c++17 weighted_mitm.cpp -o /tmp/a398769-weighted-mitm
/tmp/a398769-weighted-mitm 63 > weighted_mitm_cost63.json
/tmp/a398769-weighted-mitm 81 > weighted_mitm_cost81.json
python verify_weighted_mitm.py --binary /tmp/a398769-weighted-mitm --output weighted_mitm_verification.json
```

The other production files use costs 9,18,27,36,45,54,72 with the same
command. An optional second integer argument changes the tested valuation
threshold for the small positive-control checks; the default threshold
is always exactly the one needed to violate the proposed inequality.

These bounded results leave all larger costs unresolved. They do not
justify assuming the weighted inequality in the canonical Lean target.
