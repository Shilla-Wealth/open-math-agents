# A weighted 3-adic inequality: still an unproved candidate

## Statement and exact implication

Let N be a nonempty decimal word over {3,9}; let a count its 3s and d
count its 9s. The new proposed inequality is

    2*v_3(N) <= a+3d+1.                                  (C)

**Status: (C) has not been proved or refuted.** The mathematical attempts
below do not establish it. The companion computational challenges provide
finite evidence only.

Writing N=3A creates no decimal carries: A has digits in {1,3}. Its digit
sum is W=a+3d. Hence (C) is exactly

    2*v_3(A) <= W-1.                                     (C')

If (C) were true and the digit product P=3^(a+2d) divided N, then

    2(a+2d) <= a+3d+1,
    a+d <= 1.

Thus (C) would exclude every multi-digit P-divisible word over {3,9}.
The single digits 3 and 9 fail P*S|N directly. This would settle the
no-7 branch of A398769, not the branch containing 7s.

## A proved closure property: repetitions cannot create a first violation

Suppose B is a nonempty word over {3,9} with decimal length ell and cost
W(B)=S(B)/3, and let N be its concatenation t times, t>=1. Then

    N=B*(10^(ell*t)-1)/(10^ell-1),
    v_3(N)=v_3(B)+v_3(t),
    W(N)=t*W(B).

The valuation identity is elementary LTE, since 3 divides 10^ell-1.
For every positive integer t,

    2*v_3(t) <= t-1.                                     (1)

Indeed if s=v_3(t), then t>=3^s>=2s+1; the last inequality follows by
induction on s. Since W(B)>=1, (C) for B implies

    2*v_3(N)
      <= W(B)+1+2*v_3(t)
      <= W(B)+t
      <= t*W(B)+1.

Therefore a repetition of a word satisfying (C) also satisfies (C).
In particular, a shortest counterexample to (C), if one exists, is a
primitive word. This is a proved human lemma, not an unrestricted proof
of (C), and it has not been separately formalized here.

## Elementary residue reduction

Because 10=1 modulo 9,

    A=W modulo 9.

If 9 does not divide W, then v_3(A) is at most 1. The cases W=1,2,3
are immediate, and W>=3 makes this satisfy (C'). Thus any violation
must have W divisible by 9. For the original odd-length branch W is
odd as well, so only W=9,27,45,63,... need be considered.

This explains the fixed-cost computation. The exact number of words of
cost W is

    sum_(d=0)^floor(W/3) binom(W-2d,d),

because a word with d digits equal to 3 has length W-2d. To violate
(C'), such a word must be zero modulo 3^ceil(W/2). This is a useful
finite test, not a recurrence proved for all W.

The computation agent's `../computation/fixed_cost_three_nine.cpp` and
`../computation/fixed-cost-three-nine-run.jsonl` report these complete
fixed-cost checks for the original N:

| W=S(N)/3 | Number of words | Maximum v_3(N) |
|---:|---:|---:|
| 9 | 19 | 4 |
| 18 | 595 | 9 |
| 27 | 18560 | 13 |
| 36 | 578949 | 15 |
| 45 | 18059374 | 18 |

These rows contain no violation of (C). The table is finite evidence
reported by the computational track; it is not used as a premise in
the repetition lemma or the algebraic reductions above.

## Why the attempted structural inductions do not close

### Universal additive potentials fail

To prove (C') by repeated division by 3, a tempting construction assigns
an additive weight to each decimal digit, agrees with weights 1 and 3
on digits 1 and 3, and forces a positive decrease after every exact
division by 3. Intermediate quotients leave the alphabet, so such a
proposal needs control of their other digits.

With positive weights for every nonzero digit, even a one-unit decrease
is impossible: 111/3=37, the starting weight is 3, and the quotient has
weight 3+weight(7)>3.

There is a stronger obstruction to any strictly decreasing universal
digit-additive potential, regardless of the chosen digit weights:

    428571/3=142857.

These two integers have exactly the same decimal digit multiset.
Their additive potentials are therefore equal. This only excludes
the specified universal potential method. A stateful carry invariant
or a nonadditive quantity is not ruled out.

### Prefix and suffix valuations do not furnish a direct induction

For A=10^k U+V, unequal v_3(U) and v_3(V) determine v_3(A) by the
minimum rule. The difficult case has equal valuations, and arbitrarily
large cancellation is not controlled by that rule. Already

    A=111311111331=10^6*111311+111331
      =3^8*16965571,

where 16965571=1 modulo 3, while both pieces 111311 and 111331 are
3-adic units. Thus a bound using only the two separate valuations loses
the decisive information. This example satisfies (C'); it is a
counterexample to the proposed simplistic induction step, not to (C').

### Positive Taylor coefficients do not remove 3-adic carries

For f(X)=sum_i a_i X^i, a_i in {1,3}, write

    f(10)=sum_t 9^t M_t,
    M_t=sum_i a_i*binom(i,t),
    M_0=W.

All M_t are nonnegative, but divisibility by 3^r involves carries between
these terms. Positivity is an Archimedean condition and does not prevent
that cancellation. The preceding exact example has W=18, v_3(W)=2,
but v_3(f(10))=8. Consequently replacing the complete expansion by the
valuation of its initial term is invalid. No bound on those carries
strong enough to prove (C') was obtained.

## Remaining obligation

The missing theorem is still the universal inequality (C') for primitive
words of arbitrarily large digit sum W. Neither the finite minimum-cost
tables, the residue reduction W=0 modulo 9, nor the repetition closure
supplies it. No version of (C) has been inserted as an axiom, a theorem,
or an established reduction in the canonical Lean statement.
