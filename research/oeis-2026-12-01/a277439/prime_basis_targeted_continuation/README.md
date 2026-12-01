# Own prime-c-basis coordinates at two saved H2 inputs

Date: 1 December 2026. **Exact targeted calculations; no positivity or
noncancellation theorem for all divisor products. A277439 remains open.**

The ordinary own-prime valuations vanish simultaneously at both inputs
below. Their own coordinates in the prime-c-basis behave differently:

\[
\begin{array}{c|c|c}
\text{root }n&\text{own basis coordinates}&\beta(D(n+1))\\\hline
78986608690392&(1622617,6977)&(0,4)\\
420039750&(191,607,3623)&(13,4,1)
\end{array}
\]

Both opposite neighbors are prime, so these are also the corresponding
coordinates of the full original product \(S(n)\). Each displayed
nonzero basis coordinate excludes its individual original input.
The inputs were already excluded by ordinary prime witnesses; this
calculation tests a different structural representation, not new
conjecture coverage.

## 1. Meaning of the coordinates

The positive rationals \(2,c(s)\), for odd primes \(s\), form an
integral multiplicative basis. This follows from the unit triangular
ordinary-prime valuation matrix, as proved in
[`integer_relation_track/README.md`](../integer_relation_track/README.md).
Thus every positive rational has a unique finite expression

\[
x=2^{T(x)}\prod_{s\text{ odd prime}}c(s)^{\beta_s(x)}.
\]

In particular, \(\beta_r(c(s))=\delta_{rs}\), whereas
\(\beta_r(s)\) is generally a different number. These are not ordinary
prime valuations. If \(x=1\), every \(\beta_r(x)\) must be zero.

For each selected coordinate \(r\), write \(h_r(s)=\beta_r(s)\) for
an ordinary prime \(s\). The exact recurrence is

\[
\begin{aligned}
h_r(2)&=0,\\
h_r(s)&=\delta_{rs}+\sum_{d\text{ child of }s}\beta_r(c(d))
       &&(s\text{ odd prime}),\\
\beta_r(c(k))&=\sum_{s\mid k}v_s(k)h_r(s)
              -\sum_{d\text{ child of }k}\beta_r(c(d))
       &&(k\text{ composite}).
\end{aligned}
\tag{1}
\]

All children are the complete proper-divisor lists greater than one of
the two neighboring indices; multiplicity across branches is retained.
Both \(h_r(s)\) and \(\beta_r(c(k))\) vanish below \(r\), by induction
on their strictly smaller indices. The implementation therefore prunes
only below the least requested prime coordinate.

## 2. The repeated-prime input

Use the previously audited constants

\[
p=1622617,\quad q=6977,\quad m=pq^2=78986608690393,
\quad n=m-1.
\]

The opposite neighbor \(m-2\) is prime. The complete proper children
of \(m\) are \(q,p,q^2,pq\), and \(p^2<m\), so this is the saved
actual H2 input from
[`LARGE_COUPLING_REVIEW.md`](../principal_gap_review/LARGE_COUPLING_REVIEW.md).

| Child d | \(\beta_p(c(d))\) | \(\beta_q(c(d))\) |
| ---: | ---: | ---: |
| 6977 | 0 | 1 |
| 1622617 | 1 | 0 |
| 48678529 | -2 | 2 |
| 11320998809 | 1 | 1 |
| **Sum** | **0** | **4** |

Thus the largest own prime still has zero basis coordinate, while the
smaller own prime has coefficient 4. The ordinary valuation rows at the
same two primes were \((0,1),(1,0),(-2,2),(1,-3)\), summing to zero.
The distinction is visible in the last child's second coordinate.

## 3. The squarefree input

For the recently reported and independently audited input,

\[
m=420039751=191\cdot607\cdot3623,\qquad n=m-1,
\]

the opposite neighbor \(420039749\) is prime, and every prime factor
of \(m\) has square less than \(m\). Its exact ordinary-valuation and
H2 certificates are in
[`EXTERNAL_EXAMPLES_REVIEW.md`](../exceptional_square_continuation/EXTERNAL_EXAMPLES_REVIEW.md).
The new basis-coordinate calculation gives:

| Child d | \(\beta_{191}(c(d))\) | \(\beta_{607}(c(d))\) | \(\beta_{3623}(c(d))\) |
| ---: | ---: | ---: | ---: |
| 191 | 1 | 0 | 0 |
| 607 | 0 | 1 | 0 |
| 3623 | 0 | 0 | 1 |
| 115937 | 1 | 1 | -2 |
| 691993 | -2 | -1 | 1 |
| 2199161 | 13 | 3 | 1 |
| **Sum** | **13** | **4** | **1** |

## 4. Independent descending rewriting audit

The second algorithm does not evaluate \(h\) or call the recursive
\(\beta\) functions. It starts with the requested child product and
rewrites composite \(c(k)\) directly:

\[
c(k)=
\frac{\displaystyle
 \prod_{s\mid k}c(s)^{v_s(k)}
 \prod_{s\mid k}\prod_{d\text{ child of }s}c(d)^{v_s(k)}
}{\displaystyle\prod_{d\text{ child of }k}c(d)}.
\tag{2}
\]

Here \(s\) ranges over primes, and the factor for \(s=2\) is the
basis generator 2. Formula (2) is just the defining recurrence, with
each ordinary prime \(s\) replaced by
\(c(s)D(s-1)D(s+1)\).

Every resulting index is smaller than the composite \(k\). A maximum
heap therefore accumulates all integer coefficients in descending
order; odd prime indices are terminal basis generators. Pruning indices
below the least requested coordinate is exact because no subsequent
rewrite can increase an index. Both individual child rows and the
combined product agree with (1).

The two algebraic algorithms share only the elementary factorization
and divisor-list routines. Every factor input is at most
\(11320998810\), and the complete prime sieve through its integer square
root, 106400, makes each trial factorization rigorous. Exact product and
domain assertions guard the factorization. The earlier root primality
certificates are cited above and are not relabeled as new primality tests.

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/prime_basis_targeted_continuation/audit_targeted_basis.py
```

The output is `targeted_basis_checks.json`. This audit has exactly two
fixed original inputs. No interval scan, literal expansion of the giant
rational product, Lean compilation, or universal sign claim is made.

## 5. Scope of the structural question

These calculations show that own basis coordinates can survive when
all ordinary own-prime valuations cancel. They do not prove that this
always happens. The repeated-prime input also shows that strict
positivity of the largest own basis coordinate cannot be required.
Separate work has already refuted positivity of at least one own basis
coordinate on every complete odd proper-divisor ideal; these two
positive totals must not be used to revive that disproved sign claim.

The weaker assertion that some own basis coordinate must be nonzero
requires an additional theorem or an exact counterexample. Neither is
supplied by this targeted audit.
