# A counterexample to the balanced H2 sector determinant sign

Date: 2026-12-01. Status: exact finite falsification, independently verified.

The candidate assertion

> If `n` is a non-twin H2 index divisible by six, and `U` is nonzero, then
> `det(U,V)>0`

is false. The first failure found in an ascending search is

\[
n=59562=2\cdot3^3\cdot1103.
\]

Its neighbors are

\[
n-1=59561\quad\text{(prime)},\qquad n+1=59563=7\cdot67\cdot127.
\]

The composite neighbor satisfies the H2 condition because
`127^2=16129<59563=n+1`. The prime neighbor is exempt from this condition,
as in the existing canonical H2 definition. Thus this example does not assert
anything about the further restricted class in which both neighbors must be
composite.

## Exact values

For the canonical recurrence

\[
c(n)=\frac{n}{D(n-1)D(n+1)},\qquad
D(m)=\prod_{\substack{d\mid m\\1<d<m}}c(d),
\]

write `e_p(n)=v_p(c(n))` and `S_p(n)=v_p(n)-e_p(n)`.
The positive odd-quotient recurrences are

\[
O_2(n)=\mathbf1_{2\mid n}+
\sum_{\substack{m=n\pm1,\,1<d<m,\,d\mid m\\m/d\text{ odd}}}O_2(d),
\]

\[
O_3(n)=\mathbf1_{n\text{ odd}}v_3(n)+
\sum_{\substack{m=n\pm1,\,1<d<m,\,d\mid m\\m/d\text{ odd}}}O_3(d).
\]

For even `n`, define `U=(1-O_2(n),O_3(n))` and `V=S-U`. At the example:

| Quantity | Exact value |
| --- | --- |
| `(v_2(n),v_3(n))` | `(1,3)` |
| `(e_2(n),e_3(n))` | `(150,-146)` |
| `(O_2(n),O_3(n))` | `(195,129)` |
| `S` | `(-149,149)` |
| `U` | `(-194,129)` |
| `V` | `(45,20)` |
| `det(U,V)` | `(-194)20-129(45)=-9685` |

The proper divisors of the composite neighbor are
`7,67,127,469,889,8509`; the sum of their `(e_2,e_3)` vectors is `(-149,149)`.

This does **not** refute A277439: the equality `c(n)=n` fails here, already
because `S_2(n)=-149` is nonzero. It also does not refute the weaker proposed
condition `min(S_2,S_3)<0`, which holds at this example. No proof of that
weaker condition is claimed.

## Search scope and arithmetic

`balanced_h2_falsification.cpp` was run with a requested ceiling of 1,000,000
and deliberately stopped upon the first nonpositive determinant, at 59,562.
It evaluated 1,165 non-twin H2 indices divisible by six with nonzero `U`,
including 167 with two composite neighbors. No non-twin H2 candidate had
`U=0` before this stopping point. Thus no assertion about the unvisited
interval `(59562,1000000]` is made.

The exact sieve propagates each computed valuation to all proper multiples.
It propagates each `O` value only to odd multiples with quotient at least
three. At index `n`, all proper divisors of `n-1` and `n+1` are smaller than
`n`, so these accumulated values are complete. An independent ascending
prime sieve computes the largest prime factor of every neighbor. For a
composite neighbor, checking its largest prime factor is equivalent to
checking the H2 inequality for every prime factor.

All state accumulation uses checked signed 64-bit integers with signed
128-bit intermediate arithmetic. Determinants use signed 128-bit products.
Index arithmetic is bounded by the enforced ceiling of 1,000,000. The
largest absolute valuation seen was 2,318, and the largest positive odd
sector value was 804; no overflow check failed.

## Independent verification

`verify_balanced_h2_falsification.py` uses memoized trial-divisor recursion,
with no access to the sieve's intermediate arrays. It recomputes the two
valuation coordinates, both positive odd sectors, and both neighbor
factorizations. It also independently computes the literal rational
recurrence with `fractions.Fraction` and extracts its 2- and 3-valuations.
All checks agree. The recursive closure contains 169 indices; the exact
fraction has a 449-bit numerator and a 410-bit denominator.

The saved results are:

- `balanced_h2_falsification_results.json`: original scoped sieve output.
- `balanced_h2_falsification_verification.json`: independent recursive and
  rational-arithmetic verification.

To reproduce from the repository root:

```sh
g++ -std=c++17 -O3 -Wall -Wextra -Werror \
  research/oeis-2026-12-01/a277439/independent-track/balanced_h2_falsification.cpp \
  -o /tmp/a277439_balanced_h2_falsification
/tmp/a277439_balanced_h2_falsification 1000000 \
  > research/oeis-2026-12-01/a277439/independent-track/balanced_h2_falsification_results.json
python research/oeis-2026-12-01/a277439/independent-track/verify_balanced_h2_falsification.py
```

The bounded falsification task ends here; no extended-range search was run.
