# A uniform obstruction to the doubled odd floor-carry construction

Date: 1 December 2026. **A277439 and unrestricted binary odd nonintegrality
remain unproved.** This note excludes an entire proposed construction of
integral binary odd products. Its prime-coordinate argument is an
application of the already reviewed upper band, not a new kernel identity.
The all-parameter conclusion uses the published prime-interval theorem
identified below.

## 1. Automatic distinctness

Define the positive rational number

\[
F_{\rm odd}(N)=\prod_{\substack{3\le d\le N\\d\text{ odd}}}
c(d)^{\lfloor N/d\rfloor}.
\]

For nonnegative integers a,b, set

\[
C(a,b)=\frac{F_{\rm odd}(a+b)}{F_{\rm odd}(a)F_{\rm odd}(b)},
\qquad
w_d=\left\lfloor\frac{a+b}{d}\right\rfloor
     -\left\lfloor\frac a d\right\rfloor
     -\left\lfloor\frac b d\right\rfloor.
\]

The floor identity gives w_d in {0,1}; hence C(a,b) is a product of
distinct odd-index c-values. This enforces the distinctness that was
missing in attempts to compress a positive odd unit relation. It does
not itself ensure integrality.

**Theorem.** For every integer N>=2,

\[
C(N,N)=F_{\rm odd}(2N)/F_{\rm odd}(N)^2\notin\mathbb Z.
\]

For N=0,1 the product is empty and equals one, so these two values must
be excluded. The theorem concerns this particular infinite family. It
does not prove nonintegrality of all binary odd products or settle the
canonical fixed-point question.

## 2. A prime detects both companion indices

Let p be an odd prime, and R<3p. For odd k with 3<=k<=R, the exact
canonical recurrence gives

\[
v_p(c(k))={\bf1}_{k=p}-{\bf1}_{k=2p-1}-{\bf1}_{k=2p+1}.
\tag{1}
\]

Here is a direct proof. Every dependency index of c(k) is at most
(k+1)/2. Consequently it is below 2p-1, and its own dependencies are
below p. Thus in that first dependency layer only the direct source at
d=p can have a nonzero p-coordinate. For odd k<3p, its own source is
nonzero only at k=p. A proper divisor d=p occurs in k-1 or k+1 only
when that neighbor is 2p: a neighbor equal to p would not give a proper
divisor, and 3p is odd while both neighbors are even. The two possible
indices are exactly 2p-1 and 2p+1. This proves (1), including p=3.

Now suppose a<=b, R=a+b, and an odd prime p satisfies

\[
R<3p,\qquad b<2p-1,\qquad 2p+1\le R.
\tag{2}
\]

Both companion indices are larger than a,b but at most R. Since R<3p
and p>=3, both are also larger than R/2. Therefore
w_(2p-1)=w_(2p+1)=1, and (1) gives

\[
v_p(C(a,b))=w_p-2\in\{-2,-1\}.
\tag{3}
\]

In particular C(a,b) is nonintegral. More precisely, (2) implies
p<=b<2p and R<3p, so w_p=1-1_(p<=a) and the coordinate in (3) is
-1-1_(p<=a). This is a structural obstruction, independent of all
smaller-prime signs and of the size of the rational numerator.

## 3. Every nontrivial doubled carry is excluded

Suppose N>=3 and there is an odd prime

\[
\frac{2N}{3}<p\le N.
\tag{4}
\]

The p-index has carry coefficient

\[
w_p=\lfloor2N/p\rfloor-2\lfloor N/p\rfloor=2-2=0.
\]

If p<N, both 2p-1 and 2p+1 lie in (N,2N], so their carry
coefficients are one. Formula (1) gives v_p(C(N,N))=-2. If p=N,
only 2p-1 lies in the permitted range, giving v_p(C(N,N))=-1.

To obtain (4) for all large N, use Jitsuro Nagura's theorem in
*On the interval containing at least one prime number*, Proceedings
of the Japan Academy 28 (1952), 177-181, DOI
[10.3792/pja/1195570997](https://doi.org/10.3792/pja/1195570997).
The theorem on page 180 states that x>=8 guarantees a prime
x<p<3x/2. Applying it with x=2N/3 proves (4), with p<N,
for every N>=12. The primary paper is available as
[a five-page PDF](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf).
This published theorem is an explicit external mathematical input;
the accompanying Python script does not purport to prove it.

The remaining cases have the following exact prime witnesses:

| N | p | v_p(C(N,N)) |
| ---: | ---: | ---: |
| 3 | 3 | -1 |
| 4 | 3 | -2 |
| 5 | 5 | -1 |
| 6,7 | 5 | -2 |
| 8,9,10 | 7 | -2 |
| 11 | 11 | -1 |

For N=2 the product is c(3)=3/2. This completes the all-N proof.

The same prime-interval theorem gives one useful asymmetric extension:
if a<=b, a+b>=24, and b<=2a-3, then C(a,b) is nonintegral.
Indeed choose (a+b)/3<p<(a+b)/2. The hypotheses imply
b<=2(a+b)/3-1<2p-1; the integer upper bound gives
2p+1<=a+b. Thus (2) applies. No conclusion for the full asymmetric
family is asserted.

## 4. Two predeclared factorial-failure inputs

The construction was suggested by the source-modulus cumulation failure
at N=284 and the actual rational factorial-cumulation failure at N=22575.
The former has u_3(284)=-3 but v_3(Q(284))=15; only the latter is an
established nonintegral Q at these inputs. Neither input produces an
exception to the new theorem:

| N | prime p | nonzero odd c-coordinates below 2N | v_p(C(N,N)) |
| ---: | ---: | :--- | ---: |
| 284 | 283 | e_p(283)=1; e_p(565)=e_p(567)=-1 | -2 |
| 22575 | 22571 | e_p(22571)=1; e_p(45141)=e_p(45143)=-1 | -2 |

In both cases v_p(F_odd(N))=1 and v_p(F_odd(2N))=0. Thus the
deficiency occurs at a large prime, regardless of the low-prime
behavior that motivated the construction. The all-index cumulation Q
from ../global_operator_second_track/OPERATORS.md differs from
F_odd; no equality between those two transforms is being assumed.

`carry_construction.py` uses only the standard library. It checks all
small boundary products with the literal `Fraction` recurrence and
trial divisors. At the two declared larger inputs it independently
propagates the canonical scalar valuation through 2N, verifies that
the displayed three odd coordinates are the only nonzero ones, and
sums the exact carry coefficients. It evaluates no other large N,
uses no optimization solver, and computes no large full valuation
vectors. Output is saved in `carry_construction_results.json`.

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/binary_descent_second_track/carry_construction.py
```

This is a written theorem using a cited classical prime-interval result,
with independent arithmetic checks at its finite boundaries and two
selected inputs. It is not a Lean certificate, a new prefix verification
of A277439, or a counterexample to the original conjecture.
