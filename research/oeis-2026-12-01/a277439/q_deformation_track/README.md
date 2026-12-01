# A q-integer deformation and an exact H2 obstruction to its sign argument

Date: 1 December 2026. **A277439 remains unsolved.** This is a new
deformation of the source integers, distinct from the earlier affine
graph lift and from the Laurent kernel polynomials. It supplies an exact
cyclotomic reformulation and rejects two proposed ways to specialize it.

## 1. The source deformation

For a positive real parameter x put

    [m]_x = 1+x+...+x^(m-1).

Keep precisely the original neighboring proper-divisor sets, and define

    c_x(1)=1,
    S_x(n)=D_x(n-1)D_x(n+1),
    c_x(n)=[n]_x/S_x(n).

Here D_x(m) is the product of c_x(d) over 1<d<m with d dividing m.
The original sequence is recovered at x=1. Every factor is positive for
x>0, by induction, so the resulting rational functions are continuous and
have no poles on the positive real axis.

Let j_r(n) be the existing source-modulus response: it obeys the same
additive recurrence, with source 1 when r divides n and zero otherwise.
The classical factorization [n]_x=product_{r|n,r>=2} Phi_r(x) and induction
give the exact identity

    c_x(n)=product_{r=2}^n Phi_r(x)^(j_r(n)).

Thus its exponent of a cyclotomic factor is the already studied
source-modulus response. This is a written identity, not an additional
Lean formalization of rational functions.

The specialization is exact:

    Phi_r(1)=p if r is a positive power of prime p,
    Phi_r(1)=1 otherwise, for r>=2.

For completeness, these values follow inductively by evaluating the
factorization of [r]_x at1. If r=p^a, the proper prime-power divisors
contribute p^(a-1), leaving p. If r has at least two distinct prime
factors, all its prime-power divisors are proper and their values already
multiply to r, leaving1. All other proper cyclotomic values are1 by
induction. Consequently

    v_p(c(n))=sum_{a>=1} j_(p^a)(n),

which is exactly the known prime-power summation. The deformation does
not remove the cancellation between different prime-power orders.

## 2. Formal nonconstancy is insufficient

If the original denominator child set is nonempty, let L be its largest
index. The exponent of Phi_L in S_x(n) is positive: c_x(L) contributes1,
whereas every smaller child has no Phi_L factor. Branch multiplicity, if
present, is retained. Hence S_x(n) is formally nonconstant.

This does not show S_1(n) differs from1. If L is not a prime power, its
cyclotomic value at1 is1; even prime-power contributions can cancel
against other orders of the same prime. This is the exact specialization
gap, not a proof of noncancellation.

## 3. Ordinary parameter-sign preservation fails

Direct cancellation in the small recurrence gives

    S_x(14)=[5]_x/[2]_x².

Therefore

    S_(1/2)(14)=31/36 < 1,
    S_1(14)=5/4 > 1.

The sign relative to1 is not preserved on the positive parameter axis.
This first example is in H1. A symmetric normalization eliminates a
degree bias but does not repair the argument, even in H2.

## 4. Symmetric normalization also crosses the unit value in H2

Replace the source by

    f_t(m)=t^(-(m-1))*[m]_(t²),   t>0.

It is invariant under t↔1/t. For t≠1 it also equals
(t^m-t^(-m))/(t-t^(-1)); its continuous value at1 is m. If δ(n) is the
degree-at-infinity exponent of S_x(n), the symmetric denominator is
t^(-δ(n)) S_(t²)(n). The exponent follows the original additive
recurrence with source m-1.

Take n=26. Its neighbors are25=5² and27=3³, and all their prime factors
have square strictly less than27. Thus this is a genuine H2 index.
The direct denominator children are5,3,9. The source recurrence gives

    c_x(3)=[3]_x/[2]_x,
    c_x(5)=[5]_x/([2]_x[3]_x),
    c_x(9)=[9]_x[3]_x/([2]_x[4]_x[5]_x).

Multiplying yields

    S_x(26)=[9]_x[3]_x/([2]_x³[4]_x),   δ(26)=4.

For the symmetric deformation the exact values are

    S_sym,1(26)=27/32 < 1,
    S_sym,2(26)=1835001/170000 > 1.

Positivity and continuity therefore force a real unit crossing between
t=1 and t=2. This rules out a parameter-uniform unit-exclusion or a claim
that the symmetric deformation always moves away from1. It is not a
counterexample to A277439: its original value is27/32, not1.

The cyclotomic form makes the specialization explicit:

    S_x(26)=Phi_9(x)*Phi_3(x)²/(Phi_2(x)^4*Phi_4(x)).

At x=1 this is3³/2⁵. Formal factor support and real-variable behavior do
not establish a surviving prime coordinate for an arbitrary original n.

## 5. Exact reproduction and remaining requirement

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/q_deformation_track/verify_q_deformation.py
```

The standard-library script evaluates the deformed recurrence with literal
`Fraction` arithmetic, independently checks the displayed formulas, and
checks the normalization through a separate integer degree recurrence.
It needs no index beyond26. Results are in `q_deformation_checks.json`.

A future use of this deformation would need a specialization theorem
particular to x=1 that survives the demonstrated crossings. Neither
formal cyclotomic nonconstancy nor positive-parameter sign preservation
provides that theorem.
