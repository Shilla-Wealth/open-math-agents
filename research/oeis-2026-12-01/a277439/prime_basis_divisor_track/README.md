# Testing the odd-prime basis on actual divisor products

1 December 2026. **A277439 remains unsolved.** This is a targeted
falsification of a concrete new inequality, with an independent exact
audit of its failure inside H2. It does not extend the saved original
conjecture scan.

## The proposed invariant

The positive rationals `2,c(p)` for odd primes `p` form an integral
multiplicative basis: their ordinary prime-exponent columns are triangular
with diagonal one. There is consequently a unique additive integer-valued
homomorphism `T` on positive rationals such that

    T(2)=1,       T(c(p))=0 for every odd prime p.

Its ordinary-prime weights satisfy

    T(p)=-sum_(q<p) v_q(c(p)) T(q).

The complete normal-form and integer-relation proofs are in
`../integer_relation_track/README.md`. This pass tests whether their
residual scalar has a useful sign after the actual divisor set is restored.
The proposed statement was `T(D(m))<=0` for odd `m`, with strict inequality
when `Omega(m)>=3`. This is a specific statement about the complete
proper-divisor product, not an arbitrary positive combination of terms.

## Exact failures

A single declared prefix through 2001 gives the first positive example

    m=711=3^2*79,       T(D(711))=5.

The proposed strictness also fails:

    m=1455=3*5*97,      T(D(1455))=0.

The first odd composite term with zero residual is `c(51)`. These facts
prevent transferring the triangular independence of prime columns to a
sign theorem about composite columns or their divisor products.

The two divisor-product failures above have a large own prime. To test
whether the required H2 restriction repairs the inequality, exactly six
previously saved H2 roots were evaluated:

| Original root n | T(D(n-1)) | T(D(n+1)) | T(S(n)) |
| ---: | ---: | ---: | ---: |
| 26 | 0 | -2 | -2 |
| 594 | 0 | -43 | -43 |
| 18230 | 0 | 8 | 8 |
| 24678 | 0 | -201 | -201 |
| 58906 | -2901 | 0 | -2901 |
| 59562 | 0 | -468 | -468 |

Here `S(n)=D(n-1)D(n+1)`. In particular `18229` is prime and
`18231=3*59*103`, with `103^2<18231`. Thus the positive residual at
18230 occurs in genuine H2, even with a prime opposite neighbor. At 26,
both neighbors `25,27` are composite and `S(26)=27/32`, giving residual
-2. A fixed sign of this homomorphism fails on the actual H2 products.

The same initial 2001 prefix contains 161 even non-twin H2 roots. The
only zero residual in that finite sample is at 10. This observation is
not a universal nonvanishing claim; already `S(10)=3/2` has residual zero
while it is not one. The full vector of odd-prime normal-form coordinates
is still necessary whenever the scalar vanishes.

## Reproduction and independent review

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/prime_basis_divisor_track/targeted_normal_form.py
python research/oeis-2026-12-01/a277439/prime_basis_divisor_track/selected_h2_products.py
python research/oeis-2026-12-01/a277439/six_step_track/review_prime_basis.py
```

The first implementation propagates exact integer prime-exponent vectors
forward by a smallest-prime-factor sieve; the second computes only the
requested dependency closures recursively. Neither uses floating-point
decisions. Both save complete valuation certificates and the declared
scope in JSON.

The independent reviewer used a separately written literal `Fraction`
recurrence and reconstructed all required weights from those rational
values. It checked the full 25-coordinate sum at 18230, the opposite
sign at 26, both H2 factorizations, and all 169 odd-prime basis constraints
through the largest needed prime 1013. See
`../six_step_track/PRIME_BASIS_REVIEW.md` and its saved exact certificate.

This settles the failure of the fixed-sign route. It does not settle the
Boolean feasibility conditions for the full neighboring divisor sets in
the integer-relation description.
