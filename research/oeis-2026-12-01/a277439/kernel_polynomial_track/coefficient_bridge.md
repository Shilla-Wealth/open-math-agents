# Coefficient consequences of the positive weighted-kernel expansion

Date: 2026-12-01. This note builds on the reviewed multiaffine expansion
in `INDEPENDENT_REVIEW.md`. Earlier files are unchanged.

## Status

The following are proved here as written mathematical arguments:

1. The signed kernel polynomial has nonnegative integer coefficients in
   the variable `x=z+z^(-1)-2`.
2. Its exact maximal offset is a sum of descending prime-factor prefixes,
   and the coefficient at either endpoint is exactly `lambda(a)`.
3. An explicit outer part of the support has this same sign; a second
   offset, two below the endpoint, is guaranteed to be nonzero under a
   stated hypothesis.
4. For **every prime p**, all four numbers

       c(20p-16), c(20p-14), c(20p+14), c(20p+16)

   are nonintegral. Each has a negative valuation at a prime not dividing
   its index. The infinite argument is coefficient isolation; 36 finite
   exceptions are checked exactly from the original recurrence.

The full A277439 fixed-point conjecture remains open. Positive tails and
positive parity sums are false, and even two extremal coefficients from
different alias bands can cancel exactly.

## 1. Definitions and the positive x basis

Write

    P_a(z)=sum_b C(a,b)z^b,
    lambda(a)=(-1)^Omega(a),
    P_a(z)=1-(z+z^(-1)) sum_{q|a,q>=2} P_(a/q)(z^q).

Let `R(a)` count ordered factorizations of a into nontrivial squarefree
factors, including the empty factorization at a=1, and put

    s(a)=(R(a)-lambda(a))/2.

The reviewed weighted result gives a multiaffine polynomial with
nonnegative integer coefficients for `lambda(a)P_a(z)` in the variables

    v_d=z^d+z^(-d)-2,  d|a.

Its constant coefficient is R(a). For a nonempty strict divisor chain
`d_1|...|d_k`, its coefficient is

    (2R(d_1)-1_{d_1=1})
      * product_{i<k} R(d_(i+1)/d_i)
      * s(a/d_k).                                      (1)

Incomparable divisor sets have coefficient zero.

Set `x=z+z^(-1)-2`. For every d>=1 the exact identity is

    v_d=V_d(x)
       =sum_{j=1}^d [binom(d+j,2j)+binom(d+j-1,2j)] x^j. (2)

Every displayed coefficient is a positive integer, and the leading
coefficient is 1. One elementary verification uses `V_0=0`, `V_1=x` and

    V_(d+1)=(x+2)V_d-V_(d-1)+2x.

The binomial coefficients in (2) satisfy this recurrence by Pascal's
identity. Equivalently, the coefficient of x^j is
`(d/j) binom(d+j-1,2j-1)`.

Substituting (2) into (1) proves the existence of

    F_a(x) in Z_{≥0}[x],   lambda(a)P_a(z)=F_a(x),
    F_a(0)=R(a).

This positivity does not persist under Laurent coefficient extraction.
Indeed, if `F_a(x)=sum_j f_j x^j`, then

    lambda(a)C(a,b)
      =sum_{j>=|b|} (-1)^(j-b) binom(2j,j+b) f_j,       (3)

because `x^j=z^(-j)(z-1)^(2j)`. Thus the relevant coefficient transform
has alternating signs, despite every f_j being nonnegative.

## 2. Exact maximal offset and its unit coefficient

List the prime factors of a with repetition in descending order:

    q_1>=q_2>=...>=q_r,  r=Omega(a).

For a=1 set h(1)=0. For a>1 define

    h(a)=1+q_1+q_1q_2+...+q_1...q_(r-1).              (4)

Then

    C(a,b)=0 for |b|>h(a),
    C(a,h(a))=C(a,-h(a))=lambda(a).                    (5)

In particular, `deg F_a=h(a)` and F_a is monic.

### Proof from the positive multiaffine expansion

The degree in x of a chain monomial `v_(d_1)...v_(d_k)` after substitution
is `d_1+...+d_k`, with leading coefficient 1. Its coefficient vanishes
if d_k=a, since s(1)=0. Every chain of proper divisors can be refined to
a full chain of r proper divisors, including 1, by splitting each quotient
into prime factors and retaining one final prime factor after the last
proper divisor. Every insertion increases the sum of the divisors.

A full chain has the form

    1, q'_1, q'_1q'_2, ..., q'_1...q'_(r-1),

where the q'_i are an ordering of the prime factors of a. Its sum is
uniquely maximized by descending order. To see uniqueness, exchanging an
adjacent inverted pair `q'_i<q'_(i+1)` strictly increases the i-th prefix
and leaves all other prefixes unchanged. Equal primes do not produce
distinct chains. Thus the unique maximal chain has sum h(a).

For that chain, (1) equals 1: its first factor is `2R(1)-1=1`, each
intermediate quotient is prime and has R=1, and its final quotient is
prime and has s=1. Therefore F_a has degree h(a) and leading coefficient
1. Since x^h has Laurent coefficients 1 at z^h and z^(-h), and lower
powers of x cannot reach these exponents, (5) follows. For a=1 the
polynomial is simply 1, so the statement includes that case.

Useful consequences of (4) are

    h(a)=1+P^+(a)h(a/P^+(a)),
    h(a)=a/P^-(a)+h(a/P^-(a)),
    h(2^r u)=(2^r-1)u+h(u) for u odd.

Here P^+ and P^- denote the largest and smallest prime factors. In
particular h(a)<=a-1, with equality exactly for powers of 2 (including
a=1); for odd u, h(u)<=(u-1)/2, with equality exactly for powers of 3.

## 3. A sign-controlled outer shell

For r>=2 set

    L(a)=h(a)-q_1.

For r<=1 set L(a)=0. Then

    |b|>L(a)  implies  lambda(a)C(a,b)>=0.              (6)

Zeros are allowed in this assertion. If additionally r>=2 and q_1>2,
then there are guaranteed nonzero coefficients two below the endpoints:

    lambda(a)C(a,h(a)-2)>=1,
    lambda(a)C(a,-h(a)+2)>=1.                          (7)

### Path proof

Expanding the kernel recurrence gives a finite signed path formula.
A path of length ell chooses integers `u_1,...,u_ell>=2` whose product
divides a. Put `U_0=1` and `U_j=u_1...u_j`. It contributes with sign
`(-1)^ell` to every offset

    B=epsilon_1+U_1 epsilon_2+...+U_(ell-1) epsilon_ell,
    epsilon_i in {-1,1}.                              (8)

The path length satisfies ell<=r. Its factors can be refined into an
ordered list of all r prime factors of a, appending the unused terminal
factor if necessary. The ell-1 nontrivial prefixes in (8) are then a
subset of that full list of proper prefixes.

If ell<=r-1, the sum of their absolute values is bounded by the largest
r-2 descending prime prefixes. Indeed, a prefix using j primes cannot
exceed `q_1...q_j`, and these bounds increase with j. Consequently

    |B|<=1+q_1q_2+q_1q_2q_3+...+q_1...q_(r-1)
        =h(a)-q_1.

For r=2 the sum after 1 is empty, as required. Length-zero paths only
produce offset 0. Thus every path reaching |b|>L(a) has length r and
sign `(-1)^r=lambda(a)`, which proves (6). The cases r<=1 are immediate
from P_1=1 and P_q=1-z-z^(-1) for a prime q.

For (7), use the descending prime-factor path of length r and change
only the first sign in (8) from +1 to -1. Its offset is h(a)-2.
When q_1>2 this lies strictly above h(a)-q_1, so (6) excludes cancellation
by shorter paths. It is positive because r>=2 and q_1>=3. Reflection of
all signs gives the negative offset. This proves both inequalities.

The restriction q_1>2 matters: for a=4 the proposed offset is 1, and
`lambda(4)C(4,1)=-1`; it lies exactly on the excluded shell boundary.

## 4. General isolated extremal families

The existing global alias identity is

    v_p(c(n))
      =sum_{r>=1,p^r<=n}
         sum_{a(p^r-1)<n<a(p^r+1)} C(a,n-ap^r).       (9)

Fix a>=2. For every prime p>a+h(a), (9) and (5) give

    v_p(c(ap+h(a)))=v_p(c(ap-h(a)))=lambda(a).          (10)

The prime p does not divide either index, since 0<h(a)<p. Thus both
values differ from their indices. When Omega(a) is odd, both values
are nonintegral.

More generally, if |b|<a and p>a+|b|, the only possible term in (9) is
C(a,b). To verify the isolation directly, p^2>ap+b removes every higher
prime-power source. An index a'>=a+1 has

    a'(p-1)>=(a+1)(p-1)>=ap+|b|>=ap+b,

and an index a'<=a-1 has

    a'(p+1)<ap-|b|<=ap+b.

These exclude both sides of the strict alias interval. This proves (10)
and also gives families from (7): if r>=2, q_1>2, and
`p>a+h(a)-2`, then the valuations at `ap±(h(a)-2)` are nonzero with
sign lambda(a). These are uniform coefficient consequences, with no
bounded-index computation in their proof.

## 5. Four all-prime nonintegrality families

For every prime p and every b in {-16,-14,14,16},

    c(20p+b) is nonintegral.                           (11)

The coefficient facts needed for the infinite part are

    h(19)=1, h(20)=16, h(21)=8,
    C(20,-16)=C(20,-14)=C(20,14)=C(20,16)=-1.          (12)

The endpoints in (12) follow from (5). The outer-shell theorem ensures
that the second pair cannot cancel. For their exact value -1, there is
also a direct short computation. Write `t_j=z^j+z^(-j)`. Then

    P_4=1-t_1+t_3,
    P_10=1-3t_1+t_1(t_2+t_5),
    P_20=1-t_1[P_10(z^2)+P_5(z^4)+P_4(z^5)+P_2(z^10)+1].

Only the term `-t_1 P_4(z^5)` can reach magnitudes 14 or 16. The other
terms have maximal magnitudes 13, 5, 11, and 1. This proves (12) without
using the general endpoint theorem.

### Infinite part: p>=29

Let n=20p+b for one of the four b. Since `p^2>20p+16>=n`, only the
first-power source occurs in (9). Every contributing alias satisfies

    a(p-1)<n<a(p+1).

If a<=18, then

    a(p+1)<=18p+18<20p-16<=n.

If a>=22, then

    a(p-1)>=22p-22>20p+16>=n.

Both inequalities hold for p>=29. Therefore only a=19,20,21 can remain.
For a=19 the offset is p+b, and for a=21 it is b-p. Their absolute values
are at least p-16>=13, exceeding h(19)=1 and h(21)=8. Both aliases vanish.
The only term left is (12), so

    v_p(c(20p+b))=-1 for p>=29.                        (13)

Since p>16, p does not divide 20p+b. This proves an external denominator
prime, as well as nonintegrality.

### Finite part: the nine smaller primes

The table gives `(q,v_q(c(20p+b)))`, with q prime and q not dividing the
index. All valuations are obtained directly from the original rational
recurrence, using its exact integer-valued valuation recurrence.

| p | b=-16 | b=-14 | b=14 | b=16 |
|---:|---:|---:|---:|---:|
|2|(5,-1)|(3,-3)|(11,-1)|(19,-1)|
|3|(5,-1)|(5,-1)|(3,-2)|(11,-1)|
|5|(17,-1)|(29,-1)|(23,-1)|(23,-1)|
|7|(41,-1)|(5,-3)|(31,-1)|(31,-1)|
|11|(41,-1)|(41,-1)|(47,-1)|(79,-1)|
|13|(3,-11)|(19,-1)|(7,-1)|(11,-2)|
|17|(17,-2)|(17,-1)|(17,-1)|(17,-4)|
|19|(19,-1)|(19,-1)|(19,-1)|(19,-1)|
|23|(23,-1)|(23,-1)|(23,-1)|(23,-1)|

These are all primes below 29; the largest index is 476. The separate
`family20_independent_check.py` constructs the complete original c-values
with `Fraction`, imports no kernel code, and independently confirms all
36 cases. Its JSON records the full reduced numerators and denominators;
its chosen witness primes need not match this table. The separate
`FAMILY20_INDEPENDENT_REVIEW.md` checks the infinite coefficient argument
independently. I reviewed that note's algebra, signs, and interval bounds;
no correction was needed.

These families include cases not excluded by the earlier large-prime
obstruction. For example, n=594=20*29+14 has neighboring integers 593
(prime) and 595=5*7*17. Each prime divisor of its composite neighbor has
square less than 595, whereas (13) supplies the external witness
`v_29(c(594))=-1`. Every index in (11) is non-twin: one neighbor is a
multiple of 5 greater than 5.

## 6. Precise limitations: tails, parity, and cross-band cancellation

Positive x coefficients do not imply positive signed Laurent tails.
For example,

    P_8=1-2t_1+2t_3-t_7,  lambda(8)=-1,
    lambda(8) sum_{b>=2} C(8,b)=-1.

They also do not imply positive sums on each parity class:

    P_6=1-2t_1+t_2+t_3+t_4,  lambda(6)=1,
    lambda(6) sum_{b>0,b odd} C(6,b)=-1.

Most directly, the established cancellation at n=14,p=3 is

    v_3(c(14))=C(5,-1)+C(6,-4)=-1+1=0.

Both terms are now seen to be extremal coefficients:
`h(5)=1` and `h(6)=4`. Thus even extremal coefficient signs do not forbid
cancellation between bands of different Liouville signs. There is no
claim here that every non-twin index has an isolatable extremal alias,
nor an argument that all remaining aliases have a common sign.

## 7. Exact verification and scope

`coefficient_bridge_probe.py` independently constructs P_a by its Laurent
recurrence. It performs no new scan of original indices. The only
original-recurrence evaluations are the 36 specified finite exceptions.

| Check | Exact cases |
|---|---:|
| Maximal support and unit endpoint coefficients, a<=300 | 300 |
| Outer-shell nonzero support coefficients | 1,658 |
| Guaranteed second-offset coefficients | 230 |
| x-basis and inverse binomial reconstructions, a<=150 | 5,326 |
| Prescribed finite original-recurrence certificates | 36 |

All checks passed. Results and log are `coefficient_bridge_checks.json`
and `coefficient_bridge_check.log`. The all-index assertions rest on the
proofs above; the finite polynomial checks check their transcription and
examples. The new coefficient and family proofs are not claimed to be
Lean-formalized. They use the previously established global alias identity.
