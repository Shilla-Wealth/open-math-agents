# Independent review of the finite divisor-monotone unit certificate

Date: 1 December 2026. **The exact finite certificate is valid.** It
does not prove nonintegrality, an unrestricted divisor-closed theorem,
or A277439.

Reviewed certificate:
`../actual_integer_lattice_track/monotone_dual_certificate.json`.
Its SHA-256 digest at review was
`9e7d33bdda949379e9a9e4504856b3884aff46c57cf8a5764d89fda846ae511b`.

## 1. Precise finite theorem

Let `I={3,5,...,5001}` and let the canonical integer matrix be

\[
V_{p,m}=v_p(c(m)),\qquad m\in I.
\]

There is no nonzero real vector `a` satisfying all of

\[
a_m\ge0,\qquad
a_d\ge a_m\quad(1<d<m,\ d\mid m),\qquad
Va=0.
\]

For **rational** exponents, this excludes unit products
`product c(m)^a_m=1`: clearing the common denominator of the exponents
gives an integer-exponent rational unit relation, which forces every
prime coordinate to vanish. The result therefore includes nonnegative
integer exponents and indicator vectors of nonempty divisor-closed odd
sets with maximum at most 5001.

For arbitrary real exponents, a numerical product equal to one does not
by itself imply `Va=0`. The theorem is stated as the linear-kernel
assertion above, not as an unrestricted real-power multiplicative claim.

## 2. Exact dual proof and sign convention

The certificate has signed integer prime weights `lambda_p` and positive
integer divisor flows `mu_(d,m)` on 441 edges with `1<d<m`, `d|m`.
Define

\[
\nu_m=\sum_p\lambda_p V_{p,m}
      -\operatorname{outflow}(m)+\operatorname{inflow}(m).
\]

All 2,500 columns satisfy `nu_m>=974`. Therefore, for any vector with
the stated nonnegativity and divisor monotonicity,

\[
\begin{aligned}
\lambda^T Va
&=\sum_m\nu_m a_m
 +\sum_{(d,m)}\mu_{d,m}(a_d-a_m)\\
&\ge974\sum_m a_m.
\end{aligned}
\]

The right side is strictly positive when `a` is nonzero. This contradicts
`Va=0`. The direction of each edge and the signs of its two column
contributions are correct: subtracting outflow and adding inflow in the
slack leaves the positive term `mu_(d,m)(a_d-a_m)` in the displayed
identity.

Only the selected 441 monotonicity inequalities are needed by this
certificate. Full divisor monotonicity implies all of them. No floating
point tolerance, solver status, coefficient cap, normalization of `a`,
or integrality of `a` is used in this proof.

## 3. Independent reconstruction

`verify_monotone_dual.py` imports no discovery evaluator, numerical
solver, matrix builder, or originating verification routine. It rebuilds
every odd column through 5001 using memoized trial-divisor recursion
from the original canonical recurrence. This differs from the
discovery program's SPF source factorization and forward divisor sieve.

The independent checker verifies:

- Every one of the 144 nonzero weight keys is prime and every weight is
  an integer.
- All 441 edges are distinct proper divisibility edges between declared
  odd indices, with positive integer flow.
- All 2,500 complete canonical columns have the claimed strictly
  positive exact slack.
- The minimum is exactly 974, attained at indices 4477, 4683 and 4701;
  the maximum slack is 679552.
- Total outgoing and incoming flow both equal 19248985.
- The six columns at 9, 45, 99, 723, 1455 and 5001 reconstruct the same
  fractions as a separate literal rational recurrence.

The reconstructed columns have 669 prime rows. Every column value,
inflow, outflow and slack is saved in `monotone_dual_review.json`, along
with the certificate and column-data digests. The checker completed
successfully with no failed assertion.

```sh
python research/oeis-2026-12-01/a277439/unit_descent_continuation/verify_monotone_dual.py
```

## 4. Scope limitations

The prime weights have both signs. Thus a coordinatewise nonnegative
valuation vector, as required for integrality, need not contradict the
positive weighted sum. The certificate proves **non-unity**, not
nonintegrality.

Adding a new index can create a column that fails the inequalities;
adding divisibility flows can also consume previously available slack.
No symbolic extension beyond the declared cutoff is supplied by this
finite certificate. The known unrestricted positive odd relation is not
a counterexample to this finite monotone theorem: its coefficients do
not satisfy these divisor-monotonicity constraints.

For actual even roots, the denominator support is divisor-closed and
binary, so the certificate applies whenever its largest child is at
most 5001. It is not being presented as a new consecutive original-root
verification range. A uniform order-cone separator or an actual
unit-preserving descent remains a separate mathematical obligation.
