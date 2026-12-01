# Independent review: four nonintegral families

The following written theorem is verified by a direct coefficient argument
and an independently implemented exact check of its finite base cases:

> For every prime p and b in {-16,-14,14,16}, c(20p+b) is nonintegral.
> Consequently c(20p+b) is different from the integer 20p+b.

This is a family theorem, not the full A277439 conjecture. This particular
family argument is not yet a Lean proof. The unrestricted alias identity
used below has been checked in Lean in `GlobalValuation.lean`.

## 1. Explicit coefficients, without the general extremal-path theorem

Write t_j=z^j+z^(-j), and let P_a(z) be the Laurent polynomial of the
centered kernel. Its recurrence is

    P_a(z) = 1 - t_1 sum_{q|a, q>=2} P_(a/q)(z^q).

For every prime ell, P_ell=1-t_1. Direct substitution gives

    P_4  = 1-t_1+t_3,
    P_10 = 1-3t_1+t_1(t_2+t_5),
    P_21 = 1-3t_1+t_1(t_3+t_7).

Hence P_19 has support in [-1,1], P_21 in [-8,8], and P_10 in [-6,6].
The divisors of 20 give

    P_20(z) = 1 - t_1 [P_10(z^2)+P_5(z^4)+P_4(z^5)+P_2(z^10)+1].

Only P_4(z^5) can contribute to exponents of magnitude 14 or 16:
the other products with t_1 have maximal magnitudes 13,5,11,1.
Since the coefficients of z^3 and z^(-3) in P_4 are both 1,

    C(20,-16)=C(20,-14)=C(20,14)=C(20,16)=-1.

This calculation is independent of the new general maximal-support formula.

## 2. Exact alias isolation for p>=29

Set n=20p+b with |b|<=16. First p^2>20p+16>=n, so every prime-power
source except p itself vanishes from the global valuation formula.

An alias with coefficient a can contribute only if

    a(p-1)<n<a(p+1).

If a<=18, then

    a(p+1)<=18p+18<20p-16<=n,

contradicting the upper support bound. If a>=22, then

    a(p-1)>=22p-22>20p+16>=n,

contradicting the lower support bound. Both strict inequalities hold for
p>=29. Therefore only a=19, 20, 21 remain.

At a=19 or 21 the offset has magnitude at least p-16>=13. This exceeds
the actual supports 1 and 8 established above. Those terms vanish.
At a=20 the required coefficient is exactly one of the four -1 values.
Consequently

    v_p(c(20p+b))=-1   for p>=29 and b in {-16,-14,14,16}.

The negative valuation proves nonintegrality.

## 3. All smaller primes: independent original-recurrence certificates

`family20_independent_check.py` constructs the canonical rational c-values
using Python `Fraction` and a proper-divisor sieve. It imports no kernel
implementation or originating family-search result. For each of the 36
remaining cases, it saves the complete reduced numerator and denominator
in `family20_independent_checks.json`.

Each table entry is a prime q and its strictly negative valuation v_q(c(n)).
It therefore provides a direct nonintegrality certificate.

| p | n=20p-16 | n=20p-14 | n=20p+14 | n=20p+16 |
|---:|---:|---:|---:|---:|
|2|(5,-1)|(3,-3)|(11,-1)|(11,-1)|
|3|(3,-6)|(3,-6)|(3,-2)|(5,-3)|
|5|(5,-2)|(17,-1)|(5,-2)|(3,-8)|
|7|(5,-2)|(5,-3)|(3,-5)|(7,-1)|
|11|(11,-1)|(3,-10)|(5,-2)|(5,-1)|
|13|(3,-11)|(7,-2)|(7,-1)|(5,-3)|
|17|(5,-5)|(5,-4)|(5,-2)|(17,-4)|
|19|(11,-4)|(5,-2)|(3,-5)|(19,-1)|
|23|(23,-1)|(7,-2)|(5,-5)|(3,-3)|

These are exactly the primes below 29. The largest directly constructed
index is 476. The written infinite argument is in Section 2; this finite
check does not assert an unrestricted scan or a Lean-certified computation.

## 4. A case in the residual H2 class

For p=29 and b=14, the theorem gives v_29(c(594))=-1.
The neighboring integers are 593, which is prime, and595=5*7*17.
Every prime factor of the composite neighbor has square less than595.
Thus594 is outside the earlier large-neighbor-prime obstruction, and
the new argument supplies an external prime witness 29. The prime
neighbor593 is correctly exempt from the H2 small-factor requirement.

The theorem excludes infinitely many indices, but it does not show that
every non-twin center belongs to one of these four families.
