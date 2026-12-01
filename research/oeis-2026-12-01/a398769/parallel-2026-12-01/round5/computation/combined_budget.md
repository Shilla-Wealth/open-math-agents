# A counterexample to the proposed combined valuation budget

## Verified obstruction

The proposed auxiliary statement was:

> Let N have an odd number of decimal digits, all in {3,5,7,9}. Write
> a,b,c,d for its counts of3,5,7,9, P for its digit product, and S for its
> digit sum. Suppose the full5- and7-primary factors of P*S divide N,
> and that9 divides S whenever a+d>0. Then
>
>     6*v3(N)+9*c <= S+6*b+3.

This statement is **false**. An exact counterexample is

    N = 933993337373333333397.

Its count profile is `(a,b,c,d)=(14,0,3,4)`, and exact integer arithmetic
gives

    S = 99,
    P = 3^22 * 7^3 = 10763703445887,
    N = 3^13 * 7^3 * 1707942898273.

The final cofactor is divisible by neither3 nor7. Thus `v3(N)=13` and
`v7(N)=3`. The5-primary hypothesis is automatic, and `v7(P*S)=3` because
7 does not divide99. The sum is divisible by9. Nevertheless

    6*v3(N)+9*c = 78+27 = 105,
    S+6*b+3 = 102.

The word is primitive, although that property is not needed to refute the
proposed inequality.

This is **not** an A398769 counterexample. Already `v3(P)=22>13=v3(N)`,
so P does not divide N; the full original multiplier requires valuation24.
For an additional exact check,

    N mod P = 9279544976541.

No universal correction to the proposed linear budget is asserted here.
Its failure invalidates a conditional route that would have reduced the
original conjecture to finitely many count profiles.

## Why this was the computational target

For a fixed count profile, a violation of the proposed inequality is
equivalent to

    v3(N) >= R,
    R = floor((S+6*b+3-9*c)/6)+1.

The remaining hypotheses are imposed by the constant multiplier

    M = 3^max(0,R) * 5^(b+v5(S)) * 7^(c+v7(S)).

This multiplier is generally much weaker than P*S. The attack was aimed
at falsifying a specific missing lemma, rather than extending a bound for
the original conjecture.

## Exact profile enumeration

`prepare_combined_profiles.py` selects58 tractable profiles at odd
lengths13,15,17,19,21,23. Each has at most5million permutations compatible
with its required5-adic suffix. The selection orders profiles by an exact
rational score: the number of compatible permutations divided by the
remaining3/7 modulus, after factoring the automatic divisibility by9.
This score is only a search heuristic; it assumes no equidistribution.

`combined_budget_exact.cpp` recursively chooses the next prefix digit
from the remaining multiplicities, then appends the forced suffix. Each
multiset permutation occurs once, because its successive digits determine
one unique recursion path. The program performs the divisibility test
with unsigned128-bit integers. It asserts `L<=35` and checks every integer
power/product used in constructing the modulus; all constructed decimal
integers are below10^L and fit in that type.

The58 attack profiles contain exactly45,999,423 suffix-compatible words.
The run found the displayed counterexample in the21-digit profile
`(14,0,3,4)`, which contains4,069,800 words. A separate positive calibration
with multiplier P recovered the known15-digit product-divisible word
357937935933375. Including that calibration, the run visited46,165,743
words. These counts describe only the selected profiles, not all words
at any of those lengths. All results are in `combined-exact-results.jsonl`.

`verify_combined_profiles.py` imports no search module. It independently
reconstructs P,S,M, every reported valuation and witness, and the exact
multinomial count for every profile. It also independently enumerates the
smaller profiles and positive calibration by choosing digit positions
with combinations, rather than using prefix recursion. Larger negative
profiles are not independently rerun. The counterexample itself needs
only its short integer certificate above.

## Numerical carry pilot

Before the exact profile attack, `combined_budget_milp.py` adapted the
earlier decimal carry model to this multiplier. The model uses quotient
digits and carries, with only small matrix coefficients, and verifies
every returned candidate against all integer equations and direct
arithmetic. Each pilot used one HiGHS thread and a2-second time limit.

The pilot recovered its positive calibration but found no new witness.
Solver infeasibility and limit reports in `combined-budget-results.json`
are **not** proofs. In particular, the21-digit profile later yielding the
exact counterexample had merely reached its numerical time limit. The
complete exact enumeration was both faster and conclusive for these
tractable profiles.

## Reproduction

From this directory:

```sh
python prepare_combined_profiles.py
g++ -O3 -std=c++17 -Wall -Wextra -Wconversion combined_budget_exact.cpp -o /tmp/a398769_combined_budget_exact
/tmp/a398769_combined_budget_exact < combined-exact-input.txt > combined-exact-results.jsonl
python verify_combined_profiles.py
```

The optional numerical pilot is

```sh
python combined_budget_milp.py --seconds 2 > combined-budget-run.jsonl
```

The original Lean statement was not changed. The witness refutes the
auxiliary budget only; it does not prove or disprove the original target.
