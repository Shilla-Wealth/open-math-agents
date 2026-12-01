# Constructive multiplication and rational-cycle attacks

## Status

No counterexample to the canonical A398769 target, or to the proposed
normalized inequality `2*v3(A)<=digit_sum(A)-1` for digits {1,3}, was found.
No unrestricted proof of either statement is claimed. The original Lean
statement was not changed. The results below are exact arithmetic and
closed-set certificates, not Lean formalizations.

This round investigates whether a low-cost, high-valuation word can be
amplified by multiplication or a repeatable carry cycle. It does not raise
the preceding exhaustive digit-cost bound.

## 1. Exact multiplication carry graphs

For a fixed positive multiplier k, process an input A from its least
significant digit. If the current carry is c and the next input digit is
a in {1,3}, then

    k*a+c = b+10*c',

where b must also lie in {1,3}. The next carry is c'. Starting from zero,
all carries lie between zero and floor(k/3), so the graph is finite.
An input word can terminate precisely when its carry is zero or the
carry's own decimal expansion uses only digits 1 and 3. The remaining
carry supplies the leading output digits.

`digit_safe_multiplication.py` explores the complete reachable graph, with
a separate source before the first digit so that the empty word is never
accepted. For an accepted graph, exact shortest-path costs minimize the
output digit sum; each reconstructed input and product is checked with
Python integers. A node-limit outcome would be inconclusive.

### A closed-set certificate for every input length

For a negative result, the certificate gives a set C of carries satisfying:

- Every allowed first-digit transition enters C.
- Every allowed transition from C stays in C.
- No member of C is a terminal carry.

Induction on input length proves that **no positive input of any length**
can terminate with an allowed output. The independent checker
`verify_multiplication_closures.py` checks these three properties without
importing the exploration or shortest-path implementation.

For every integer t from 2 through 512, the multiplier `k=3^t` has such a
certificate. Thus, in that exponent range, there is no positive A for
which both A and `3^t*A` have only digits {1,3}. The largest reachable
graph has 30 states. All 511 certificates are included in
`power-three-closed-sets.json`; selected individual certificates are also
saved. No run reached the node limit.

At t=1, the only graph is the loop that reads 1 and writes 3. It describes
all-one inputs becoming all-three outputs. Its minimum is A=1, B=3,
which attains equality in the proposed weighted inequality.

This is an obstruction to one amplification strategy, not a proof of the
weighted conjecture: the quotient of a general high-valuation word need
not itself have digits {1,3}. No conclusion is drawn for t>512.

## 2. Rational synthesis of reachable cycles

Let A,B be input/output period blocks of length m, and U,V processed
input/output prefixes of length s. A reachable repeated carry c satisfies

    k*A-B = (10^m-1)c,
    k*U-V = 10^s*c.

Eliminating c gives the exact multiplier formula

    k = ((10^m-1)V-10^s*B) / ((10^m-1)U-10^s*A).

`cycle_synthesis.py` forms these ratios from all {1,3} templates with
1<=m,s<=5, then tests positive odd integer multipliers k>3 divisible by3.
The two identities certify a reachable digit-safe cycle, even when k is
much larger than any short template.

The synthesis examined 308,946 eligible ordered ratios and obtained 37
distinct reachable-cycle multipliers, up to 200001. Every resulting graph
had no accepted terminal carry: the cycles can be entered but cannot
produce a completed digit-safe product. Closed carry sets for all 37 are
saved in `cycle-synthesis-closed-sets.json`. The independent checker
verifies both the rational template identities and the closed-set
exclusions. These exclusions apply to all input lengths for the listed
multipliers; the template enumeration itself is bounded.

As a separate preliminary experiment, `rational_cycle_attack.py` examined
all 1,334 odd multiples of3 from3 through9999 that are coprime to5. There
were 22 multipliers with accepted words; only k=3 had a reachable cycle
from which acceptance was possible. Positive examples include
`87*13=1131`, `423*31=13113`, and `9807*1133=11111331`. These are ordinary
digit-safe multiplication examples, not weighted or A398769
counterexamples. This finite multiplier scan does not establish a
classification of all possible multipliers.

## 3. Exact failures of pair-count-only potentials

The numbers

    2307692 * 3 = 6923076

have identical multisets of ordered adjacent decimal pairs:
`23,30,07,76,69,92`. Therefore a potential depending only additively on
those pair counts has exactly zero change, and cannot have a positive
universal increment under multiplication by3.

Likewise,

    1052631578947368421 * 9 = 9473684210526315789

has identical ordered adjacent-pair counts on both sides. Both identities
and the complete counts are independently checked in
`multiplication-closures-independent-check.json`.

Boundary terms can distinguish the first and last digits, so these
examples do not refute a potential that includes arbitrary boundary
corrections. The theory agent separately investigated that stronger
formulation; its conclusions are not assumed by this computation.

## 4. Unrestricted barriers to simple composition

### Repetition cannot turn a valid block into a weighted violation

Suppose a word A already satisfies the proposed inequality, and repeat
it h times. Put q=10^length(A). Its value is
`A*(1+q+...+q^(h-1))`. Since q=1 modulo9,

    v3(1+q+...+q^(h-1)) = v3(h).

An elementary proof splits off powers of3 from h: the factor
`1+q^j+q^(2j)` is3 modulo9, while a sum with a number of terms coprime to3
is a unit modulo3. Thus the repeated word has valuation
`v3(A)+v3(h)` and cost `h*digit_sum(A)`.

For every h>=1, `h-1>=2*v3(h)`, because `3^r-1>=2r`. Consequently the
repetition still satisfies the weighted inequality. This rules out
arbitrary repetition as an amplification mechanism.

### Complementary concatenation has a small exact valuation

Replace every digit1 of A by3 and every3 by1, obtaining its complement B.
For length L, `B=4*R_L-A`, where `R_L=(10^L-1)/9`. Then

    concat(A,B) = A*10^L+B = R_L*(9A+4),
    v3(concat(A,B)) = v3(L).

Its digit sum is4L. Hence complementary concatenation cannot violate the
proposed inequality, regardless of the valuation of A.

### Two multidigit blocks cannot be multiplied within the alphabet

Every multidigit {1,3} word is11 or13 modulo20. Products of two such
residues are1,3,9 modulo20, disjoint from {11,13}. Thus multiplying two
multidigit blocks cannot produce another {1,3} word. This argument does
not exclude multiplication of three blocks or multiplication by an
unrestricted cofactor.

## 5. Small carry graphs do not give a uniform state bound

For every m>=1, choose `t=4*10^(m-1)` and `k=3^t`. Euler's theorem gives
`k=1 modulo10^m`. Every m-digit {1,3} input therefore produces an allowed
m-digit output suffix, identical to the input. Moreover `k>10^m`, so
the carries `floor(k*A/10^m)` for these 2^m distinct inputs are distinct.
The raw multiplication graph consequently has at least 2^m reachable
states for these multipliers.

Thus the small graphs observed through t=512 cannot be extrapolated to
a uniform raw-state bound. This also shows why a fixed decimal suffix
precision cannot exclude every power-of3 multiplier. It does not rule
out a more sophisticated abstraction or a nonlocal potential.

## Reproduction

Run from this directory with ordinary Python:

```sh
python digit_safe_multiplication.py --max-exponent 512
python rational_cycle_attack.py
python cycle_synthesis.py
python verify_multiplication_closures.py
```

The last command verifies the saved closed sets without performing the
graph searches. Timings are diagnostic only. All reported identities,
transition conditions, and candidate checks use exact integers. No
original-target proof, original-target negation, added Lean axiom,
`sorry`, or `native_decide` is supplied by this directory.
