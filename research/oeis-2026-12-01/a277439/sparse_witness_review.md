# Independent review of three sparse Pell witnesses

Date: 2026-12-01.

**Verdict: all three reported witnesses are independently confirmed.** Each gives a nonzero prime valuation of n/c(n), and therefore excludes c(n)=n at that particular input. This completes the review of these three finite inputs; it does not prove the universal OEIS conjecture. This review is mathematical plus exact executable arithmetic, not a Lean kernel certificate.

The reviewer did not import or call `sparse_prime_witness.py`. Instead, the calculation used a universal small-cofactor signed-path recurrence and certified every witness prime by exhaustive trial division. The independent implementation is `theory/independent_sparse_review.py`; its complete output, including all kernel states and checked neighbor factorizations, is `sparse_witness_review.json`.

## Results

| n | Witness prime p | n=ap+b | v_p(c(n)) | v_p(n/c(n)) |
|---:|---:|---|---:|---:|
| 5,964,153,172,084,899 | 40,572,470,558,401 | a=147, b=-48 | 1 | -1 |
| 34,761,632,124,320,657 | 277,491,455,519 | a=125271, b=8 | 3 | -3 |
| 202,605,639,573,839,043 | 1,816,716,189,251 | a=111523, b=-230 | 1 | -1 |

In every row p does not divide n. Thus the nonzero valuation of c(n) is incompatible with c(n)=n.

## Independent reduction to a small universal kernel

Suppose p is prime, a>=1, |b|<a, and a+|b|<p. Set n=ap+b. Define

\[
C(a,b)=\mathbf1_{b=0}
-\sum_{\substack{q\mid\gcd(a,b-1)\\q\ge2}}
C\!\left(\frac aq,\frac{b-1}{q}\right)
-\sum_{\substack{q\mid\gcd(a,b+1)\\q\ge2}}
C\!\left(\frac aq,\frac{b+1}{q}\right).
\]

The recurrence terminates because each q>=2 strictly decreases a. No support-pruning recursion on the large integer n is used. Under the stated inequalities,

\[
v_p(c(ap+b))=C(a,b).
\]

### Why all other paths are excluded

Expanding the exact valuation recurrence gives signed divisor paths. An edge from x to y has x=qy+epsilon with q>=2 and epsilon=+/-1. A path from n to a terminal t divisible by p therefore has

\[
n=Qt+B,\qquad 0<|B|\le Q-1,
\]

where Q is the product of the edge quotients. The bound follows because the largest radix term in B dominates the preceding terms, while their total absolute sum is at most Q-1.

Since t>=p,

\[
Q\le\left\lfloor\frac{n-1}{p-1}\right\rfloor=a.
\]

The equality uses 0<=a+b-1<p-1. Also B is congruent to b modulo p and

\[
|B-b|\le a-1+|b|<p,
\]

so B=b. Writing t=jp now gives Qj=a. In particular every edge quotient on a contributing path divides a. For its first edge n=qy+epsilon, q also divides b-epsilon, giving exactly the gcd restrictions in the displayed kernel.

All contributing terminal indices are below p^2, so their p-valuation is exactly1. The zero-edge contribution is1 when b=0 and0 otherwise. Conversely each kernel path ending at b=0 gives a valid divisor path: all its indices are positive, the edge quotient is at least2, and its child is a proper divisor of x-epsilon. This establishes the kernel formula and excludes any omitted nonzero contributions.

The three range margins a+|b| are respectively195,125279,111753, far below their corresponding primes.

## Explicit small calculations

### First input

Here a=147=3*7^2 and b=-48. The first-step gcds are49 and1, so only q=7 and q=49 are possible:

\[
C(147,-48)=-C(21,-7)-C(3,-1).
\]

The first branch gives C(21,-7)=-C(7,-2)=0 because gcd(7,-3)=gcd(7,-1)=1. The second gives C(3,-1)=-C(1,0)=-1. Hence C(147,-48)=1.

The unique nonzero path uses

\[
d=121717411675202=3p-1,\quad n=49d+1.
\]

### Second input

Here a=125271=3^2*31*449 and b=8. The first-step gcds are1 and9, so

\[
C(125271,8)=-C(41757,3)-C(13919,1).
\]

The first term is0: both relevant gcds with2 and4 are1. Since13919=31*449,

\[
C(13919,1)=-C(449,0)-C(31,0)-C(1,0)=-3.
\]

Thus C(125271,8)=3. The nonzero branch passes through

\[
d=3862403569368962=13919p+1,\quad n=9d-1,
\]

then reaches p,31p,449p, each with valuation1.

### Largest input

Here a=111523=229*487 and b=-230. The relevant gcds are1 and229, so

\[
C(111523,-230)=-C(487,-1)=C(1,0)=1.
\]

There is exactly one nonzero path:

\[
n=229d-1,\quad d=884740784165236=487p-1.
\]

Two negative recurrence edges give the positive coefficient1.

## Primality and factorization checks

The witness-prime checks use integer square roots and divide by2,3, and every6k+/-1 candidate up to floor(sqrt(p)). This is an exhaustive deterministic primality check, not a probable-prime test.

The following factorizations were also multiplied back exactly, with every listed factor independently checked prime:

| n | n-1 | n+1 |
|---:|---|---|
| 5964153172084899 | 2*7^4*239^2*4663^2 | 2^2*5^2*13^4*45697^2 |
| 34761632124320657 | 2^4*23^2*353^2*5741^2 | 2*3^2*43^2*89^2*11483^2 |
| 202605639573839043 | 2*47^2*6771937^2 | 2^2*229^2*982789^2 |

These verify that both neighbors are composite and retain the advertised Pell square forms. The kernel calculation itself does not depend on these large-neighbor factorizations.
