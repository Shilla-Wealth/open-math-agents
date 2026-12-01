# Global odd-coefficient detection and the remaining cancellation gap

Date: 2026-12-01. This is a written mathematical argument with independent exact computational checks. The global alias formula and the arguments below have **not** been formalized in Lean. The frozen `KernelParity.lean` proves the corresponding odd-coefficient sign fact for its kernel; it does not prove a global noncancellation theorem.

## 1. Notation and a positive recurrence

Write

\[
e_p(n)=v_p(c(n)),\qquad S_p(n)=v_p(n)-e_p(n).
\]

The target equality is equivalent to every coordinate of \(S(n)\) being zero.
In the reviewed global alias formula,

\[
e_p(n)=\sum_{k\ge1}\sum_{a(p^k-1)<n<a(p^k+1)} C(a,n-ap^k),
\]

the odd-\(a\) summands have a common sign: \((-1)^n\) for \(p=2\), and
\((-1)^{n-1}\) for odd \(p\). Let \(O_p(n)\) be their sum after removing that
sign. These are nonnegative integers, not absolute values of the full valuation.

They have a useful direct recurrence that needs no alias-band enumeration:

\[
O_p(n)=\sigma_p(n)+
 \sum_{\substack{q\ge3\text{ odd},\ q\mid n-1\\(n-1)/q\ge2}}
 O_p((n-1)/q)
 +\sum_{\substack{q\ge3\text{ odd},\ q\mid n+1\\(n+1)/q\ge2}}
 O_p((n+1)/q),
\]

where \(O_p(1)=0\),

\[
\sigma_2(n)=\mathbf1_{2\mid n},\qquad
\sigma_p(n)=\mathbf1_{n\text{ odd}}v_p(n)\quad(p\text{ odd}).
\]

All displayed divisor sums are finite. Each child index is smaller than its
parent, so this is a well-founded positive recurrence.

**Reason.** In the divisor-path expansion, the alias coefficient is the product
of all edge quotients and the final coefficient \(j\) in a source \(jp^k\).
It is odd precisely when every edge quotient and \(j\) are odd. An odd quotient
flips the parity of the current index at every edge, so every retained path has
the displayed common sign. For \(p=2\), exactly one source at any even integer
has odd \(j\), namely \(k=v_2(n)\). For odd \(p\), all \(v_p(n)\) sources are
retained when \(n\) is odd, and none when it is even. Separating off the first
edge proves the recurrence.

## 2. A global detection theorem for the odd sector

Let \(U_p(n)\) be the odd-\(a\) part of the **denominator** valuation \(S_p(n)\).
The zero-length source must be removed before taking this part:

\[
U_2(n)=\mathbf1_{2\mid n}-(-1)^nO_2(n),
\]
\[
U_3(n)=\mathbf1_{n\text{ odd}}v_3(n)-(-1)^{n-1}O_3(n).
\]

For all \(n\ge2\), \(O_2(n)>0\) except at \(n=3\). Indeed:

- Even \(n\) has the positive source \(\sigma_2(n)=1\).
- If \(n\ge5\) is odd, exactly one of \((n-1)/2,(n+1)/2\) is odd, and that
  quotient is at least 3. It gives an allowed edge to 2, where \(O_2(2)=1\).
- At 3 there is no allowed odd-quotient edge and no source.

Consequently the following exact statement holds:

\[
\boxed{\quad n>2\ \Longrightarrow\
 U_2(n)=0\iff
 \big((n-1)\text{ and }(n+1)\text{ are prime}\big)
 \ \text{or}\ n\in\{3,8,10\}.\quad}
\]

To check the even case, \(U_2(n)=1-O_2(n)\). Every composite odd neighbor
\(m\ne9\) has a proper divisor \(d\ge5\); its quotient is odd and at least 3,
and \(O_2(d)>0\). Thus it supplies an additional positive term beyond the
source. The only exceptional composite odd neighbor is 9, giving \(n=8,10\).
Their other neighbors are the primes 7 and 11. Twin-prime neighbors contribute
no proper-divisor term at all. Odd \(n\ge5\) has \(U_2(n)=O_2(n)>0\).

The two exceptional even indices have

\[
(U_2(8),U_3(8))=(U_2(10),U_3(10))=(0,1).
\]

At \(n=3\), both odd-sector coordinates vanish, but the full vector has
\((S_2(3),S_3(3))=(1,0)\), already giving an obstruction.

Thus, apart from the separately settled \(n=3\), the **odd sector detects every
non-twin input globally**. This is a genuine all-index statement about that
sector. It does not say the full denominator valuation is nonzero.

## 3. Exact even-sector cancellation is the gap

Put \(U=(U_2,U_3)\) and \(V=(S_2-U_2,S_3-U_3)\). The second vector contains
all even-\(a\) aliases, including their zero-length-source correction.
The original two-coordinate obstruction would require \(U+V\ne(0,0)\)
for every non-twin input. Positivity of the odd sector alone does not prove this.

Even within one coordinate, exact cancellation occurs at small indices. For
example, \(S_2(29)=0\) despite \(U_2(29)=4\), and \(S_3(20)=0\) despite
\(U_3(20)=1\). The independent verifier checks these directly against the global
alias recurrence, rather than only relying on the odd-quotient sieve.

Nor can one finish by asserting that the sector vectors never point in opposite
directions. A focused exact sieve through \(10^7\) found these seven
antiparallel examples; all were independently checked by recursive factorization.

| \(n\) | \(U\) | \(V\) | \(V/U\) | \(S=U+V\) |
|---:|---|---|---|---|
| 323320 | (-520, 208) | (380, -152) | -19/26 | (-140, 56) |
| 340947 | (2, 0) | (-494, 0) | -247 | (-492, 0) |
| 386325 | (2, 0) | (-630, 0) | -315 | (-628, 0) |
| 410352 | (-55, 33) | (30, -18) | -6/11 | (-25, 15) |
| 1439760 | (-63, 27) | (70, -30) | -10/9 | (7, -3) |
| 3012618 | (-88, 32) | (99, -36) | -9/8 | (11, -4) |
| 3389628 | (-258, 129) | (190, -95) | -95/129 | (-68, 34) |

These refute a universal orientation rule and a universal dominance rule in
either direction. The last row also refutes the proposed refinement that
antiparallel sectors must have distinct 2-adic orders of their coordinate gcds:
both 129 and 95 are odd. The one-dimensional rows give further odd/odd ratios.

There are also reinforcing collinear examples, such as
\(U=(-124,62),V=(-130,65)\) at \(n=9224\). Their complete list for the checked
range is in `collinear_sectors.csv`.

**Precise remaining gap:** no argument obtained here forbids the exact ratio
\(V=-U\) for the specific pair of neighboring divisor sets. All the displayed
nonzero examples and the finite absence of ratio -1 leave that question open.
The two-prime nonvanishing assertion is itself stronger than the original
conjecture; failure of that assertion would still leave other primes available.

## 4. Reproduction and independent checks

Run from this directory:

```sh
g++ -O3 -std=c++20 -Wall -Wextra -Wconversion sector_geometry.cpp -o /tmp/a277439_sector_geometry
/tmp/a277439_sector_geometry 10000000 > sector_geometry_10000000.log
python verify_sector_examples.py > sector_examples_check.log
```

Observed compiler: GCC 14.2.0 (Debian 14.2.0-19). The sieve completed in about
2.57 seconds in this environment. It uses checked signed 32-bit sums and signed
128-bit determinants and dot products; it aborts on an accumulation overflow.
At the checked bound the largest odd-path count was 24,797 and the largest
absolute valuation was 68,585, well within those ranges.

The full valuation sieve sends each newly computed value to all proper
multiples. The odd-sector sieve separately sends its positive counts only to
odd multiples with quotient at least 3. No global alias bands are enumerated by
this C++ implementation.

The Python verifier uses exact trial-divisor enumeration and memoized recursion,
with no sieve arrays or saved state. It independently checked all 15 nonzero
collinear rows (7 opposite and 8 reinforcing). It additionally checked 1,999
indices, 2 through 2000, against literal `Fraction` values of the canonical
recurrence, and checked both prime coordinates of ten small examples against
direct global alias enumeration. All checks passed. The exact values and finite
scope are preserved in `sector_examples_verified.json`.

The scan observed 16 non-twin zero determinants: the 15 nonzero collinear rows
and the exceptional zero odd-sector vector at \(n=3\). These finite counts are
diagnostics for proposed proof shortcuts, not a proof of the conjecture.
