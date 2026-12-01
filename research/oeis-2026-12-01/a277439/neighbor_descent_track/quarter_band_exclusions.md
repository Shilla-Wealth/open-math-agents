# Prime companions at a quarter of the actual maximum

Date: 1 December 2026. **A277439 remains unsolved.** This note extends the
maximum-gap argument in `README.md`. It gives necessary arithmetic
conditions on a hypothetical even unit counterexample. It does not give
an unrestricted descent, and its small lower bound does not extend any
existing computation.

Use the actual even-root child set `A_n`, write `S(n)=product c(d)` over
that set, and put `M=max A_n`. The earlier proof establishes:

- If `S(n)=1` and `A_n` is nonempty, then `M` is composite.
- Its owning neighbor is `m=qM`, where `q` is an odd prime and
  `q<=spf(M)<=sqrt(M)`.
- Every other child is at most `(qM+2)/(q+2)`, so its gap below `M` is
  at least `2(M-1)/(q+2)`.
- Such a unit maximum cannot equal `2p-1` or `2p+1` for a prime `p`.
  In particular `M>=49`.

For `M>=49` the gap is greater than four: it suffices to note that

\[
M-1>2\sqrt M+4\ge2q+4.
\]

We use the already reviewed next-band coordinate formula. If `p>=5` is
prime, `M<5p`, and `x_d` is the indicator of `d` in `A_n`, then

\[
v_p(S(n))=x_p+x_{3p}-x_{2p-1}-x_{2p+1}
           -x_{4p-1}-x_{4p+1}+x_{4p-3}+x_{4p+3}.
\]

## 1. Negative quarter offsets: `M=4p-1` or `M=4p+1`

Assume `M>=49`, so the prime `p` is at least 13. Write
`M=4p+epsilon`, where `epsilon` is 1 or -1. Since

\[
q\le\sqrt{4p+1}<p-2,
\]

the same divisibility argument as in the half-prime case gives
`p` absent from both neighboring divisor sets. In detail, `p` divides
neither `q` nor `M`; if it divided the other neighbor, then it would
divide the nonzero integer `q*epsilon+delta` of absolute value below
`p`, where `delta=2` or `-2`.

Divisor closure also excludes `3p`: selection of `3p` would select
its proper divisor `p`. Thus both source terms in the formula vanish.
The two positive quarter terms are either above `M` or two or four
below it, so the gap excludes them. The maximum itself supplies one
negative quarter term, and every remaining term is nonpositive. Hence

\[
\boxed{v_p(S(n))\le-1.}
\]

Therefore no actual unit maximum can equal `4p-1` or `4p+1`.
The cases below 49 already fall under the prime-maximum or half-prime
exclusions; they are explicitly listed in section 3.

## 2. Positive quarter offsets: `M=4p-3` or `M=4p+3`

Write `M=4p+t`, where `t` is -3 or 3. First assume

\[
\boxed{2p-1>5q+2.}
\]

Neither potential lower negative term `d=2p+epsilon`, `epsilon=1` or
`-1`, can belong to either neighboring ideal. For suppose it did, and
write that neighbor as `m+delta=rd`, where `delta` is 0, 2 or -2.
All of `m+delta`, `d`, and `r` are odd. But

\[
m+\delta=2q d+q(t-2\epsilon)+\delta.
\]

The integer `r-2q` is odd and nonzero, so the absolute value of the
remainder must be at least `d`. On the other hand,

\[
|q(t-2\epsilon)+\delta|\le5q+2<2p-1\le d,
\]

a contradiction.

For `M=4p-3` the other two negative quarter terms exceed the maximum.
For `M=4p+3` they are two and four below it and are excluded by the gap.
The maximum contributes a positive term, and all remaining terms in
the five-band formula are nonnegative. Consequently

\[
\boxed{v_p(S(n))\ge1.}
\]

This excludes a unit product; it does not claim nonintegrality from
this positive coordinate alone.

### Why the quantitative condition holds for every `p>=29`

The inequality

\[
2p-3>5\sqrt{4p+3}
\]

holds for `p>=29`. Both sides are nonnegative, and the squared difference
is positive precisely when

\[
2p^2-56p-33
=2(p-29)^2+60(p-29)+25>0.
\]

Since `q<=sqrt(M)<=sqrt(4p+3)`, this implies `2p-1>5q+2`.
Thus the positive quarter exclusion holds for every prime `p>=29`.

The stronger quantitative condition cannot be replaced by `p>q+2`
alone: `n=276`, `M=55`, `p=13`, `q=5` has a cancellation between
`c(55)` and `c(25)`. That exact example is retained in `README.md`.

## 3. Every small-prime case

The negative-offset proof assumed `M>=49`. For primes at most 11 its
possibilities are completely accounted for as follows:

| `p` | `4p-1` | Reason | `4p+1` | Reason |
| ---: | ---: | --- | ---: | --- |
| 2 | 7 | Prime maximum | 9 | Half-prime exclusion |
| 3 | 11 | Prime maximum | 13 | Prime maximum |
| 5 | 19 | Prime maximum | 21 | Half-prime exclusion |
| 7 | 27 | Half-prime exclusion | 29 | Prime maximum |
| 11 | 43 | Prime maximum | 45 | Half-prime exclusion |

For the positive offsets, all primes below 29 give this complete list:

| `p` | `4p-3` | Reason | `4p+3` | Reason |
| ---: | ---: | --- | ---: | --- |
| 2 | 5 | Prime maximum | 11 | Prime maximum |
| 3 | 9 | Half-prime exclusion | 15 | Half-prime exclusion |
| 5 | 17 | Prime maximum | 23 | Prime maximum |
| 7 | 25 | Half-prime exclusion | 31 | Prime maximum |
| 11 | 41 | Prime maximum | 47 | Prime maximum |
| 13 | 49 | Exact classification below | 55 | Exact classification below |
| 17 | 65 | Quantitative bound below | 71 | Prime maximum |
| 19 | 73 | Prime maximum | 79 | Prime maximum |
| 23 | 89 | Prime maximum | 95 | Half-prime exclusion |

At `M=65`, the owning prime satisfies `q<=spf(65)=5`, so
`2p-1=33>5q+2`, and section 2 applies directly.

### Maximum 49

Here `q` is 3, 5 or 7. The potential owning neighbors are 147, 245
and 343. Thus the potential roots are 146, 148, 244, 246, 342 and 344.
At 244 the opposite neighbor 243 has proper divisor 81; at 344 the
opposite neighbor 345 has proper divisor 115. These two roots cannot
have maximum 49. The four remaining possibilities have:

| Root `n` | `v_13(S(n))` |
| ---: | ---: |
| 146 | 1 |
| 148 | 1 |
| 246 | 2 |
| 342 | 1 |

Every value is nonzero. These coordinates can also be read directly
from the five-band formula: `c(49)` supplies 1, and at 246 the other
neighbor contributes the extra selected index 13.

### Maximum 55

Here `q` is 3 or 5. The potential owning neighbors 165 and 275 give
roots 164, 166, 274 and 276. Root 274 has the larger child 91 from
its opposite neighbor 273, so it is excluded by the maximum assumption.
The remaining three possibilities have:

| Root `n` | Witness prime | Valuation of `S(n)` |
| ---: | ---: | ---: |
| 164 | 13 | 1 |
| 166 | 13 | 1 |
| 276 | 11 | 2 |

At 276 the 13-coordinate vanishes, but the 11-coordinate is 2.
The latter follows explicitly from

\[
S(276)=c(5)c(11)c(25)c(55)
      =\frac{15125}{577895399424}
      =\frac{5^3\cdot11^2}{2^{22}3^9\cdot7}.
\]

The literal rational recurrence and a separate integer-valuation
implementation check all displayed finite coordinates.

## 4. The resulting necessary condition

If an even non-twin counterexample exists, its maximum child `M` is
composite and satisfies all of the following:

\[
M\ne2p\pm1,\qquad
M\ne4p\pm1,\qquad
M\ne4p\pm3
\quad\text{for every prime }p.
\]

In particular,

\[
\boxed{M\ge99.}
\]

For completeness, below 49 the odd composite maxima are
`9,15,21,25,27,33,35,39,45`, each excluded by a half-prime companion.
Between 49 and 98 the only odd composites not already excluded by the
half-prime condition are

\[
49,51,55,65,69,77,91.
\]

They are respectively `4*13-3`, `4*13-1`, `4*13+3`, `4*17-3`,
`4*17+1`, `4*19+1`, and `4*23-1`, and so are excluded above.
Maximum 99 is merely the first value not ruled out by these structural
conditions; it is not asserted to supply a counterexample.

The maximum gap and the quotient-parity argument have now been used in
both directions of the next band. Higher bands introduce additional
positive and negative coefficients. This note gives no operation that
transfers an assumed unit equality to a smaller actual root.
