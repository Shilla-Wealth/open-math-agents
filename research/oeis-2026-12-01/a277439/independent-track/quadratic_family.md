# Two quadratic families: the indices 2p²−1 and 2p²+1

Date: 2026-12-01. This note independently verifies the two quadratic families proposed by the root research track, using the globally valid alias formula audited in `global_kernel_review.md`. Sections 1–5 treat the minus family; sections 6–9 establish the companion plus family and record the combined checks.

**Status:** the following gives mathematical proofs of partial theorems for A277439, together with reproducible exact checks. It is not a proof of the full conjecture, and these families have not been formalized in Lean here.

## Theorem for 2p²−1

Let `p` be prime and set `n=2p²−1`. Then

\[
\boxed{
v_p(c(2p^2-1))=
\begin{cases}
-4,&p=3,\\
-2,&p>3\text{ and }\bigl(p\text{ is Mersenne or }2p-1\text{ is a power of }3\bigr),\\
-3,&\text{otherwise}.
\end{cases}}
\]

The final case includes `p=2`. The restriction `p>3` applies to both alternatives in the middle case: at `p=2`, the number `2p−1=3` is indeed a power of 3, but the odd-prime coefficient calculation does not apply. The two alternatives in the middle case are disjoint for odd primes.

In particular, `c(2p²−1)≠2p²−1` for every prime `p`, since the index is congruent to −1 modulo `p` but the displayed valuation is strictly negative.

For every **odd** prime, this is an index in the residual H2 regime: both neighbors are composite and neither has a prime factor large enough for the previously proved H1 obstruction. The exceptional prime `p=2` gives `n=7`, which is already covered by H1 using the neighbor prime factor 3.

## 1. Universal coefficient identities

Use the centered universal kernel

\[
C(a,b)=\mathbf1_{b=0}
-\sum_{\substack{q\mid a,\ q\mid b-1\\q\ge2}}C(a/q,(b-1)/q)
-\sum_{\substack{q\mid a,\ q\mid b+1\\q\ge2}}C(a/q,(b+1)/q).
\]

We use its established symmetry `C(a,b)=C(a,−b)`, central value `C(a,0)=1`, and support `C(a,b)=0` for `|b|≥a`.

### The offsets 1 at prime and twice-prime coefficients

For an odd prime `p`,

\[
C(p,1)=-1,
\qquad C(2p,1)=-2,
\qquad C(2,1)=-1.
\]

For the first identity, the branch with offset `1−1=0` has only the divisor `q=p` and contributes `−C(1,0)=−1`; the offset-2 branch has no divisor of the odd prime `p`.

At `a=2p`, the zero-offset branch has the three divisors `2,p,2p`, each contributing a central value 1. The offset-2 branch has only `q=2` and contributes `C(p,1)=−1`. Thus `C(2p,1)=−3−(−1)=−2`. The identity for `C(2,1)` follows directly from `C(1,0)=1` and `C(1,1)=0`.

### Two half-offset identities for odd coefficients

For every odd positive integer `A`, define

\[
U(A)=C(A,(A-1)/2),\qquad V(A)=C(A,(A+1)/2).
\]

Then

\[
U(A)=
\begin{cases}
(-1)^s,&A=3^s\text{ for some }s\ge0,\\
0,&\text{otherwise},
\end{cases}
\qquad V(A)=0.
\]

The base values are `U(1)=1` and `V(1)=0`. For `A>1`, the relevant gcds for `U` are

\[
\gcd(A,(A-3)/2)=\gcd(A,3),\qquad
\gcd(A,(A+1)/2)=1.
\]

Thus the only possible recursive quotient is 3, giving `U(A)=−U(A/3)` when `3∣A` and `U(A)=0` otherwise. This proves the displayed formula by removing all factors of 3.

For `V`, the gcds are 1 and `gcd(A,3)` in the opposite order, with the quotient-3 child again of type `V`. Consequently `V(A)=−V(A/3)` when `3∣A`, and is zero otherwise. Its zero base value proves it always vanishes.

### The endpoint identity

For every positive integer `A`,

\[
W(A):=C(A,A-1)=
\begin{cases}
(-1)^r,&A=2^r\text{ for some }r\ge0,\\
0,&\text{otherwise}.
\end{cases}
\]

Here `W(1)=1`. For `A>1`, the branch with offset `A` consists entirely of children `C(A/q,A/q)=0` on the excluded support boundary. The other branch has gcd `gcd(A,A−2)=gcd(A,2)`. Its only possible quotient is 2, with child `W(A/2)`. Thus `W(A)=−W(A/2)` for even `A`, and zero for odd `A>1`.

## 2. Exactly five alias terms

Put `n=2p²−1`. The global alias formula gives

\[
v_p(c(n))=
\sum_{\substack{r\ge1\\p^r\le n}}
\sum_{\substack{a\ge1\\a(p^r-1)<n<a(p^r+1)}}
C(a,n-a p^r).
\]

For `r=1`, the integer band is exactly

\[
2p-1\le a\le2p+2.
\]

Indeed,

\[
2p^2-1=(p+1)(2p-2)+1,
\qquad
\frac{n-1}{p-1}=2p+2.
\]

For `r=2`, both band endpoints equal 2, so only `a=2` occurs. Higher powers do not occur, since `p³>2p²−1` for every prime `p≥2`.

The five terms are therefore:

| Power exponent `r` | Coefficient `a` | Offset `b=n−ap^r` |
| ---: | ---: | ---: |
| 1 | `2p−1` | `p−1` |
| 1 | `2p` | `−1` |
| 1 | `2p+1` | `−p−1` |
| 1 | `2p+2` | `−2p−1` |
| 2 | 2 | −1 |

These band identities even hold at `p=2`; only the later twice-prime coefficient simplification requires `p` odd.

For odd `p`, symmetry and the identities above yield

\[
v_p(c(2p^2-1))
=U(2p-1)-2+V(2p+1)+W(2p+2)-1
=-3+U(2p-1)+W(2p+2).
\]

## 3. Classifying the two corrections

### The power-of-3 correction

If `2p−1` is not a power of 3, then `U(2p−1)=0`.

If `2p−1=3^s`, then `s≥1` and `p=(3^s+1)/2`. Since `p` is odd, `s` must be even: for odd `s`, `3^s+1` is divisible by 4, which would make `p` even. Therefore `U(2p−1)=(-1)^s=1` in every such odd-prime case.

### The Mersenne correction

The value `W(2p+2)` is nonzero exactly when `p+1=2^t`, so `p=2^t−1` is a Mersenne prime. Here `t≥2` and

\[
W(2p+2)=(-1)^{t+1}.
\]

When `p=3`, `t=2` and this correction is −1. For a Mersenne prime `p>3`, the exponent `t` must be odd: an even exponent greater than 2 would give the nontrivial factorization

\[
2^t-1=(2^{t/2}-1)(2^{t/2}+1).
\]

Consequently the correction is +1 for every Mersenne prime greater than 3.

### The corrections cannot coexist

If `2p−1=3^s` with `s≥1` and `p+1=2^t`, then

\[
3^s+3=2^{t+1}.
\]

The left side is divisible by 3 and the right side is not. Thus the corrections are disjoint.

At `p=3`, the first correction is zero, because `2p−1=5`. This proves the stated values −4, −2, and −3 for all odd primes.

For `p=2`, the exact initial recurrence gives

\[
c(2)=2,\quad c(3)=3/2,\quad c(4)=4,
\qquad
c(7)=\frac7{[c(2)c(3)][c(2)c(4)]}=\frac7{24},
\]

so `v₂(c(7))=−3`, completing the theorem for every prime.

## 4. Why the odd-prime family lies in H2

For an odd prime `p`, the two neighbors are

\[
n-1=2(p-1)(p+1),\qquad n+1=2p^2.
\]

Both are composite. Every prime divisor of `n+1` is at most `p`. Every prime divisor of `n−1` is either 2, a divisor of `p−1`, or a divisor of `p+1`. The first two kinds are at most `p`; the last kind is at most `(p+1)/2<p`, because `p+1` is even and at least 4.

Thus every neighboring prime divisor `q` satisfies

\[
q^2\le p^2<2p^2=n+1.
\]

This is precisely the small-neighbor condition left by H1. Since there are infinitely many odd primes, the argument excludes an infinite set of residual H2 indices. It does not address all residual indices.

For `p=2`, the factor 3 of the lower neighbor 6 has `3²≥8=n+1`. Thus `n=7` is correctly separated from the new residual family, even though the same displayed valuation formula includes it.

## 5. Independent exact checks

Run:

```bash
python research/oeis-2026-12-01/a277439/independent-track/check_quadratic_family.py
```

The script uses only Python's standard library and exact integers. It needs no previously saved state. It performs three separate comparisons at each tested prime:

1. An integer valuation sieve directly implementing the canonical proper-divisor recurrence.
2. The general recursive kernel summed over the exact alias bands.
3. The closed piecewise formula above.

All **37 primes `p≤157`** matched, with maximum index **49,297**. This includes all cases of the piecewise formula:

| Case | Tested primes |
| --- | --- |
| Prime 2 | 2 |
| Exceptional value −4 | 3 |
| Power-of-3 correction | 5, 41 |
| Mersenne correction greater than 3 | 7, 31, 127 |
| Ordinary value −3 | 30 remaining primes |

The script additionally checked the endpoint identities at both signs for every `1≤A≤512` (**1,024 checks**) and the two half-offset identities for every odd `A≤512` (**512 checks**). All passed. Exact per-prime alias coefficients and all results are preserved in `quadratic_family_checks.json`.

The finite checks verify the implementation and algebraic specialization. The infinite conclusion rests on the proof above and the globally valid path formula, not on extending the numerical range.

## 6. Companion theorem for 2p²+1

For a prime `p`, define

\[
\alpha(p)=
\begin{cases}
1,&2p+1=5\cdot3^r\text{ for an odd integer }r\ge1,\\
0,&\text{otherwise},
\end{cases}
\]

and

\[
\beta(p)=
\begin{cases}
(-1)^s,&p+1=3\cdot2^s\text{ for an integer }s\ge1,\\
0,&\text{otherwise}.
\end{cases}
\]

Then

\[
\boxed{v_p(c(2p^2+1))=-3+\alpha(p)+\beta(p).}
\]

The two corrections cannot both be nonzero, so the valuation is always one of `−4,−3,−2`. Hence `c(2p²+1)≠2p²+1` for every prime `p`.

The restriction `s≥1` is necessary when writing this formula for all primes. At `p=2`, the equality `p+1=3·2⁰` holds, but the actual valuation is −3 and this exponent-zero case must not supply a correction. The definition of `α` likewise excludes `p=2`, where `2p+1=5·3⁰` has an even exponent.

### Additional coefficient identities

For odd `A`,

\[
R(A):=C(A,(A+3)/2)=0.
\]

The two gcds in its recurrence are `gcd(A,(A+1)/2)=1` and `gcd(A,(A+5)/2)=gcd(A,5)`. The only possible quotient is 5, and its child is `V(A/5)=0`. There is no central source since `(A+3)/2>0`.

For odd `A>3`,

\[
T(A):=C(A,(A-3)/2)=
\begin{cases}
-U(A/5),&5\mid A,\\
0,&5\nmid A.
\end{cases}
\]

Here the gcds are `gcd(A,(A−5)/2)=gcd(A,5)` and `gcd(A,(A−1)/2)=1`. Again the only possible quotient is 5. The excluded central base case is `T(3)=C(3,0)=1`; it is not encountered at `A=2p+1` for an odd prime.

For the near-endpoint coefficients, write `J(k)=C(k,k−1)`, the endpoint function already proved in section 1, and

\[
M(k)=C(k,k-2).
\]

For every positive `k`,

\[
M(k)=\mathbf1_{k=2}-\mathbf1_{3\mid k}J(k/3).
\]

For `k≥3`, this follows from the gcds `gcd(k,k−3)=gcd(k,3)` and `gcd(k,k−1)=1`. The small values `M(1)=0` and `M(2)=1` supply the stated base cases.

For even positive `A`, the recurrence gives

\[
C(A,A-3)
=-M(A/2)-\mathbf1_{4\mid A}J(A/4)-J(A/2).
\]

Indeed the two gcds are `gcd(A,4)` and `gcd(A,2)`, so their quotients are 2, possibly 4, and 2 respectively. No central source occurs because even `A` cannot equal 3.

Now take `A=2p+2` with `p` odd, and put `k=p+1`. Then `k` is even and at least 4. The endpoint recursion implies `J(k)=−J(k/2)`, whether or not `k` is a power of 2. Therefore

\[
C(2p+2,2p-1)
=-M(k)-J(k/2)-J(k)
=-M(k)
=\mathbf1_{3\mid k}J(k/3)
=\beta(p).
\]

The condition `k≥4` removes the exceptional source in `M(2)`.

## 7. Companion alias bands and proof

Let `n=2p²+1` and first suppose `p>3`. The first-power band again consists exactly of `a=2p−1,2p,2p+1,2p+2`, because

\[
n=(p+1)(2p-2)+3,
\qquad
\left\lfloor\frac{n-1}{p-1}\right\rfloor
=2p+2+\left\lfloor\frac2{p-1}\right\rfloor=2p+2.
\]

At the second power, only `a=2` occurs. There are no higher-power terms, since `p³>2p²+1` for `p≥3`.

The five terms for `p>3` are:

| Power exponent `r` | Coefficient `a` | Offset `b=n−ap^r` |
| ---: | ---: | ---: |
| 1 | `2p−1` | `p+1` |
| 1 | `2p` | 1 |
| 1 | `2p+1` | `1−p` |
| 1 | `2p+2` | `1−2p` |
| 2 | 2 | 1 |

Their sum, using symmetry, is

\[
v_p(c(2p^2+1))
=R(2p-1)-2+T(2p+1)+\beta(p)-1
=-3+T(2p+1)+\beta(p).
\]

The term `T(2p+1)` can be nonzero only when `2p+1=5·3^r`, in which case its value is `−(−1)^r`. Since `p` is odd, `2p+1≡3 (mod 4)`, so `r` must be odd and at least 1. Hence `T(2p+1)=α(p)`.

If `α(p)=1`, then reducing `2p+1=5·3^r` modulo 3 gives `p≡1 (mod 3)`. If `β(p)≠0`, then `p+1=3·2^s` gives `p≡2 (mod 3)`. Thus these corrections are disjoint, establishing the claimed range of negative valuations.

### The prime 3

At `p=3,n=19`, the first-power band has the one additional coefficient `a=9`, offset `−8`. This extra term is `C(9,−8)=J(9)=0`, since 9 is not a power of 2. Every other coefficient identity used above is still valid. Both corrections are zero, and the valuation is −3.

### The prime 2

At `p=2,n=9`, the bands differ from the five-term pattern, so this case is handled directly. The initial recurrence gives `c(5)=5/6`, hence

\[
D(8)=c(2)c(4)=8,\qquad
D(10)=c(2)c(5)=5/3,
\]

and

\[
c(9)=\frac9{8\cdot(5/3)}=\frac{27}{40}.
\]

Thus `v₂(c(9))=−3`, agreeing with the stated formula with both corrections zero. The executable check also enumerates its actual alias bands; it does not reuse the odd-prime band endpoints.

## 8. Scope of the companion family

Both neighbors of `2p²+1` are composite:

\[
n-1=2p^2,\qquad n+1=2(p^2+1).
\]

However, unlike the minus family, the plus family is not entirely inside H2. The integer `p²+1` can have a prime factor whose square is at least `n+1`; those instances are already covered by H1. The proof above applies regardless.

Among the tested primes through 157, the plus-family H2 instances occur exactly at

```text
7, 13, 31, 41, 43, 47, 73, 83, 157.
```

This list is a finite classification using exact neighboring factorizations. No claim that the H2 subset of the plus family is infinite is made here. The minus family already supplies an infinite H2 family through all odd primes.

## 9. Combined reproducible verification

The same command in section 5 now checks **both** signs. For every prime `p≤157`, the script independently compares the canonical valuation sieve, all general alias terms, and the appropriate closed formula.

All **74 index cases** passed, with maximum index **49,299**. The plus-family nonbaseline cases in this range are:

| Plus-family valuation | Tested primes |
| --- | --- |
| −4 | 5, 23 |
| −2 from `α` | 7, 67 |
| −2 from `β` | 11, 47 |
| −3 | The other 31 tested primes, including 2 and 3 |

The script checks the exceptional alias bounds at `p=2` and `p=3` explicitly. It also tests the additional coefficient identities for every applicable `A≤512`, bringing the auxiliary total to **2,816 exact checks**: 1,024 endpoint checks, 512 original half-offset checks, 512 companion half-offset checks, 512 second-endpoint checks, and 256 third-endpoint checks. All passed.

The combined per-index records, all alias coefficients, neighboring prime factors, H2 classifications, and case counts are saved in `quadratic_family_checks.json`. These are self-contained checks; no saved full-vector state is required.
