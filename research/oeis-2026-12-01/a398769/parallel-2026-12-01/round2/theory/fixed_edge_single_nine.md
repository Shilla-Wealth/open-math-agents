# An effective, unrestricted-length subcase: one 9 near either edge

## Status and exact scope

**Proposition.** Let N have m decimal digits, all 3 except for exactly one 9.
If m>=2 and the 9 is at distance at most 1000 from either end of the word
(the end position itself has distance zero), then its digit product P
does not divide N.

Consequently no number in this family is an A398769 counterexample. The
single-digit member, 9, also fails P*S|N because P*S=81. The proposition
does not need an odd-length assumption.

This is a human proof using an established, explicit p-adic logarithmic-form
theorem, followed by exact finite arithmetic certificates. The logarithmic
theorem has not been formalized in this repository. Accordingly this is
**not a Lean proof of the original conjecture**, and no axiom representing
that theorem has been added to Lean. The general {3,9} branch and the
original A398769 target remain open.

The 1000-position restriction is an absolute bound on distance from an
edge, not a bound on total length. In particular, the proof treats
arbitrarily long words in the stated family.

## 1. Algebraic reduction

Index decimal positions from the units digit by j=0,...,m-1. Then

    N = (10^m-1)/3 + 6*10^j,
    F := 3N = 10^m + 18*10^j - 1,
    P = 3^(m+1),
    S = 3(m+2).

Thus P|N implies

    v_3(F) >= m+2.                                      (1)

The full P*S|N condition would impose the stronger
3^(m+3)*(m+2)|F, but that additional condition is unnecessary here.

We use the following two descriptions of F:

    trailing offset j:  F = 10^m + C_j,
                       C_j = 18*10^j-1;

    leading offset r:   F = (10^(r+1)+18)*10^(m-r-1)-1.

Here r=m-1-j, so both j and r are zero-based distances from an edge.

## 2. Primary source and explicit specialization of Yu's theorem

Source: Yann Bugeaud, *On the digital representation of integers with
bounded prime factors*, Osaka Journal of Mathematics 55 (2018), 315–324,
Theorem 2.3, pp. 318–319:

- Published PDF: https://www.i-repository.net/contents/osakacu/sugaku/00306126-55-2-315.pdf
- DOI: https://doi.org/10.18910/68354
- Author manuscript: https://irma.math.unistra.fr/~bugeaud/travaux/StroblRev1.pdf

Bugeaud attributes this result to K. Yu, *p-adic logarithmic forms and group
varieties. III*, Forum Mathematicum 19 (2007), 187–280, reference [29].
We use the exact displayed constants in Bugeaud's Theorem 2.3, rather than
an unspecified effective bound.

For clarity, its bound, in the notation of that theorem, is

    v_p(alpha_1^b_1 ... alpha_n^b_n - 1)
      < (16e)^(2(n+1)) * n^(3/2) * (log(2n))^2 * p/(log p)^2
        * max{ (product_i log A_i)*log T, delta*B/B_n },

    T = 2*B_n*delta^(-1)*e^((n+1)(6n+5))*p^(n+1)
        * product_(i=1)^(n-1) log A_i.

The alpha_i are nonzero rational numbers, including negative rationals;
the nonzero integer b_i obey v_p(b_n)<=v_p(b_i); B is at least 3 and every
|b_i|; B>=B_n>=|b_n|; A_i is at least e and the absolute numerator and
denominator of alpha_i; and 0<delta<=1/2. The product must differ from 1.
All logarithms below are natural.

Fix any K>=0 and write h=K+1. For an offset at most K, use

    n=2, p=3, alpha_1=10, A_1=10,
    b_2=1, B_n=1, B=max(m,3), delta=1/B.

For a trailing offset j<=K, take

    b_1=m,
    alpha_2=-1/(18*10^j-1),
    A_2=18*10^j-1.

The expression inside v_3 is -F/(18*10^j-1), so its valuation is v_3(F),
as 3 does not divide the denominator. Also

    log A_2 < 3(j+1) <= 3h < 4h.

For a leading offset r<=K, take

    b_1=m-r-1,
    alpha_2=10^(r+1)+18,
    A_2=10^(r+1)+18.

This expression is F itself. If b_1=0, then m=r+1<=h, which is already
below the cutoff proved next; no use of Yu with a zero exponent is made.
Otherwise b_1>=1 and

    A_2 <= 28*10^r,
    log A_2 < 4+3r <= 4h.

The other hypotheses hold explicitly: b_2=1 gives v_3(b_2)=0<=v_3(b_1),
delta<=1/3, and F>0 ensures the product is not 1. Both rational
numerators and denominators are nonzero, and the proposed A_i exceed e.

For n=2 and p=3, the prefactor in Yu's bound is strictly less than

    48^6 * 3 * 4 * 3
      = 36*48^6
      = 440301256704
      < 5*10^11,

using e<3, 2^(3/2)<3, log 4<2, and log 3>1. Also

    (log A_1)(log A_2) < 12h,
    T=54*B*e^51*log 10,
    log T < log B + 60,
    delta*B/B_n=1.

Both entries in the maximum are therefore less than
12h*(log B+60), giving the explicit estimate

    v_3(F) < 6*10^12*h*(log(max(m,3))+60).                 (2)

## 3. A uniform effective cutoff for all offsets at most K

Set

    M_0 = 10^15*h^2.

For h>=1, log h<=h-1 and log 10<3 give

    log M_0 < 43+2h,
    6*10^12*h*(log M_0+60)
      < 6*10^12*h*(103+2h)
      <= 6.3*10^14*h^2
      < M_0.

The function

    x - 6*10^12*h*(log x+60)

has derivative 1-6*10^12*h/x>0 for x>=M_0. Consequently (2) is less
than m whenever m>=M_0. This contradicts (1). The exceptional leading
case b_1=0 has m<=h<M_0 anyway. Thus every possible P-divisible member
with an offset at most K satisfies

    m < 10^15*(K+1)^2.                                  (3)

This is a derived cutoff from an explicit published theorem, not an
experimental extrapolation or an ineffective finiteness claim.

For K=1000, it is

    m < 1002001000000000000000.

There is also a necessary condition with no fixed-offset hypothesis. For
an arbitrary single-9 word put h=1+min(j,m-1-j), and apply (2) at the
nearer edge. A selected leading exponent is positive (otherwise the 9
would be at the opposite edge, which is nearer). Therefore P|N implies

    h > (m+2)/(6*10^12*(log(max(m,3))+60)),

and the coarser condition m<10^15*h^2. These do not exclude a 9 well
inside a long word, but they make the dependence on the offset explicit.

## 4. An exact modular certificate excludes the whole remaining interval

Use

    R=60,
    M=3^60=42391158275216203514294433201,
    T=3^58=4710128697246244834921603689.

The multiplicative order of 10 modulo M is exactly T. This follows from
the elementary lifting identity v_3(10^a-1)=2+v_3(a), a>=1. The certificate
also independently verifies 10^T=1 modulo M and 10^(T/3)!=1 modulo M;
since T is a power of 3 these two finite checks certify the exact order.

For every j=0,...,1000, the certificate lists the unique root e in [0,T)
of

    10^e + 18*10^j - 1 = 0 modulo M.                       (4)

For every r=0,...,1000, it lists the unique root e in [0,T) of

    (10^(r+1)+18)*10^e - 1 = 0 modulo M.                  (5)

All 2002 listed roots are at least M_0. Their minimum is

    581119527573692543601516,

occurring in (5) at leading offset r=435 (equivalently r+1=436).
This minimum exceeds M_0=1002001000000000000000. The full list and an
independent square-and-multiply checker are included in the companion
JSON and Python files.

Uniqueness needs no discrete-logarithm assumption. Each coefficient of
10^e is a unit modulo M, so two roots differ by a multiple of the exact
order T. Hence the displayed least root is the only root in [0,T).

For a possible member with 58<=m<M_0, (1) forces M|F. In (4), its exponent
is e=m<M_0; in (5), its exponent is e=m-r-1, with 0<=e<m<M_0. Both
contradict the certified least root being at least M_0. This removes the
entire interval without iterating through its lengths.

For the remaining lengths 2<=m<=57, the checker evaluates every j=0,...,m-1,
even positions outside the fixed-edge family, and finds

    (10^m+18*10^j-1) mod 3^(m+2) != 0.

There are exactly 1652 such small words. Integer digit reconstruction and
direct testing of N modulo P cross-check the algebraic reduction for each.
This completes the stated proposition.

## 5. Reproducibility and formal-status boundary

Run from this directory:

```sh
python fixed_edge_single_nine.py --output fixed_edge_single_nine.json
python fixed_edge_single_nine.py --verify fixed_edge_single_nine.json
```

Generation uses exact ternary lifting with Python's built-in modular
exponentiation. Verification uses a separately written binary modular
exponentiation routine, checks every root, checks the exact order, compares
every root to the analytic cutoff, and independently redoes the small
length checks. No floating-point arithmetic enters the certificate.

The reported certificate is not itself a Lean theorem. The infinite
cutoff depends on the cited, established Yu theorem. Any later Lean
formalization must either formalize that theorem and the specialization,
or state clearly that only the bounded arithmetic portion was checked.
No `sorry`, `native_decide`, or extra mathematical axiom is introduced here.

The proof leaves unrestricted the position of a sole 9 when both its
edge distances exceed 1000, and leaves unrestricted arbitrary mixtures
of 3 and 9. The constant 1000 is a deliberately selected, explicitly
verified family width; it is not a bound derived for a hypothetical
counterexample.
