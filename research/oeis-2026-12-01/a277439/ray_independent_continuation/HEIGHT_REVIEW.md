# Independent review of the odd-H2 height counterexamples

The two negative height witnesses in
`../odd_height_h2_continuation/verify_height_failure.py` and its generated
`height_failure_audit.json` are correct. They refute residual-height positivity
for odd H2 roots, including the proposed restriction to ordinary `S_2 = 0`.
They do not refute A277439: their full denominator products are nonunit.

## Mathematical and implementation audit

For every odd prime `p`, every proper divisor of either `p-1` or `p+1`
is strictly below `p`. Recursive descent therefore gives an ordinary prime
valuation column for `c(p)` with coefficient one at `p` and support at primes
at most `p`. Since `c(2)=2`, the columns for `2,c(3),c(5),...` form an integral
triangular basis. Removing the largest remaining odd prime column terminates
and uniquely determines the residual exponent `T` of `2`. This justifies the
verifier's `normal_form` operation, including negative intermediate exponents.

The verifier builds canonical columns directly from the original recurrence.
Its two proper-divisor lists preserve multiplicities between the two neighbor
branches; square divisors occur only once within a branch. Cached factor maps
are copied before subtraction. Its height computation uses the whole ordinary
prime vector, not the ordinary exponent at `2` alone. Both branches are fully
retained, and the fixed odd roots have composite even neighbors, so the stated
H2 check is the required one for these cases.

The verifier also evaluates the original products as exact `Fraction` values
and reconstructs each product both from its ordinary prime exponents and from
its reported prime-`c` basis coefficients. Both reconstructions are valid; no
floating-point or sign estimate enters the calculation.

## Independent calculation

`review_height.py` does not import the reviewed verifier or the original
scalar-height evaluator. It generates proper divisors from prime
factorizations, evaluates exact canonical fractions, and calculates height by
the scalar recurrence

\[
T(c(2))=1,\qquad T(c(p))=0\quad(p\text{ odd prime}),
\]
\[
H(2)=1,\qquad H(p)=\sum_{d\text{ child of }p}T(c(d)),
\]
\[
T(c(n))=\sum_{p\mid n}v_p(n)H(p)
          -\sum_{d\text{ child of }n}T(c(d)).
\]

The scalar recurrence follows by applying the basis coordinate `T` to
`c(n)=n/S(n)` and, at odd primes, to `p=c(p)S(p)`. It provides a distinct route
to the coefficient obtained by the reviewed triangular elimination. The
independent literal fractions also match both coordinate reconstructions in
the saved artifact.

| Root `n` | `T(D(n-1))` | `T(D(n+1))` | `T(S(n))` | Ordinary `v_2(S(n))` | Ordinary `v_3(S(n))` |
|---:|---:|---:|---:|---:|---:|
| 99 | -1 | 7 | 6 | 0 | -1 |
| 1405 | 27 | -37 | -10 | -47 | 47 |
| 243587 | -910 | -2 | -912 | 0 | 1307 |

All three roots satisfy H2. In particular, the witness `243587` has neighbors
`2*7*127*137` and `4*3*53*383`; its ordinary `2` coordinate vanishes, but its
residual height is negative and its ordinary `3` coordinate is nonzero.

The saved independent result is `height_review_checks.json`; all assertions
passed, using 546 scalar-height states and 595 literal-fraction states.

Reviewed artifact SHA-256 values:

- Verifier: `d3a612f30ab254ea357c4c1a078e7bf5cbe706a43f00c16a4bd9120f122ed175`.
- JSON: `ca2d8e3dd048adeae870558f6d538c3180408481a9153e7f057b6c47022e26f2`.

This is an independent computational and mathematical review of the declared
finite witnesses. It neither proves nor disproves a general nonvanishing
statement for residual height.
