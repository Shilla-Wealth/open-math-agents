# Focused no-7 attack: exact reduction and a primitive high-valuation family

## Status

The no-7 branch has not been excluded at arbitrary length. This note gives
an exact reformulation, explains why the transformations attempted do not
constitute a proof, and constructs primitive admissible words with
arbitrarily large prescribed 3-adic valuations. The construction is a
rigorous auxiliary result, not a counterexample to A398769.

## 1. Exact smaller target

As proved in `approach_audit.md`, a counterexample without a digit 7 must
use only digits 3 and 9. Divide its decimal digits by 3, with no carries,
to obtain an integer `A` over digits 1 and 3. Let its length be `m` and
let `d` count its digits equal to 3. Then

    N = 3A,
    P(N) = 3^(m+d),
    S(N) = 3(m+2d).

Consequently the no-7 branch of the original target is **exactly**

    no odd-length word A over {1,3} satisfies
    3^(m+d)*(m+2d) | A.                            (1)

The necessary valuation condition for (1) is

    v_3(A) >= m+d+v_3(m+2d).                       (2)

Therefore a uniform bound strictly below the right side of (2) would
settle this branch. No such bound is proved here.

The stronger digit-product-only exclusion would require proving, for
every multi-digit word A over {1,3},

    v_3(A) < m+d-1.

It agrees with the completed searches but remains an unproved assertion.
It must not be substituted for an established lemma.

## 2. What the two algebraic expansions accomplish

Writing `A=R_m+2B`, where `R_m=(10^m-1)/9` and `B` has decimal digits 0 or 1,
reduces the problem to a restricted-position binary sum `B` with exactly
`d` ones. Equivalently, writing N against a background of nines gives

    N = 10^m-1 - 6*sum_(i in I) 10^i,

where `I` is the set of positions occupied by a digit 3. The cardinality
of `I` is `m-d`. Neither sum has a bounded number of terms when m varies.
The fixed-dimensional Subspace Theorem argument for the two-5 branch
therefore does not apply uniformly to this expression.

Expanding each `10^i=(1+9)^i` yields the exact moment/carry system recorded
in `approach_audit.md`. Positivity of those moments alone does not prevent
carrying through arbitrarily many 3-adic places. LTE controls a single
geometric sum, but does not give a valuation formula for a sum of the
geometric background and an arbitrary selection of position terms.
Applying LTE directly to that difference would be unjustified.

A tempting shortcut, `v_3(N) <= v_3(S)`, is false even for primitive odd
words using only 3 and 9. The exact example

    N = 9933999333399,
    P = 3^20,
    S = 81,
    v_3(N) = 11 > 4 = v_3(S)

was already found in the computational track. Its nonconstant prime length
13 also makes it primitive. It is not a counterexample to A398769: the
required valuation is `20+4=24`, not 11. `verify_obstructions.py` checks
these values independently. Thus the digit sum does not directly bound the
valuation of the whole word, even after primitivity is imposed.

## 3. Primitive words can have arbitrarily high 3-adic valuation

For any integer `r>=2`, define

    h = 3^(r-2),
    t = 3h = 3^(r-1),
    L = (t+4)h.

Start with the L-digit word consisting entirely of nines. Change its
digits at positions

    0,h,2h,...,(t-1)h

from 9 to 3, counting positions from the units digit. Its value is

    N_r = 10^L-1 - 6*sum_(i=0)^(t-1) 10^(ih).       (3)

This is an odd-length word over {3,9}, with exactly t threes. Its length,
digit sum, and digit-product valuation are

    L = 3h^2+4h,
    S = 9h(3h+2),
    v_3(P) = 2L-t = 6h^2+5h.                      (4)

The exact valuation identities are

    v_3(N_r) = v_3(S) = r.                         (5)

### Proof of (5)

The elementary binomial/lifting congruence

    10^(3^(r-2)) = 1+3^r (mod 3^(r+1))

holds for r=2, and induction follows by cubing both sides. Put `q=10^h`.
Then `q=1+3^r (mod 3^(r+1))`, so

    10^L-1 = q^(t+4)-1
            = (t+4)*3^r
            = 3^r                         (mod 3^(r+1)),

using `3 | t`. Also `q=1 (mod 3^r)` gives

    6*sum_(i=0)^(t-1) q^i = 6t = 2*3^r     (mod 3^(r+1)).

Subtracting, `N_r = -3^r (mod 3^(r+1))`, proving its valuation is exactly r.
The formula for S in (4) gives
`v_3(S)=2+v_3(h)=r`, because `3` does not divide `3h+2`.

### Proof of primitivity

The cyclic distances between consecutive threes are h, except for one
distance of 5h across the end of the word. A nonzero cyclic symmetry would
have to preserve the unique gap of length 5h and hence fix its endpoints;
that is impossible for a nonzero shift modulo L. Thus the word is primitive.
This also covers h=1, whose word is `9999333`.

### Why these are not counterexamples

Equation (4) gives `v_3(P)=6h^2+5h>0`. Hence the full target requires

    v_3(P*S) = 6h^2+5h+r,

whereas (5) supplies only r. Every constructed word fails the original
condition by the entire product exponent.

The family nevertheless proves that **odd length, primitivity, the alphabet
{3,9}, and divisibility of both N and its digit sum by any prescribed fixed
power of 3 do not give a contradiction**. Any successful valuation proof
must use the exponent growing with digit counts, not merely a fixed
precision or a repetition exclusion.

`verify_no_seven_family.py` independently constructs the actual words for
r=2,...,7, checks their integer values, counts, sums, exact valuations, and
primitive cyclic gap pattern. These finite checks validate the implementation;
the proof above establishes the family for every r>=2.

## 4. Precise remaining obstruction

After the new unrestricted lemmas, (1) remains unresolved even when A is
required to be primitive. There is no demonstrated implication from
`P*S | N` to multiple eligible rotations; the rotation spacing theorem
allows a single rotation. The sum factor contributes the additional term
`v_3(m+2d)` in (2), but does not constrain the higher position moments in
a way that has been proved to force failure.

The connection is to restricted-digit Zuckerman/divisibility questions,
not to an identified equivalence with a famous open problem. The primary
[He–Sanna paper](https://arxiv.org/html/2403.14812v2) provides global counting and enumeration
results for Zuckerman numbers; it does not, in the results inspected here,
prove the weighted valuation inequality needed for this particular
restricted alphabet. No broader hardness claim is made.
