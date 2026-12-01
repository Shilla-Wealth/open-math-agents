# Individual dyadic sources need not be positive at powers of two

This targeted check tests a possible route to bounding the lower source
aggregate in the exceptional-square work. It establishes two failures
of auxiliary claims, not a failure of A277439.

For `Q>=2`, let

    F_Q(n) = 1_(Q divides n) - sum_(actual children d) F_Q(d).

The checked global identity gives `v2(c(n)) = sum_(j>=1) F_(2^j)(n)`.
It is tempting to bound this sum by asserting nonnegative individual
terms at a highly structured input such as `n=2^k`. Both of the following
stronger claims fail:

| Proposed assertion | Exact counterexample |
|---|---|
| `F_(2^j)(2^k)>=1` whenever `1<=j<=k` | `F_64(65536)=0` (`k=16,j=6`) |
| `F_(2^j)(2^k)>=0` whenever `1<=j<=k` | `F_64(4194304)=-1` (`k=22,j=6`) |

Another checked negative contribution is `F_512(8388608)=-4`.
The full valuations at these three inputs are 522, 14783, and 7610,
respectively, so their sums still exclude `c(n)=n`. The finite check of
`2<=k<=32` found `v2(c(2^k))>k` for every `3<=k<=32`; this inequality
has not been proved for all k. The sourcewise failures do not refute it.

`verify_power_two_sources.py` evaluates only the declared power-of-two
family, using exact integer vectors and elementary factorization.
A separate top-down source-weight expansion audits each of the three
displayed failures without calling the vector evaluator. The saved
JSON records every tested vector and the exact verification scope.

This rules out transferring a generic componentwise-positivity premise
into the special square family. A proof there must control its actual
source sum, or establish additional family-specific restrictions.
No additional Lean module or broader consecutive verification is claimed.
