# Exact attacks on the arbitrary-length gap

**No proof or counterexample to the original A398769 conjecture was obtained
by these computations.** This directory records tests of stronger helper
claims and structured counterexample constructions. All arithmetic checks
use exact integers. These are finite results, not Lean certificates.

## What changed

1. `attack.py` generalizes the checkpoint's count-group meet-in-the-middle
   algorithm to both length parities and to three selectable digit-sum
   filters. It records the quotient's residues and the actual versus required
   3- and 7-adic valuations of every product-divisible word.
2. `smooth_attack.cpp` searches the structured families
   `h * 3^a * 5^b * 7^c`. A 12-digit suffix sieve avoids constructing most
   large integers. `verify_smooth.py` independently reconstructs every
   surviving integer in Python, checks the sieve residue, recomputes its
   decimal digits, and tests the **full original divisibility condition**.
3. `verify_obstructions.py` gives exact counterexamples to two tempting
   one-prime-only helper statements. These are not counterexamples to A398769.
4. `check_pipeline.py` independently cross-checks the MITM against direct
   enumeration and the C++ suffix sieve against Python integer arithmetic.

## Completed results

### Targeted digit search

The stronger experimental statement being challenged was:

> If an allowed word is divisible by its digit product and its digit sum is
> divisible by 9, then the quotient is not divisible by 3.

The original checkpoint already checks the odd-length cases through 23.
The completed new MITM runs cover even lengths 12,14,16,18,20,22,24. There
are no product-divisible words in these ranges after the sum-9 filter.
This is finite evidence only. These even-length words cannot themselves be
counterexamples to the original target, because their digit sums are even.
They are relevant to distinguishing an odd-length lemma from a stronger
unrestricted helper statement.

A direct enumeration of every word on `{3,9}` through length 20 also found
no product-divisible word beyond the one-digit words `3` and `9`. Large
3-adic valuations nevertheless occur: `93393399393393393933` has valuation
15. No general valuation inequality is inferred from these data.

**The attempted MITM runs at lengths 25 and 27 were interrupted to free
resources for unrestricted Lean proof work. Neither length has a completed
saved result, and no search claim is made for either length.** See
`cancelled-mitm-25-27.json`. The script now checkpoints each completed length
individually so a later interruption cannot discard an earlier result.

### Structured multiplicative families

| Family | Exact parameter range | Integers enumerated | Full digit-alphabet hits | Product-divisible hits |
|---|---|---:|---:|---|
| `h*3^a*5^b*7^c` | `0<=a,c<=300`, `0<=b<=8`; `h=1` or a prime from 11 through 997 | 134,542,485 | 320 | `3,5,7,9,735,739935` |
| `15709*3^a*5^b*7^c` | `0<=a,c<=1000`, `0<=b<=8` | 9,018,009 | 1 | `357937935933375` |

Neither family contains a counterexample. The first parameter box includes
integers with up to 406 decimal digits; the second reaches 1333 digits.
**This is a search of those two multiplicative families, not an exhaustive
search through those digit lengths.**

The second family tests multiplicative continuations of the checkpoint's
15-digit near miss. Its fixed cofactor is
`15709 = 23*683`. The only allowed-digit word found is the original near
miss, whose digit product is `22785532875`, sum is `81`, and quotient is
`15709 = 76 (mod 81)`.

The first C++ sieve retained 534,225 parameter tuples, and the second
retained 4,128. Every retained tuple was reconstructed and checked with
Python arbitrary-precision arithmetic. Candidate streams are reproducible
intermediates and are excluded from Git; summaries and verified results
are committed. Their SHA-256 checksums are in `manifest.json`.

### Exact obstacles to one-prime arguments

- `33777 = 3^5 * 139` has digit product `3^2*7^3` and sum `27`.
  It satisfies the entire 3-adic requirement, including the contribution
  from the digit sum. Its 7-adic requirement fails.
- `97335 = 5*7*27*103` has digit product `3^4*5*7` and sum `27`.
  It satisfies divisibility by the digit sum and by the full 5- and 7-parts
  of the digit product. Its 3-adic requirement fails.

Therefore an exclusion based on either one of those prime conditions alone
cannot handle every candidate. `obstructions.json` records exact quotients,
valuations, and nonzero full remainders, including two larger examples.

A separate unrestricted elementary obstruction applies to the narrow
no-5 smooth family. Every `3^a*7^c` is in `{1,3,7,9}` modulo 20, because this
set contains 1 and is closed under multiplication by 3 and 7. Every
multi-digit decimal word on `{3,7,9}` is in `{13,17,19}` modulo 20, as seen
from its last two digits. The sets are disjoint. Thus no such word equals
`3^a*7^c`. This does not exclude arbitrary additional cofactors.

## Independent audits and arithmetic bounds

Direct Python enumeration of **5,592,404** words at lengths 1 through 11
agrees exactly with the MITM's product-divisible candidates. The comparisons
sort candidates by integer value; enumeration order has no significance.

For the structured sieve, Python independently checked **181,548** integers
with `a,c<=40`, `b<=8`, and `h=1` or a prime from 11 through 47. It reproduced
the entire C++ retained-tuple set exactly and checked that no allowed-digit
word was omitted. Results are in `pipeline-crosscheck.json`.

The C++ modulus is `10^12`. Values below this modulus need special treatment:
all tuples with `a+c<26` are retained unconditionally. If `a+c>=26`, then
`h*3^a*5^b*7^c >= 3^26 = 2541865828329 > 10^12`, so testing all 12 suffix
digits is valid. This guard may retain extra candidates; it cannot omit a
short valid word.

The code rejects `a_max,c_max>1000`, `h_max>10000`, and a fixed cofactor
outside `1..10^9`, before narrowing those inputs. Modular updates multiply
by at most 7, so they fit in 64 bits. Initial modular products use unsigned
128-bit arithmetic; all intermediates are below `10^24` or `10^21`, far
below `2^128`. All final digit products and full divisibility checks use
Python integers.

## Reproduce

From this directory:

```sh
python attack.py brute 11 --output brute-through-11.json
python attack.py mitm 1 2 3 4 5 6 7 8 9 10 11 --sum-mod 3 --output mitm-through-11.json
python attack.py mitm 12 14 16 18 20 22 24 --sum-mod 9 --output even-sum9-results.json
python attack.py three_nine 20 --output three-nine-through-20.json
g++ -O3 -std=c++17 smooth_attack.cpp -o smooth_attack
./smooth_attack 300 300 997 > smooth-candidates.txt 2> smooth-sieve-summary.txt
python verify_smooth.py smooth-candidates.txt smooth-results.json
./smooth_attack 1000 1000 0 15709 > seed15709-candidates.txt 2> seed15709-sieve-summary.txt
python verify_smooth.py seed15709-candidates.txt seed15709-results.json
python check_pipeline.py ./smooth_attack
python verify_obstructions.py
```

Timings and one metadata field in the earlier sieve log may differ. These
commands reproduce the mathematical counts and exact witnesses. The
canonical statement is unchanged.
