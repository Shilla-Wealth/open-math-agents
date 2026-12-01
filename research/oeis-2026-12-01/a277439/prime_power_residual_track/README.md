# A targeted prime-power test of the integral residual

1 December 2026. **A277439 remains unproved.** This calculation was chosen
to test a possible sign argument on prime powers, including the earlier
own-prime and largest-prime cancellations. It does not extend the original
conjecture's verification interval.

Use the already proved integral basis `2,c(p)` for odd primes `p`, and
let `T` be the additive coordinate with `T(2)=1` and `T(c(p))=0`.
Write `t(n)=T(c(n))`, `H(p)=T(p)`, and `U(m)=T(D(m))`. The exact
well-founded recurrences are

\[
H(2)=1,\qquad H(p)=U(p-1)+U(p+1)\quad(p\text{ odd prime}),
\]
\[
U(m)=\sum_{1<d<m,\ d\mid m}t(d),\qquad
t(n)=\sum_{p\mid n}v_p(n)H(p)-U(n-1)-U(n+1).
\]

`probe.py` evaluates only the dependency closures required by the declared
parameters `(p,top exponent)=(3,21),(5,5),(7,3),(17,5),(47,3)`.
The cases `7^4`, `17^6`, and `3^22` are previous coordinate-cancellation
examples; `47^3` is the smooth maximal-child example. The small prime 5
provides a comparison. Results are in `probe_results.json`.

## A sign shortcut fails

At the ninth power of 3,

\[
t(19683)=10>0.
\]

Therefore the proposed assertion that every odd composite prime-power
term has negative residual is false. Since `H(3)=1`, this also gives

\[
T(S(19683))=9-t(19683)=-1,
\qquad S(n)=D(n-1)D(n+1).
\]

The separate literal-rational calculation in
[`../odd_root_pair_track/verify_height_failures.py`](../odd_root_pair_track/verify_height_failures.py)
independently reproduces the result, with
`U(19682)=-234` and `U(19684)=233`. It constructs canonical fractions
first and then eliminates their ordinary prime columns; it does not
import this scalar evaluator. Thus the unrestricted odd-root positivity
route fails as well.

This failure is **H1**, because `19682=2*13*757` and `757^2>19684`.
It is not a failure of an H2-only assertion. Nor is it an original
counterexample: its nonzero residual certifies `S(19683)!=1`.

## What the other rows do and do not establish

The complete saved rows include further positive individual terms at
`3^11,3^17,3^19,3^21`. Every cumulative value

\[
U(p^{j+1})=\sum_{i=1}^j t(p^i)
\]

in the declared cases is negative once `j>=2`. No universal sign for
these cumulative products has been proved. Individual-term positivity
neither proves nor disproves such a cumulative assertion. The distinct
H2-only paired-root question and its failed local induction steps are
stated in [`../odd_root_pair_track/README.md`](../odd_root_pair_track/README.md).

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/prime_power_residual_track/probe.py
```

The script uses only Python's standard library and exact integers. Its
critical sign failure has independent rational verification; the other
rows are explicitly scoped computational observations.
