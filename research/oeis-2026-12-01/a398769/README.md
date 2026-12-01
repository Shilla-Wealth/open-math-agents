# A398769: bounded research checkpoint, 1 December 2026

## Target and outcome

For a positive odd integer N, let P(N) be the product of its decimal digits and
S(N) their sum. The target conjecture says that P(N)S(N) dividing N implies
that N contains a digit 1.

This checkpoint finds **no counterexample among all numbers with at most 23
decimal digits**. The even-length exclusion below also covers 24-digit
numbers. An independent meet-in-the-middle search verifies the 15-, 17-, and
19-digit C++ results using Python arbitrary-precision integers, then checks
21 and 23 digits. A second search excludes the special two-5/all-other-7
branch for every length through **10,000,000**.

These are finite computational results with explicit reductions. They are
**not a proof of the unrestricted conjecture**, and no Lean proof of these
computations has been produced. The necessary-condition reductions were
already present in the problem's prior research; no novelty is claimed for
them. No external submission was made by this research process.

## Why the searches cover every possible counterexample in their ranges

1. A positive odd N divisible by P(N)S(N) cannot contain 0: P(N) would be zero,
   and zero does not divide positive N. It cannot contain an even digit,
   because P(N) would be even. Excluding the desired digit 1 leaves exactly
   the alphabet {3,5,7,9}.
2. Its length L must be odd, since all allowed digits are odd and an even
   length makes S(N) even.
3. Let t count the digit 5. Divisibility by P(N) forces 5^t to divide N.
   The rightmost t digits are uniquely forced, if they exist. The possible
   suffixes for t=1,...,8 are:

   | t | Required suffix |
   |---|---|
   | 1 | 5 |
   | 2 | 75 |
   | 3 | 375 |
   | 4 | 9375 |
   | 5 | 59375 |
   | 6 | 359375 |
   | 7 | 3359375 |
   | 8 | 93359375 |

   There is no allowed suffix of length 9 divisible by 5^9; hence t<=8.
   The induction is exact: if a (k-1)-digit suffix u is fixed, extending it
   by digit d requires (u/5^(k-1) + d*2^(k-1)) mod 5 = 0. The allowed digits
   have four distinct residues modulo 5, so at most one choice exists.
   Failure at k=9 excludes every t>=9 as well.
4. If a digit 3 or 9 occurs, then 9 divides S(N). Indeed N is congruent to
   S(N) modulo 9. If S is not divisible by 3, divisibility by P fails modulo
   3. If S is divisible by 3 but not by 9, then v_3(N)=v_3(S)=1, contradicting
   v_3(N)>=v_3(P)+v_3(S)>=2.
5. For each t the C++ search fixes its required suffix, then enumerates every
   prefix containing exactly t minus the suffix's number of 5s additional
   5s. The other prefix digits range independently over 3,7,9. Thus every
   possible word belongs to exactly one branch. It then applies step 4 and
   checks both P|N and S|(N/P).

## Independent meet-in-the-middle algorithm

The Python search divides each remaining prefix into two halves, A and B,
and groups each half by its counts of 3,5,7,9. For any pair of count groups,
the total product P and sum S are fixed. If the suffix is u of length t and
B has b digits, then

    N = A*10^(b+t) + B*10^t + u.

The code hashes every B*10^t modulo P, keeping all values for any hash
collision, and looks up the needed residue for every A. This tests all
possible pairings without enumerating the full Cartesian product. Every
match is reconstructed, its digit counts checked, and divisibility by P*S
tested directly with Python integers. It is an exact exhaustive algorithm,
not sampling or a heuristic.

## Results

The C++ enumeration checked the following numbers of words after only the
5-adic suffix restriction:

| Length | Words | Words surviving the sum-9/unmixed filter | P divides N |
|---|---:|---:|---:|
| 11 | 319,047 | 35,158 | 0 |
| 13 | 3,146,355 | 353,692 | 0 |
| 15 | 31,314,999 | 3,463,674 | 1 |
| 17 | 314,296,038 | 34,867,843 | 0 |
| 19 | 3,177,637,371 | 353,798,860 | 0 |

The unique nontrivial product-divisible candidate in those filtered ranges is

    N = 357937935933375
    P = 22785532875
    S = 81
    N/P = 15709 = 76 (mod 81).

It is therefore not a counterexample. Its digit counts are six 3s and three
each of 5,7,9. Both N and P have 3-adic valuation 12, whereas divisibility by
P*S would require valuation 16.

The independent Python meet-in-the-middle search reproduced that exact
15-digit candidate and no product-divisible candidates at lengths 17 or 19.
It found no product-divisible candidates at length 21 (2,926,421 hash probes)
or 23 (11,931,912 probes), after the same necessary sum condition.

Python also directly enumerated every word over {3,5,7,9} of each odd length through 11,
without suffix pruning or the sum-9 filter, and tested N mod (P*S). Its
independently measured intermediate counts match the C++ counts exactly.

## The two-5 branch through ten million digits

For words using only 5 and 7, the suffix restriction gives t<=2. If t=0,
N=7*(10^L-1)/9 and odd L implies v_7(N)=1; this cannot supply L factors of
7 when L>1. If t=1, the sole 5 is final, and N is nonzero modulo 7 when
there is any 7. The length-one cases fail directly.

For t=2, the final digit is 5 and the other 5 has position j, counting the
units position as zero. Necessarily

    N = 7*(10^L-1)/9 - 2*(10^j+1),
    0 < j < L,  j = 3 (mod 6),
    P = 25*7^(L-2),  S = 7L-4.

The congruence for j follows by reduction modulo 7, whose multiplicative
order for 10 is 6. Multiplying N by 9 gives

    9N = 7*10^L - 18*10^j - 25.

For every odd L>=19, divisibility by P forces the last expression to vanish
modulo 7^16. The C++ sieve stores 18*10^j modulo 7^16 for all j=3 mod 6 below
10,000,000 and queries all odd L from 19 through 9,999,999, retaining only
j<L. The chosen bound is below the order 6*7^15, so these powers are distinct.
Only three pairs survive:

| L | j | Actual v_7(N) | Required v_7(N) |
|---:|---:|---:|---:|
| 7,804,535 | 7,035,855 | 16 | 7,804,533 |
| 9,505,571 | 5,916,429 | 16 | 9,505,569 |
| 9,967,021 | 3,125,595 | 17 | 9,967,019 |

Python arbitrary-precision modular exponentiation checks those valuations.
All three fail by an enormous margin. Lengths below 19 are checked directly
in `sparse_check`; zero/one-5 cases are covered above. Thus the whole 5/7-only
branch is excluded through ten million digits.

## Arithmetic and parameter audit

The C++ exhaustive routine rejects lengths above 19. It uses uint64_t:

    N <= 10^19 - 1 < 2^64,
    P <= 9^19 = 1350851717672992089 < 2^64,
    S <= 171.

It never multiplies P by S, which could overflow uint64_t. Instead it tests
N mod P and then (N/P) mod S. Powers of ten and all partial prefixes and
products fit within the same bounds.

The sparse routine uses 128-bit multiplication for modular power updates.
It rejects r outside 1..20, B outside 1..100,000,000, and B>=6*7^(r-1).
The subtraction uses 25 mod M to avoid unsigned underflow. Unsupported
parameters produce a nonzero process exit. The recorded run is r=16,
B=10,000,000, M=33,232,930,569,601. All other intermediate products fit uint64_t.
The Python routines use arbitrary-precision integers throughout.

## Reproduce

Run from this directory:

```sh
g++ -O3 -std=c++17 search.cpp -o search
./search 1 19
./search sparse 10000000 16
python audit.py small
python audit.py mitm 15 17 19 21 23
python audit.py
```

The final command collects saved run logs into `results.json`. The committed
logs are the record of the actual runs; timings are machine-dependent.

## Remaining obstruction and recommended next step

No argument here controls arbitrary digit lengths. The sparse congruence
has solutions modulo every fixed power of 7, as the three surviving pairs
already illustrate. Extending the modulus or length bound is not a universal
proof. The mixed 3/9 branch similarly requires controlling large 3- and
7-adic valuations while the digit counts vary.

The efficient next research step is to seek a theorem bounding the 7-adic
valuation of 7*10^L-18*10^j-25 relative to L in the sparse branch, or an
effective global digit/valuation obstruction for the mixed branch. The
current checkpoint does not establish such a theorem. Its scripts and exact
near-miss are useful reproducible input for that analysis.
