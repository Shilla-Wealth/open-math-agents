# A negative largest-own-prime coordinate in a squarefree H2 neighbor

Date: 1 December 2026. **A277439 remains unsolved.** This exact example
refutes a stronger nonnegativity claim; it does not refute the original
conjecture. The previously checked squarefree example at root 24678 had
a zero largest-own-prime coordinate. Here that coordinate is negative.

Take

\[
n=298350,\qquad n-1=298349\text{ prime},\qquad
n+1=m=61\cdot67\cdot73=298351.
\]

Every prime factor of the composite neighbor has square below `n+1`,
so this is an actual H2 root. Its denominator product is exactly
`S(n)=D(m)`, because the opposite neighbor is prime.

| Proper divisor d of m | 61 | 67 | 73 | 4087 | 4453 | 4891 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| v_73(c(d)) | 0 | 0 | 1 | -4 | 1 | 1 |

Thus

\[
\boxed{v_{73}(D(m))=-1.}
\]

The other own coordinates are `v_67(D(m))=1` and `v_61(D(m))=0`.
Largest-own-prime nonnegativity therefore fails even with a squarefree
three-prime neighbor, a prime opposite neighbor, and strict H2 bounds.

## Short coefficient explanation

The only negative contribution in the displayed row is

\[
4087=61\cdot67=56\cdot73-1<73^2.
\]

The exact coefficient interval is the singleton `{56}`. The centered
kernel recurrence gives

\[
C(7,1)=-1,\quad C(14,1)=-2,\quad C(28,1)=-3,\quad C(56,1)=-4.
\]

Reflection gives `C(56,-1)=-4`. Equivalently the checked cofactor theorem
at `p=73,t=61*67` gives

\[
v_{73}(D(73t))=\tau(t)-1+v_{73}(c(t))=3-4=-1.
\]

The proper divisors of `t` are 1, 61 and 67, all below 73, as required.
The positive terms at 73, `61*73` and `67*73` each have valuation one.

## Original input and verification

This input is excluded by the original recurrence: because 67 does not
divide `n` and the opposite neighbor is prime,

\[
v_{67}(c(n))=-1\ne0=v_{67}(n).
\]

The fixed-input checker `verify_squarefree_failure.py` reconstructs
every needed canonical value as an exact `Fraction`, using exhaustive
trial-divisor lists. It checks the neighboring primality and
factorization, all three own-prime sums, the coefficient explanation,
and the original root. The complete reduced `D(m)` has a 306-bit
numerator and an 853-bit denominator; both integers are retained in
`squarefree_failure_checks.json`.

An independent implementation in `../principal_gap_review/` reconstructs
the full prime-exponent vectors by ascending propagation, rather than
this recursive rational computation, and agrees with the result. This
is an exact computational audit, not a Lean theorem or external review.

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/cofactor_sign_extension/verify_squarefree_failure.py
```

No interval verification or unrestricted sign theorem is claimed.
