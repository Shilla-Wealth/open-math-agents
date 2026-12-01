# Effective exclusion of bounded edge positions at arbitrary length

## Status and scope

This is a human proof using an explicit published theorem about two p-adic
logarithms, followed by reproducible exact integer certificates. The external
theorem is not formalized here. No new axiom is added to Lean, and this is not
a proof of the complete OEIS A398769 conjecture.

For an odd-length word with exactly two digits 5 and all other digits 7,
write L for the length and j for the position of the nonfinal 5, counting
the units position as zero. Product divisibility requires

    7^(L-2) | F(L,j),    F(L,j)=7*10^L-18*10^j-25,
    0<j<L,              j=3 (mod 6).

The stronger restrictions L=7 (mod 18), j=39 (mod 42) in the previous
quotient-invariant investigation required the additional assumption 9|S.
They do not apply to the whole sparse branch of the original conjecture.
This document does not assume them.

The result established below and by the accompanying certificates is:

> **No such odd-length word with product dividing its value has
> j<=10,000 or L-j<=10,000, regardless of its length.**

This excludes infinite families. It does not settle pairs for which both
positions grow without bound. The previous length search through ten million
digits and this result have different scopes.

## Source and numerical specialization

Kwok Chi Chim, *Lower bounds for linear forms in two p-adic logarithms*,
Journal of Number Theory **266** (2025), 295–349,
DOI [10.1016/j.jnt.2024.07.012](https://doi.org/10.1016/j.jnt.2024.07.012).
Theorem 2.1, equations (2.4)–(2.6), pages 298–299.
The full publisher PDF is available from the author's institution:

https://tugraz.elsevierpure.com/ws/portalfiles/portal/92346766/1-s2.0-S0022314X24001793-main.pdf

For multiplicatively independent rational 7-adic units a,b and positive
integers u,v, the cited theorem bounds v_7(a^u-b^v). Its parameters here are
p=7, degree D=1, ramification index 1, g<=6,
C=5500*(5/7), Z1=3/2. We choose log A1=3 and log A2=3(e+1), with e the
fixed position or fixed gap. Directly enlarging its constants gives

    v_7(a^u-b) < 5,000,000*(e+1)*max(log(L+1)+1,3000),       (1)

when a=10, u<=L, and the height of b is at most 3(e+1).

Here and below log is the real natural logarithm. For transparency, the
constant estimates are: 1<log 7<2, C<5500, 7/6<2, g<=6,
(3/4)log 7+4.85<7. The coefficient of H*log A1*log A2 is therefore
less than 5500*2*6*7=462,000, and multiplication by 9(e+1) is less
than 5,000,000(e+1). The theorem's auxiliary H is at most
max(log(L+1)+1,3000): its two constant entries are less than 2000 and
2520, and b'=u/(3(e+1))+1/3<L+1.

The subsequent algebra and certificate method are specific to this problem.

## Fixed position j

Set C_j=18*10^j+25. Necessarily j=3 (mod 6), by reduction modulo 7;
in particular j>=3 and 7|C_j. If 49|C_j, then v_7(F)=1, impossible
because L>j>=3. Otherwise b=C_j/7 is a positive integer and a 7-adic
unit, and

    F(L,j)=7*(10^L-b).

The integers 10 and b are multiplicatively independent: b is odd and
greater than 1, so a relation 10^r*b^s=1 first forces r=0 by its
2-adic valuation, and then s=0. Also

    h(b)=log b < (j+1)*log 10 < 3(j+1).

Thus (1) applies with e=j,u=L. A solution must satisfy

    L-3 <= v_7(10^L-b)
         < 5,000,000*(j+1)*max(log(L+1)+1,3000).             (2)

## Fixed gap d=L-j

Put C_d=7*10^d-18 and b=25/C_d. The positive integer C_d is even,
not divisible by 5 or 7, so b is a rational 7-adic unit and

    F(L,j)=C_d*(10^j-b).

The numbers 10 and b are multiplicatively independent. Indeed v_5(b)=2
and v_2(b)<0, whereas both valuations of 10 equal 1; applying these
two valuations to a hypothetical multiplicative relation forces both
exponents to vanish. Its rational logarithmic height is

    h(b)=log(max(25,C_d)) < (d+1)*log 10 < 3(d+1).

Use e=d,u=j<L in (1). Then

    L-2 <= v_7(10^j-b)
         < 5,000,000*(d+1)*max(log(L+1)+1,3000).             (3)

## A completely explicit cutoff

For every real x>=100,

    log(x+1)+1 <= sqrt(x).

One check is to differentiate sqrt(x)-log(x+1)-1: its derivative is
(sqrt(x)-1)^2/(2*sqrt(x)*(x+1)), which is nonnegative. At x=100 the
inequality follows already from log(101)<7. Consequently, if

    L >= 10^14*(e+1)^2,                                    (4)

then max(log(L+1)+1,3000)<=sqrt(L) and

    5,000,000*(e+1)*sqrt(L) <= L/2 < L-3.

This contradicts either (2) or (3). We have proved the effective, general
necessary inequalities

    L < 10^14*(j+1)^2,    L < 10^14*(L-j+1)^2.              (5)

These inequalities remain compatible with arbitrarily large L when both
j and L-j grow. They are not a global solution.

## Exact certificates below the cutoff

For an offset cap J, use the common bound B=10^14*(J+1)^2. Choose K so
that q=6*7^(K-1)>B. The multiplicative order of 10 modulo 7^K is q.
The certificate verifies this directly: 10^q=1, while 10^(q/p)!=1 for
each prime p in {2,3,7}, all modulo 7^K. Since these are precisely the
prime divisors of q, these equalities certify the exact order.

For each fixed j, the necessary congruence at sufficiently large L is

    10^L = (18*10^j+25)/7  (mod 7^K).

For each fixed d, it is

    10^j = 25/(7*10^d-18)  (mod 7^K),    L=j+d.

A verified discrete logarithm gives the unique exponent residue modulo q.
Because q>B, at most one nonnegative exponent in the allowed interval
remains. The certificate either places it outside the interval/domain or
exhibits a nonzero F residue at a precision still required by L-2.
Lengths too small to require modulus 7^K are checked directly. All arithmetic
is integer arithmetic; no floating-point estimates appear in the certificate.

`sparse_edge_certificates.py` generates the data, and
`verify_sparse_edges.py` independently verifies it without executing or
importing the generator or trusting its discrete-log implementation.

Reproduce in this directory:

```sh
python sparse_edge_certificates.py --max-offset 10000 --output sparse-edge-certificates.json
python verify_sparse_edges.py sparse-edge-certificates.json
```

The JSON records every offset, residue root, surviving candidate (if any),
and exact obstruction. The code checks that all required offsets are present.
This is an auditable computational part of a human proof, not a Lean kernel
certificate for the external analytic theorem or for the entire conjecture.
