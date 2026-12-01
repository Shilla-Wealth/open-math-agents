# Arbitrary-length exclusion of a central nonfinal 5

## Status

This is a human proof using Chim's explicit two-logarithm theorem and exact
integer certificates. It is not Lean-formalized and introduces no Lean
axiom. The result is a proper subcase of A398769, whose unrestricted target
remains unresolved.

## Theorem and reduction

For every j>=1, consider the (2j+1)-digit word with a 5 in the units
position, a 5 in the central position j, and 7 in every other position.
Its digit product does not divide its value N.

The digit product is P=25*7^(2j-1). The sparse identity gives

    F_j=9N=7*10^(2j+1)-18*10^j-25
          =70*(10^j)^2-18*10^j-25.

Thus P|N would imply

    v_7(F_j)>=2j-1.                                      (1)

Unlike the bounded-edge result, this family lets both distances from the
nonfinal 5 to an edge tend to infinity.

## 1. Specialize the published logarithm bound

Use Kwok Chi Chim, *Lower bounds for linear forms in two p-adic logarithms*,
Journal of Number Theory **266** (2025), 295–349, Theorem 2.1,
equations (2.4)–(2.6), pp. 298–299:

https://doi.org/10.1016/j.jnt.2024.07.012

https://tugraz.elsevierpure.com/ws/portalfiles/portal/92346766/1-s2.0-S0022314X24001793-main.pdf

Let f(X)=70X^2-18X-25. Its roots are

    alpha=(9+sqrt(1831))/70,
    beta =(9-sqrt(1831))/70.

Since 42^2<1831<43^2, the roots generate a quadratic number field.
The root 6 modulo 7 is simple: f(6)=2387=0 modulo 7 and f'(6)=822=3
modulo 7. Choose the embedding into Q_7 for which alpha is this unit
root. The other root has v_7(beta)=-1, since alpha*beta=-25/70 and
v_7(alpha)=0. For x=10^j, therefore,

    v_7(f(x))=v_7(70)+v_7(x-alpha)+v_7(x-beta)
             =1+v_7(x-alpha)-1
             =v_7(x-alpha).                              (2)

The generated local field is Q_7, so its ramification and residue degrees
are 1. Chim's parameter D is 2. Modulo 7, the numbers 10 and alpha have
orders 6 and 2 respectively, giving g=6.

The two real roots have absolute values less than 1, and unequal absolute
values. As the primitive minimal polynomial has leading coefficient 70,

    h(alpha)=log(70)/2<3.

Also h(10)=log 10<3. Multiplicative independence follows by conjugating
any relation 10^a*alpha^b=1: it would imply (alpha/beta)^b=1, and unequal
real absolute values force b=0, then a=0.

Choose log A_1=log A_2=3 and positive exponents j,1. The source theorem
has C=5500*(5/7)<5500 and Z_1=3/2. Using 1<log 7<2, log 2<1,
and the bracket bound

    Z_1*log 7/(2D)+4.85+log D<7,

the coefficient after multiplying by log A_1*log A_2 is less than

    5500*2*6*16*7*9 = 66,528,000 < 10^8.

The quantity b'=(j+1)/6 and the two constant entries in H are less than
1000 and 2520, respectively. Therefore (2) and Chim's theorem give

    v_7(F_j)<10^8*max(log(j+1)+1,3000).                    (3)

## 2. An effective cutoff

For x>=100, log(x+1)+1<=sqrt(x), as justified in `central_nine.md`.
If j>=10^16, the maximum in (3) is at most sqrt(j), so

    v_7(F_j)<10^8*sqrt(j)<=j<2j-1.

This contradicts (1). A putative product-divisible member must thus have

    1<=j<10^16.                                          (4)

## 3. Exact modular exclusion below the cutoff

Use

    M=7^23,
    q=6*7^22=23458926291497928294,
    r=15007579780622412309.

The certificate verifies that 10 has exact order q modulo M: its q-th
power is 1, and its q/p-th power is not 1 for each prime p in {2,3,7}.
It also verifies f(10^r)=0 modulo M and 10^16<r<q.

For all integers x,y,

    f(x)-f(y)=(x-y)*(70(x+y)-18),

whose second factor is 3 modulo 7 and hence a unit modulo M. Two roots
of f modulo M are therefore equal modulo M. In particular, any j with
f(10^j)=0 modulo M must satisfy j=r modulo q. No such j satisfies (4).

When j>=12, (1) requires divisibility by 7^23, and is ruled out by this
congruence. For j=1,...,11, the actual words and products are evaluated
with exact integers; all eleven fail P|N. The theorem follows.

## Reproduction and limits

Run

```sh
python central_five.py --output central-five-certificate.json
```

The modular equalities, exact-order check, uniqueness argument and eleven
small remainders independently validate the finite arithmetic. The analytic
cutoff uses the cited established theorem. The argument excludes this
central family at arbitrary length but does not exclude a 5 in an arbitrary
interior position.
