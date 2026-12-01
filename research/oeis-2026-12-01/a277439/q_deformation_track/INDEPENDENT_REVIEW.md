# Independent review of the q-integer deformation

Date: 1 December 2026. **The identities and failed-route examples are
correct. No proof of A277439 is obtained.** This review derives the small
formulas directly and checks the general factorization and specialization
arguments separately from the numerical script.

## 1. Cyclotomic identity and specialization

The source identity

    [n]_x = product_{r|n,r>=2} Phi_r(x)

gives source exponent 1_(r divides n) at each cyclotomic factor. Since
the exact same smaller proper-divisor children are retained, induction
identifies that exponent in c_x(n) with j_r(n). There are no factors
with r>n, and the branch multiplicities agree with the original recurrence.

The evaluation Phi_r(1)=p at prime powers r=p^a and 1 at other r>=2
follows by the stated induction on the divisor factorization of [r]_1=r.
Thus only the sums of j_(p^a) survive in an ordinary prime valuation at
x=1. It is not valid to infer a surviving prime coordinate from the
nonvanishing of an individual j_r.

If the denominator child set has largest member L, only c_x(L) among
those children can supply a Phi_L factor, and its exponent is one.
Therefore its total denominator exponent is the positive multiplicity
of L. Distinct cyclotomic factors have distinct primitive-root zero sets,
so this proves formal nonconstancy. It does not repair the specialization
gap just described.

## 2. Ordinary example

The direct recurrence yields c_x(3)=[3]_x/[2]_x and
c_x(5)=[5]_x/([2]_x[3]_x). Since the only denominator children at14
are3 and5,

    S_x(14)=[5]_x/[2]_x².

At x=1/2 this is (31/16)/(9/4)=31/36, whereas at x=1 it is5/4.
The sign relative to one genuinely changes.

## 3. Symmetric H2 example and exact normalization

For f_t(m)=t^(-(m-1))[m]_(t²), substitution into the recurrence shows
inductively that

    c_sym,t(n)=t^(-g(n))c_(t²)(n),
    g(n)=n-1-sum_child g(d).

Hence S_sym,t(n)=t^(-delta(n))S_(t²)(n), with delta(n) the sum of child
degrees. This is the degree difference of the rational function; it is
unchanged by polynomial cancellation.

At n=26, the denominator children are exactly5,3,9. The additional
identity

    c_x(9)=[9]_x[3]_x/([2]_x[4]_x[5]_x)

follows from its children2,4,2,5, retaining the repeated child2. Multiplying
the three child values gives

    S_x(26)=[9]_x[3]_x/([2]_x³[4]_x),   delta(26)=4.

At t=1 the symmetric value is27/32. At t=2, x=4 and
[9]_4=87381, [3]_4=21, [2]_4=5, [4]_4=85, so

    S_sym,2(26)=(87381*21)/(5³*85*16)=1835001/170000.

The first value is below one and the second above one. Every source and
every recursively defined factor is positive for t>0, so continuity
provides a unit crossing strictly between1 and2. The neighbors25=5²
and27=3³ make n=26 genuinely H2: both own-prime squares are below27.

The cyclotomic expression also checks directly: [9]=Phi_3 Phi_9,
[3]=Phi_3, [2]=Phi_2, and [4]=Phi_2 Phi_4. This yields exactly
Phi_9 Phi_3²/(Phi_2⁴ Phi_4), specializing to3³/2⁵.

## 4. Audit scope

`verify_q_deformation.py` was rerun successfully. Its literal rational
recurrence agrees with these separate hand reductions and its independent
integer degree recurrence gives delta(26)=4. No index beyond26 is needed.

This deformation changes source integers to q-integers while preserving
the original graph. It is distinct from the earlier affine graph lift.
The result refutes parameter-uniform unit-exclusion and sign-preservation
arguments, including the symmetric version in H2. It neither refutes the
original statement at t=1 nor excludes a future specialization argument
that uses additional arithmetic information peculiar to t=1.
