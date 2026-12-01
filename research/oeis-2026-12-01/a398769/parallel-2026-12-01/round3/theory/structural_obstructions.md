# Round 3: exact obstructions to valuation-only proof routes

## Status

The target of this investigation is still the unproved inequality

    2*v_3(A) <= s_10(A)-1

for every nonempty decimal word A over {1,3}. No proof or counterexample
to that inequality was obtained here. The original A398769 statement
also remains open.

This note records new exact obstructions to several relaxations of the
proposed proof. They identify information a successful argument must
retain. They are not counterexamples to A398769.

## 1. Positivity, density, height at most 3, and odd endpoints are insufficient

The integer

    A=1112211=3^5*4577

has no zero digits, all coefficients of its decimal polynomial lie in
{1,2,3}, both endpoint coefficients are 1, and its coefficient sum is 9.
Yet 2*v_3(A)=10>8. Also

    13122=2*3^8

has coefficient sum 9. Thus a proof that uses only positivity, density,
the upper bound 3 on coefficients, or endpoint parity would prove a
false generalization. The exclusion of coefficient 2 at every position
has to enter somewhere.

## 2. Grouping the digit tokens loses an essential endpoint condition

Expand a digit 1 at position i as one token 10^i and a digit 3 as three
copies of 10^i. There are W=s_10(A) tokens. In their order of increasing
exponent, adjacent exponents differ by 0 or 1 because the original word
has no zero digits.

If W is a multiple of 3, group consecutive triples. Every triple,
after division by 3, has one of the forms

    10^i, 4*10^i, 7*10^i, 37*10^i,

corresponding to exponent patterns (i,i,i), (i,i,i+1), (i,i+1,i+1),
or (i,i+1,i+2). Every resulting factor is 1 modulo 3. This recovers
the familiar initial divisibility restriction W=0 modulo 9 for v_3(A)>=2.
It does not give a class closed under further division.

In particular, treating each consecutive block of tokens as an allowed
smaller word is invalid: a block can end inside a digit-3 triple and
therefore have endpoint coefficient 2. That relaxation already permits

    B=21111111=3^7*9653,
    coefficient sum(B)=9.

It is exactly the first nine tokens, read from the units end, of the
allowed word 31111111; the tenth token is 10^7. Thus the failure is not
an artificial zero coefficient or a gap between exponents. A carry
induction using token blocks has to track the unfinished endpoint
coefficient and its interaction with the next block. Positivity and
the number of tokens alone do not supply the proposed bound.

## 3. The full shifted coefficient-valuation profile does not determine the value

For the decimal digit polynomial f(X), write

    f(1+X)=sum_t M_t X^t,
    M_t=sum_(i>=t) a_i*binom(i,t).

Then A=f(10)=sum_t 9^t M_t. Newton polygons of f(1+X) see the valuations
v_3(M_t), but not the units which can cancel at X=9.

Here are two examples inside the exact alphabet, both with odd length 21
and digit sum 27:

    A_low  =311111111111111131113,  v_3(A_low)=4,
    A_high =313111111111111131111,  v_3(A_high)=12.

Every coefficient M_t is positive, and the two complete valuation
profiles are identical:

    [3,1,1,0,0,1,1,1,0,0,0,1,1,1,1,1,1,0,0,0,1].

Their difference is 2*(10^18-1), whose valuation is 4. The complete
coefficient lists and exact unit quotients are in
`structural_obstructions.json`.

A shorter even-length pair isolates the same effect:

    111311111313 has valuation 2,
    111311111331 has valuation 8.

Their shifted coefficients differ only at M_1, which is respectively
86 and 88; both are 3-adic units. All other coefficients, including
M_0=18, are equal.

These examples refute the claim that the shifted valuation profile,
or the associated Newton polygon, determines v_3(f(10)). They do not
rule out proving a uniform upper bound by an argument which also
controls the unit coefficients.

## 4. Local information about the base cannot give the desired bound

Fix the polynomial

    f(X)=X^4+3X^3+3X^2+X+1,
    f(1)=9.

Its coefficients belong to {1,3}; they are positive and dense. We have

    f(10)=13311=3^3*493,
    f'(10)=4961=2 modulo 3.

The simple-root form of Hensel's lemma therefore gives, for every r>=3,
an integer a_r with

    a_r=10 modulo 27,
    f(a_r)=0 modulo 3^r.

Choose b_r to be the even one of a_r and a_r+3^r (using a representative
0<=a_r<3^r). Then b_r is a positive even integer, b_r=10 modulo 27,
and

    v_3(b_r-1)=2,
    v_3(f(b_r))>=r.

Thus the coefficient sum stays fixed at 9 while the value's valuation
is unbounded, even with the base's parity and exact value of v_3(b-1)
matching base 10. For example,

    b=280,
    f(b)=6212651481=3^5*25566467.

This is an unrestricted obstruction to any proof relying only on
coefficient positivity/parity/density and v_3(b-1)=2. Such a proof would
apply to all the b_r and be false. A proof for base 10 must use its
actual value or size, or equivalent additional information. This
construction does not vary the base in the original conjecture and
does not refute that conjecture.

## 5. Primary literature checked

Vichian Laohakosol, *A p-adic lower bound for polynomial evaluated at an
algebraic number*, ScienceAsia 24 (1998), 129–132:

https://scienceasia.org/1998.24.n2/v24_129_132.pdf

The paper gives a general height-based lower bound for the p-adic
absolute value of F(alpha). At the rational integer alpha=10, its
specialization provides no useful replacement for the elementary
size estimate

    3^v_3(F(10)) <= |F(10)| <= H(F)*sum_(i=0)^deg(F) 10^i.

For coefficient height at most 3 this only gives a valuation bound
of approximately 2.096 times the decimal length. The proposed weighted
bound is substantially smaller. In particular this general result
does not use the exclusion of coefficient 2 identified in Section 1.

Lajos Hajdu and Nora Varga, *Diophantine equations for polynomials with
restricted coefficients, I (power values)*, Bulletin of the Australian
Mathematical Society 106 (2022), 254–263, Theorem 2.1:

https://math.unideb.hu/sites/default/files/inline-files/de_i_revised.pdf

This theorem supplies effective perfect-power bounds for polynomials
with coefficients supported on a fixed prime set. Its exponent bound
depends on both the degree and the rational coefficient b in
F(x)=b*y^n. Here the degree varies, and setting y=3 makes b the
uncontrolled quotient F(10)/3^v_3(F(10)). Consequently it does not
yield the uniform weighted inequality being sought. No uniform
quantitative statement absent from the paper is being assumed.

## Reproducibility and remaining gap

Run

```sh
python verify_structural_obstructions.py --output structural_obstructions.json
```

It uses integer arithmetic to reconstruct all polynomial expansions,
check exact valuations and unit quotients, compare complete Taylor
valuation profiles, and verify the first 28 Hensel lifts. Hensel's
lemma proves the quantified construction in Section 4; checking those
lifts is a reproducibility check, not the basis for extrapolating it.

The original proposed inequality still needs a mechanism controlling
the unit-dependent carries at the specific argument 10 for all word
lengths. The attempts above did not supply such a mechanism. No
unproved inequality has been added to the canonical Lean statement.
