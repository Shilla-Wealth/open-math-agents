# Independent audit of the doubled odd floor-carry theorem

Date: 1 December 2026. Reviewed
`../binary_descent_second_track/CARRY_CONSTRUCTION.md` independently
against `statements/oeis-a277439.lean`.

**Accepted:** for every integer `N >= 2`,

\[
\frac{F_{\rm odd}(2N)}{F_{\rm odd}(N)^2}\notin\mathbb Z,
\qquad
F_{\rm odd}(N)=\prod_{\substack{3\le d\le N\\d\text{ odd}}}
c(d)^{\lfloor N/d\rfloor}.
\]

The asymmetric sufficient condition in the originating note is also
accepted. These theorems exclude specified families of binary odd
products. They do not prove unrestricted binary odd nonintegrality,
the H2 cancellation claim, or the canonical A277439 statement.

## 1. Independent reconstruction of the prime band

Write `e_p(k) = v_p(c(k))`. All canonical values at positive indices
are positive rationals, by induction. If `p` is an odd prime, induction
first gives `e_p(h) = 0` for `1 <= h < p`: all children are smaller
than their parent, and the direct source has zero p-valuation.

For `2 <= d < 2p-1`, every nontrivial proper-divisor child is at most
`(d+1)/2 < p`. Hence

\[
e_p(d)=v_p(d)={\bf1}_{d=p}.
\]

Now take an odd `k` with `3 <= k < 3p`. Each child has size at most
`(k+1)/2 <= (3p-1)/2 < 2p-1`. Thus only a child equal to `p` can
contribute to its p-coordinate. The even neighbors `k-1,k+1` are below
`3p`; the only even positive multiple of `p` available as such a
neighbor is `2p`. The child `p` consequently occurs exactly at
`k = 2p-1` or `k = 2p+1`, and at most once. The only odd source index
divisible by `p` in this range is `k=p`. Therefore

\[
\boxed{e_p(k)={\bf1}_{k=p}
       -{\bf1}_{k=2p-1}-{\bf1}_{k=2p+1}}
\quad(3\le k<3p,\ k\text{ odd}).
\]

This derives the band directly from the canonical recurrence, including
the smallest odd prime `p=3`, with no unproved global invariant.

## 2. Carry coefficients and the prime interval

The doubled product has exponents

\[
w_d=\lfloor2N/d\rfloor-2\lfloor N/d\rfloor\in\{0,1\}.
\]

If `2N/3 < p < N`, then `2N < 3p`, `w_p=0`, and both `2p-1`
and `2p+1` are in `(N,2N]`, with carry coefficient one. The band
gives valuation `-2`. If `p=N` is an odd prime, only `2p-1` is in
the product and the valuation is `-1`. These negative valuations
prove nonintegrality; no smaller-prime coordinate is assumed positive
or nonnegative.

I independently opened the primary paper and visually inspected the
theorem on printed page 180 (PDF page 4):

Jitsuro Nagura, *On the interval containing at least one prime number*,
Proceedings of the Japan Academy **28** (1952), 177–181,
[primary PDF](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf).

Its parameter `n=2` states that for every real `x >= 8` there is a
prime satisfying the **strict** inequalities `x < p < 3x/2`.
Substitution `x=2N/3` therefore supplies the required odd prime for
every `N >= 12`. Both the threshold and the strict upper endpoint are
as used in the originating note. This is a cited classical theorem,
not an assertion inferred from the finite verification.

## 3. Independent exact finite boundary

`review_floor_carry.py` imports neither the originating implementation
nor its saved results. It transcribes the literal `i=1,...,n-1`
quotient recurrence from the canonical Lean definition using Python
`Fraction`. It evaluates only `N=2,...,11`. It checks equality of the
floor-product quotient with the binary product, nonintegrality, the
displayed prime valuation, and the upper-band coordinate pattern.

| N | Exact doubled carry product | Witness prime | Valuation |
| ---: | ---: | ---: | ---: |
| 2 | 3/2 | 2 | -1 |
| 3 | 5/6 | 3 | -1 |
| 4 | 35/144 | 3 | -2 |
| 5 | 189/640 | 5 | -1 |
| 6 | 231/12800 | 5 | -2 |
| 7 | 429/22400 | 5 | -2 |
| 8 | 11583/802816 | 7 | -2 |
| 9 | 60775/130056192 | 7 | -2 |
| 10 | 46189/2341011456 | 7 | -2 |
| 11 | 4199/17301504 | 11 | -1 |

All checks passed; the reproducible output is
`floor_carry_review_results.json`. Together with the preceding proof,
these cases complete the theorem for every `N >= 2`.

## 4. Asymmetric extension

Let `0 <= a <= b`, `R=a+b >= 24`, and `b <= 2a-3`. The same
published theorem with `x=R/3` gives an odd prime

\[
R/3<p<R/2.
\]

The parameter inequality rearranges to `b <= 2R/3-1 < 2p-1`.
Since `2p < R` and both are integers, `2p+1 <= R`. Thus both
companions lie in `(b,R]` and exceed `R/2`, so each has carry
coefficient one. The p-coordinate is `w_p-2`, with `w_p` equal to
zero or one, and is therefore negative. More explicitly,
`p <= b < 2p` and `2p < R < 3p` give

\[
v_p(C(a,b))=-1-{\bf1}_{p\le a}<0.
\]

All rounding and endpoint conditions in this extension are valid.
The note correctly leaves the full asymmetric family unresolved.

Run the independent finite audit from the repository root:

```sh
python research/oeis-2026-12-01/a277439/paired_arithmetic_second_track/review_floor_carry.py
```

This is a written proof with an independently checked finite boundary
and an explicit external prime-interval theorem. It is not a Lean
formalization or a solution of A277439.
