# Independent A277439 continuation

The subsequent targeted attack beyond 100 million is documented in
`LARGE_SEARCH.md`, with consolidated results in `large_target_summary.json`.
It excludes all 84 inputs above 100 million with both neighbors 47-smooth
and n<=10^18, and ten larger Pell-family inputs, without proving the
unrestricted conjecture.

## Exact results obtained

The two-valuation sieve checks the necessary obstruction

    S_p(n) = v_p(D(n-1)) + v_p(D(n+1)).

If S_2 or S_3 is nonzero, then c(n) is not n. Through n=100,000,000:

* 440,312 values are centers of twin primes.
* 1,122 non-twin values have S_2=0.
* 5,939 non-twin values have S_3=0.
* No non-twin value has both zero.
* The largest absolute intermediate recorded valuation is 381,711.

The implementation checks every conversion/addition/subtraction into signed
32-bit storage. Indices are limited so loop arithmetic fits signed int.
The first 1,999 values match the earlier independently implemented signed
64-bit scan exactly (`crosscheck.json`).

An instructive exception is m=1527=3*509: both v_2(D(m)) and v_3(D(m)) vanish,
but D(m) is not 1. It is the **only composite m through 100,000,000** with
this pair of vanishing valuations. Explicitly,

    D(1527) = 509*23*11^2*19^2 / (127*5^6*7*17^4*29*43).

Therefore the tempting stronger assertion that every composite D(m) is
detected by its 2- or 3-adic valuation is false. Both 1525 and 1529 are
composite, so this exception does not itself create a non-twin joint zero.

## Squareclass experiment

`squareclass_scan.cpp` assigns each prime a fixed deterministic 64-bit vector
and maps a rational number to the XOR of labels for primes whose valuation is
odd. This is a homomorphism from rational squareclasses to F_2^64. A nonzero
image proves the rational is not a square; this implication is deterministic,
with no probabilistic collision assumption. A zero image is only a candidate
and would require exact inspection.

Through n=10,000,000, **no non-twin denominator product has zero image**.
Thus every such product in that finite range is nonsquare, which is stronger
than merely being different from 1. Among individual composite D(m), only
m=20 has zero image, and it really is a square: D(20)=(20/3)^2.

The first 1,999 c, D, and S images were independently recomputed in Python
from the complete exact prime-exponent vectors, with no discrepancy
(`squareclass_crosscheck.json`).

## Additional exact probes and failed shortcuts

Using the complete prime-exponent vectors through 50,000:

* D(m) is injective on the tested composite m, and no two nontrivial D values
  are reciprocals. This is a possible stronger conjecture, not a theorem.
* Squareclasses are not injective: for example D(4), D(8), D(12), D(24), and
  D(48) all have squareclass 2. There are 44 repeated squareclasses containing
  102 composite indices in this range.
* The largest prime factor of m need not have positive valuation in D(m).
  At m=875, v_7(D(m))=-1; at m=2401=7^4, v_7(D(m))=0.
* For even n, S_2=0 does not force S_3<0: n=671888 has S_2=0 and S_3=480.
  The earlier 10-million scan contains 19 such positive examples.
* For even n, S_3=0 does not force S_2<0: n=250 has S_2=1 and S_3=0.
  The earlier 10-million scan contains 30 such positive examples.

These counterexamples prevent several plausible sign and positivity
arguments from being mistaken for proofs.

## Reproduce

```sh
g++ -O3 -std=c++17 low_valuation_scan.cpp -o low_valuation_scan
./low_valuation_scan 100000000
g++ -O3 -std=c++17 squareclass_scan.cpp -o squareclass_scan
./squareclass_scan 10000000
```

The first run uses approximately 0.8 GB for valuation arrays, plus its prime
bitmap. The second uses approximately 0.12 GB. Binary executables are local
build products and need not be published.

## Current mathematical status

No unrestricted proof or counterexample has been found by this independent
track. The finite evidence favors the stronger claim that every non-twin
denominator product is nonsquare. A proof of that claim would settle the
original conjecture, but no coefficientwise or formal-series argument has
yet established it. Arbitrary fixed-weight positivity arguments and several
natural factor-based invariants fail on explicit examples.
