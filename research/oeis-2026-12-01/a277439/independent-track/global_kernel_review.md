# Independent review of the global alias formula

Date: 2026-12-01. Reviewed sources: `power_neighbor_track/README.md`, section 3, and `power_neighbor_track/universal_kernel_review.py`.

## Verdict and scope

**The global formula is mathematically valid as stated for every prime `p` and every `n≥1`.** The signed-path correspondence has no missing restriction at the prime 2, no strict-boundary error, and no extra noncanonical edges. In particular, it does not require a unique support band or a bound involving `p²`.

This review supplies a mathematical audit and independent exact finite checks. It does not claim that the global formula has been checked in Lean. The formula represents the valuation exactly; by itself it does not establish that some prime coordinate distinguishes `c(n)` from `n` at every non-twin input.

## 1. Precise kernel and formula

For `a≥1` and integer `b`, define

\[
C(a,b)=\mathbf1_{b=0}
-\sum_{\substack{q\mid a,\ q\mid b-1\\q\ge2}}
C(a/q,(b-1)/q)
-\sum_{\substack{q\mid a,\ q\mid b+1\\q\ge2}}
C(a/q,(b+1)/q).
\]

The recursion terminates because its positive first argument decreases. It has `C(a,0)=1`, is symmetric in `b`, and has support `|b|<a`. It is the centered version of the earlier kernel: `C(a,b)=E(a,a+b)` when `a+b>0`; outside that range both are interpreted as zero in the centered extension.

The reviewed identity is

\[
v_p(c(n))=
\sum_{\substack{r\ge1\\p^r\le n}}
\sum_{\substack{a\ge1\\a(p^r-1)<n<a(p^r+1)}}
C(a,n-a p^r).
\]

For `m=p^r≥2`, the inner bounds are exactly

\[
\left\lfloor\frac n{m+1}\right\rfloor+1
\le a\le
\left\lfloor\frac{n-1}{m-1}\right\rfloor.
\]

The strict inequalities are important; their endpoints cannot be replaced by weak inequalities without relying separately on the kernel's zero support.

## 2. Path correspondence

After dropping valuation-zero factors with argument 1, every canonical denominator edge is a labeled edge

\[
x=qy+\varepsilon,\qquad q\ge2,\quad y\ge2,\quad \varepsilon\in\{-1,1\}.
\]

The sign label preserves the distinction between the two neighboring products. If the same child occurs in both products, both edges must be counted, and both are retained by the kernel's two sums.

Expanding the valuation recurrence on its finite decreasing dependency graph gives a sum over paths, including the empty path. A path of length `k` has sign `(-1)^k` and terminal weight `v_p(y)`. If its quotients are `q₁,…,qₖ`, then

\[
n=Qy+B,\qquad Q=q_1\cdots q_k,
\]

where

\[
B=\varepsilon_1+q_1\varepsilon_2+
\cdots+(q_1\cdots q_{k-1})\varepsilon_k.
\]

The radix inequality gives `|B|≤Q−1`. For the empty path, `Q=1` and `B=0`.

Expand the terminal weight as

\[
v_p(y)=\sum_{r\ge1}\mathbf1_{p^r\mid y}.
\]

For a chosen contributing indicator `m=p^r`, put

\[
a=Q(y/m),\qquad b=B.
\]

Then `n=am+b` and `|b|<Q≤a`. Splitting at the first edge sends `(a,b)` to `(a/q,(b−ε)/q)` and supplies exactly the divisibility conditions in the kernel recurrence. This identifies every actual path and chosen prime-power indicator with one kernel path in one alias band.

For the converse, start with any kernel path that terminates at offset zero. Its final first argument is a positive integer `a_final`; set its actual terminal index to `a_final m≥2`. Reconstruct the path upward by `x=qy+ε`. Every step satisfies

\[
x\ge2y-1>y\ge2.
\]

Thus `y` is a genuine proper divisor of the appropriate neighbor `x−ε`, the canonical recursion guard holds, and the quotient lies in its allowed range. In particular, `q≤x`, so reindexing by `q=i+1` does not introduce an index absent from the canonical products. This construction is inverse to the first one and preserves edge multiplicity and path sign.

A nonempty path cannot have total offset zero: `B≡ε₁ (mod q₁)`, while `q₁≥2`. Hence the source `C(a,0)=1` counts precisely the empty path, not an unintended additional loop. The prime-power source expansion intentionally counts a terminal once for each `p^r` dividing it; that multiplicity is exactly its valuation.

## 3. Boundary checks

- **`n=1`:** `c(1)=1`; the outer sum is empty, so both sides are zero.
- **Prime 2:** Every source modulus is still at least 2, which is the only lower bound the reverse path construction needs. The denominator in the upper band endpoint, `p^r−1`, is at least 1.
- **`n=2,p=2`:** The only term is `C(1,0)=1`, agreeing with `c(2)=2`.
- **`n=3,p=2`:** The only nonzero term is `C(2,−1)=−1`, agreeing with `c(3)=3/2`.
- **`n=3,p=3`:** The term `C(1,0)=1` gives the numerator valuation.
- **Argument 1:** Canonical factors `c(1)=1` have zero valuation and cannot reach a terminal divisible by `p^r≥2`; omitting them from the path proof loses no contribution.
- **`p^r>n`:** A decreasing canonical path cannot end at a positive multiple of `p^r`, so no term contributes. There is no need to include higher powers and hope they cancel.
- **Index 0:** The statement's restriction `n≥1` is appropriate. The canonical `c(0)=0` should not be inserted into an ordinary mathematical valuation statement about nonzero rational numbers.

## 4. Independent executable checks

A separate inline Python implementation built the entire coefficient polynomial for each `a≤300`, instead of calling the recursive gcd evaluator. Starting from coefficient 1 at offset 0, it dilated each already-built child polynomial by every divisor `q≥2` and subtracted its shifts by `±1`. This independently recovers all coefficients at once and verifies their strict support and the odd-`a` sign rule.

Separately, exact Python `Fraction` values of `c(n)` were built from proper-divisor lists for the two neighbors. For every `1≤n≤300` and every prime in

```text
2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31
```

the alias sum agreed with the exact rational valuation: **3,300 comparisons, all passed**. Including `n=1` adds 11 checks beyond the theory track's existing 3,289 comparisons for `n=2,…,300`.

These checks support the transcription and endpoint audit. The all-index justification is the path bijection above, not the finite count.

## 5. Exact reformulation of the original denominator coordinates

Write

\[
S_p(n)=v_p(D(n-1)D(n+1))=v_p(n)-v_p(c(n)).
\]

Every central alias has `n=a p^r` and coefficient `C(a,0)=1`. Consequently the central terms sum to `v_p(n)` and cancel the numerator exactly. The remaining identity is

\[
\boxed{
S_p(n)=-
\sum_{\substack{r\ge1\\p^r\le n}}
\sum_{\substack{a\ge1\\a(p^r-1)<n<a(p^r+1)\\a p^r\ne n}}
C(a,n-a p^r).
}
\]

This is a direct exact reduction of the original question to the noncentral alias sums. The missing global theorem would have to show that these sums cannot vanish for every prime at a non-twin index.

## 6. What odd-`a` noncancellation gives globally

For odd `a`, every recursion quotient is odd. Therefore a step changes the parity of the centered offset, and any path ending at offset zero has length congruent to the initial offset `b` modulo 2. All its signs agree:

\[
(-1)^b C(a,b)\ge0.
\]

For odd `p`, all its powers are odd. At odd `a`, `b=n-a p^r` has parity `n−1`, so **all odd-`a` alias terms for all powers of the same odd prime have sign `(-1)^{n−1}`**. For `p=2`, the corresponding common sign is `(-1)^n`.

After removing the central sources and inserting the minus sign for `S_p(n)`, the odd-`a` part of `S_2(n)` has sign `(-1)^{n+1}`, and that of `S_p(n)` for odd `p` has sign `(-1)^n`. Thus the odd-`a` parts for primes 2 and 3 have opposite signs.

This is a genuine global constraint on one part of each coordinate. It does not control the even-`a` part. Exact cancellation of the two parts occurs in both parity classes:

| `n` | `p` | Sum of noncentral `C` with odd `a` | Sum with even `a` | `S_p(n)` |
| --- | --- | ---: | ---: | ---: |
| 29 | 2 | −4 | 4 | 0 |
| 182 | 2 | 5 | −5 | 0 |
| 14 | 3 | −1 | 1 | 0 |
| 133 | 3 | 4 | −4 | 0 |

These are all non-twin indices. They are not counterexamples to the original conjecture: another prime coordinate is nonzero in each case.

The smallest displayed three-adic cancellation is particularly transparent:

\[
v_3(c(14))=C(5,-1)+C(6,-4)=-1+1=0,
\qquad c(14)=56/5.
\]

At `n=29,p=2`, the eight nonzero terms `(r,a,b,C)` are

```text
(1,14,  1,-2), (1,15, -1,-3), (1,16, -3, 3), (1,18, -7,-1),
(1,24,-19, 1), (2, 7,  1,-1), (2, 8, -3, 2), (3, 4, -3, 1).
```

Their sum is zero, agreeing with `c(29)=29/1575`. This also shows why signed cancellation cannot be excluded merely by adding the prime-power bands together.

### Pairing aliases with the same center

For `p=2`, aliases with a common even center `k=a2^r` form a chain of halved first arguments. Grouping them does not automatically restore the odd-`a` sign. For example, at `k=8`, offset `b=−3` and index `n=5`,

\[
C(4,-3)+C(2,-3)+C(1,-3)=1+0+0=1.
\]

The corresponding index is odd, whereas an odd-`a` coefficient at an odd offset must be nonpositive. Thus even this natural pairing has contributions of the opposite sign. Other centers contribute the remaining terms needed for the actual `v_2(c(5))=−1`.

More generally, cancellation can reverse the total sign: `c(35)=70/1377` has `v_2=1`, despite its odd-`a` noncentral sum being −3; its even-`a` sum is 4.

## Unresolved conclusion

The global identity and the aligned odd-`a` contributions are established mathematical deductions. A relation coupling the remaining even-`a` contributions for primes 2 and 3 has not been proved. Neither separate-coordinate noncancellation nor nonvanishing after the same-center pairing follows from the available sign argument.

The finite observation that non-twin `S_2(n)` and `S_3(n)` never simultaneously vanished through 100 million remains a finite observation. The global formula supplies a new exact representation of that question, but the examples above prevent treating the odd-coefficient sign theorem as its proof.

Only this review note was written; no files owned by the theory or formalization tracks were changed.
