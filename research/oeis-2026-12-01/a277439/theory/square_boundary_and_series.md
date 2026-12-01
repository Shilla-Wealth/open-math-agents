# Further A277439 theory checkpoint

Date: 2026-12-01. These are mathematical research notes, not kernel-checked proofs of the full conjecture.

## 1. A valuation formula immediately beyond the large-prime range

For an odd prime p,

\[
v_p(c(p^2+1))=
\begin{cases}
-1+(-1)^{r+1},&p+1=3\cdot2^r,\\
-1,&\text{otherwise}.
\end{cases}
\]

In the exceptional line r>=1. Thus the p-coordinate vanishes precisely for primes of the form p=3*2^r-1 with r odd. The first two are p=5 (n=26) and p=23 (n=530). This does not settle those exceptional inputs, or the full remaining smooth-neighbor case.

### Path proof

Use the signed divisor-path expansion from the large-prime lemma. A nonempty path from n=p^2+1 to a p-divisible terminal t has

\[
n=Qt+B,\qquad 0<|B|\le Q-1,\qquad Q\le p+1.
\]

Every terminal is smaller than p^2 and has p-valuation 1. Since B is congruent to 1 modulo p, only B=1 and B=-(p-1) are possible.

- If B=1, Q(t/p)=p. Primality forces Q=p, t=p, and a single-edge path; its contribution is -1.
- If B=-(p-1), Q(t/p)=p+1 and Q>|B|. Therefore Q=p+1 and t=p. The offset is even, so the first quotient q1 is odd. For a path of length at least two, the maximal absolute offset is at most Q-q1+1. To reach Q-2, we need q1<=3, hence q1=3. Equality in that bound forces all remaining quotients to be 2, and all signs to be negative. There is exactly one such path when p+1=3*2^r, and its length is r+1. Its contribution is (-1)^(r+1).

All 47 odd-prime cases p^2+1<=50,000 agreed with the full prime-exponent computation. This finite check is supplementary to the argument.

## 2. Dyadic removal from the exact generating-series equation

Fix a prime p. Work first over the integers and write

\[
E(x)=\sum_{n\ge1}v_p(c(n))x^n,
\quad F_p(x)=\sum_{j\ge1}\frac{x^{p^j}}{1-x^{p^j}},
\quad A(x)=x+x^{-1}.
\]

The recurrence is equivalent to

\[
E(x)+A(x)\sum_{q\ge2}E(x^q)=F_p(x).
\]

All displayed Laurent expressions are well-defined coefficientwise: E starts in degree at least 2 and every substitution sum has finitely many contributions at any given coefficient.

Set

\[
H(x)=\sum_{a\ge0}E(x^{2^a}).
\]

Then E=H-H(x^2), while the full Lambert series is

\[
\sum_{q\ge1}E(x^q)=\sum_{q\text{ odd}\ge1}H(x^q).
\]

It follows that

\[
H(x)+K(x)H(x^2)+A(x)\sum_{q\text{ odd}\ge3}H(x^q)=F_p(x),
\qquad K(x)=x+x^{-1}-1.
\]

This removes every even dilation factor. The odd-divisor residual remains.

### Exact dyadic conjugation

Let B(x)=x+1+x^{-1}=Phi_3(x)/x. Then

\[
B(x)K(x)=B(x^2).
\]

Therefore J=B H satisfies

\[
J(x)+J(x^2)+A(x)B(x)
\sum_{q\text{ odd}\ge3}\frac{J(x^q)}{B(x^q)}
=B(x)F_p(x).
\]

The dyadic part now has inverse sum_{r>=0}(-1)^r D_{2^r}. Equivalently,

\[
\prod_{j=0}^{r-1}K(x^{2^j})
=x^{-(2^r-1)}\frac{1+x^{2^r}+x^{2^{r+1}}}{1+x+x^2}.
\]

The residual kernel for each odd q is explicit:

\[
\frac{A(x)B(x)}{B(x^q)}
=x^{q-2}(1+x^2)(1+x+x^2)
\frac{1-x^q}{1-x^{3q}}.
\]

The integer coefficients have both signs. Modulo 2, the numerator (1+x^2)(1+x+x^2) becomes 1+x+x^3+x^4, but the infinite odd-divisor residual still remains.

For p=2, consider only the source contribution J0=(I+D2)^(-1)(B F2), before the odd-divisor residual is subtracted. If n=2^a u with u odd and u>1, then

\[
[x^n]J_0=\lceil a/2\rceil+(-1)^a\bigl(v_2(u-1)+v_2(u+1)\bigr).
\]

For u=1 replace the bracketed value by 1. This already has either sign and supplies no direct positive lower bound.

## 3. Characteristic two

Over F2, H(x^2)=H(x)^2 and E=H+H^2. The exact equation becomes

\[
H+(1+x+x^{-1})H^2
+(x+x^{-1})\sum_{q\text{ odd}\ge3}H(x^q)=F_p.
\]

Writing O=sum_{q odd>=3}H(x^q) and K2=1+x+x^{-1}, the binary part is an Artin-Schreier equation:

\[
K_2 H=\sum_{r\ge0}\left[K_2(F_p+A O)\right]^{2^r}.
\]

This is a valid coefficientwise identity, not a nonvanishing theorem. Odd-divisor Mobius inversion cannot be commuted past A, B, or K: substitution changes a multiplier R(x) into R(x^q). Doing so would incorrectly discard the residual.

## 4. Exact obstructions to broad noncancellation shortcuts

There is a small positive unit relation

\[
c(13)c(16)c(24)c(25)=1,
\]

using c13=13/42, c16=64/5, c24=144/5, c25=175/19968.

Even restricting to a divisor-closed set does not prevent cancellation. The product of c(d) over

2,3,4,5,7,8,9,10,11,13,14,15,16,19,21,23,28,29,32,56,57,77,91

equals 1. Its prime-exponent vector was summed exactly and checked to vanish; every proper divisor of every listed index, apart from1, is also listed. See structural_probes.json.

There is also an exact positive-integer linear relation among 16 nonzero denominator vectors S(n), n<=456. See positive_cone_obstruction.json. It proves that no single real linear functional on prime-exponent space can be strictly positive on all nonzero S(n). This does not refute the original conjecture.

Thus a global proof must use the particular pair of neighboring divisor sets, not merely positivity, distinct indices, divisor closure, or a fixed ordering of the multiplicative rational group.

## 5. Jacobi/Hilbert reciprocity route: no completed bridge

For a direct divisor edge n=q d+epsilon, the ordinary Jacobi symbol (n/d) is easy to determine when its usual coprimality and odd-denominator hypotheses hold, because n is congruent to epsilon modulo d. However c(d) includes prime factors introduced at deeper descendants; they need not be coprime to n. The easy residue identity for d therefore does not directly evaluate the symbol of c(d).

Hilbert symbols avoid the coprimality problem and are bilinear on rational squareclasses. An exploratory exact calculation checked the three quaternion algebras (S(n),n-1), (S(n),n), (S(n),n+1), where S(n)=n/c(n). For every nonsquare input through10,000 at least one of these algebras was nonsplit at some finite place. The implementation also checked that each individual algebra had an even number of nonsplit finite places, as required by reciprocity for positive arguments. See hilbert_probe.py and hilbert_probe_results.json.

This is only a finite observation. There is no general implication that simultaneous splitting for those three second arguments makes the first argument a square: for n=3, the nonsquare first argument73 splits against2,3,4 at every place. Any successful proof for the actual S(n) must therefore use further structure of the divisor recurrence. No identity supplying that missing structure was obtained.

The mathematical frontier remains the universal nonvanishing (or nonsquareness) of the specific neighboring denominator product in the smooth-neighbor regime. None of the computations or transformed-series identities above proves it.
