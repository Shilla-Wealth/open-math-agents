# Root-specific unit characters: exact correction and failed shortcuts

Date: 1 December 2026. **A277439 remains unproved.** This pass tests
whether local unit information can replace an own-prime valuation after
that valuation cancels. It derives the exact correction needed for a
pair-specific character argument and identifies why the available
induction does not establish that correction's nontriviality. No new
original-conjecture interval or Lean result is claimed.

## 1. Keeping the normalized unit, not just its valuation

For a prime p and nonzero rational x define

    u_p(x) = p^(-v_p(x)) x mod p in F_p^*.

Both v_p and u_p are multiplicative homomorphisms, with their respective
additive and multiplicative target laws. The defining recurrence gives

    v_p(c(n)) = v_p(n) - sum_child v_p(c(d)),
    u_p(c(n)) = u_p(n) / product_child u_p(c(d)).

The two neighboring divisor branches retain their full multiplicities.
This computes an exact normalized rational residue even when intermediate
c-values have positive or negative p-valuations. Computing c(n) modulo p
without normalization would not be legitimate in those cases.

At odd p, a rational is a square in Q_p exactly when its valuation is
even and its normalized residue is a nonzero square modulo p. The lifting
step is elementary: if a_k² agrees with the unit modulo p^k, choose t modulo
p so (a_k+t p^k)² agrees modulo p^(k+1); the coefficient 2a_k is invertible.
Thus a nonzero square residue lifts to compatible roots at every precision.

## 2. All own-prime local squareclasses can vanish

The tempting replacement for the failed own-valuation rule was:

> If every prime dividing an odd composite m has v_p(D(m))=0, at least
> one of their normalized D-unit residues must be a quadratic nonresidue.

This is false already at m=7^4=2401. Literal rational arithmetic gives

    D(2401) = c(7)c(49)c(343)
            = 477420775 / 926323347210346778591232.

Its 7-valuation is zero and its residue modulo 7 is 4=2². Thus it is a
square in Q_7, despite D(2401)!=1.

The failure persists with two distinct own primes in a smooth neighbor:

    p=373649, q=1933,
    q²=10p−1,
    m=pq²=1396135378361.

Both own valuations vanish, and exact normalized residues are

| Prime r | v_r(D(m)) | u_r(D(m)) | Explicit square root modulo r |
| ---: | ---: | ---: | ---: |
| 373649 | 0 | 50027 | 33218 |
| 1933 | 0 | 1634 | 668 |

Consequently D(m) is a square in both local fields at its own primes.
Both residues differ from one, so they nevertheless certify D(m)!=1.
Moreover p²<m, so this is not a failure caused by the old large-prime
threshold. It is an example about one composite neighbor, not a complete
evaluation of either original root m±1: m−2=(2p−1)(5p+2) and 11 divides
m+2, so the other neighboring product is nonempty in both cases.

The original six simultaneous-own-coordinate-zero cofactor cases were
reused, without extending their parameter range. Their unit characters
at (p,q) are:

| p | q | Character at p | Character at q |
| ---: | ---: | ---: | ---: |
| 2657 | 163 | −1 | −1 |
| 34457 | 587 | −1 | −1 |
| 341141 | 1847 | −1 | +1 |
| 373649 | 1933 | +1 | +1 |
| 3847721 | 6203 | +1 | +1 |
| 8691833 | 9323 | −1 | +1 |

The first two rows initially suggested the proposed obstruction; the
fourth decisively refutes it. The saved scope is exactly these six cases.

## 3. Why the actual pair gives additional information

A prime opposite neighbor Q contributes D(Q)=1, and its ordinary
valuation in the other neighbor's D-product is automatically zero:
all dependency sources lie below Q. Its *unit character* need not be
trivial. Thus this prime should not be discarded in a residue argument.

At the actual H2 root n=2400 the opposite neighbor is the prime 2399.
The fraction above is a square unit at 7 but has residue 1349, a quadratic
nonresidue, modulo 2399. The original input is therefore excluded by this
unit character as well as by the previously known external valuation.

The four already saved power-neighbor cancellations give the following
exact characters. In every row Q=P^k−2 is prime and n=P^k−1 is in H2.

| P | k | Character at P | Character at Q |
| ---: | ---: | ---: | ---: |
| 7 | 4 | +1 | −1 |
| 17 | 6 | +1 | −1 |
| 953 | 4 | −1 | +1 |
| 4327 | 4 | +1 | −1 |

Their products happen to be −1. A universal −1 assertion under vanishing
of every neighboring own-prime valuation has **not** been established.
The calculation below identifies exactly what would need to be controlled.

## 4. The exact pair-specific correction

Let n>2 be even, let A_n be its actual proper-divisor multiset, and set

    S(n)=D(n−1)D(n+1),
    R=rad((n−1)(n+1)).

Here R is odd and squarefree. For a nonzero rational x, write x^(R) for
the rational obtained by deleting every prime power at primes dividing R.
This deletion is a multiplicative homomorphism; x^(R) is a unit at every
prime of R. Define the quadratic character

    chi_R(x^(R)) = product_{r|R, r prime} (x^(R) / r),

where each factor is the usual Legendre symbol of a rational unit.

Suppose, as every original counterexample must, that

    v_r(S(n))=0 for every prime r dividing R.                 (H)

Then the following rational identity is exact:

    S(n) = product_{d in A_n} S(d)^(R)^(-1).                 (1)

Consequently

    chi_R(S(n)) = product_{d in A_n} chi_R(S(d)^(R)).        (2)

### Proof

Put P(m)=product_{1<d<m, d|m} d. Substituting c(d)=d/S(d)
in the original denominator gives

    S(n) = P(n−1)P(n+1) / product_{d in A_n} S(d).

The numerator is supported entirely on primes of R, so its localization
outside R is one. Apply localization to the identity. Hypothesis (H)
identifies S(n)^(R) with S(n), proving (1). Apply the multiplicative
quadratic character; an inverse has the same ±1 character, proving (2).

One can obtain the same formula while retaining all normalized unit
characters. Define

    Psi_R(x) = product_{r|R} (u_r(x)/r),
    gamma_r = product_{s|R, s!=r} (r/s).

Then for every nonzero rational x,

    Psi_R(x) = chi_R(x^(R)) product_{r|R} gamma_r^(v_r(x)).

If alpha_r is the r-valuation of P(n−1)P(n+1), (H) says
alpha_r=sum_{d in A_n}v_r(S(d)). Therefore every gamma factor contributed
by the source product cancels its descendant counterpart. Quadratic
reciprocity can rewrite the individual gamma factors, but it does not
leave an extra constant −1 after this cancellation. The remaining
quantity is precisely the external-descendant character product in (2).

## 5. The missing transfer is substantive

An induction asserting S(d)!=1 for smaller non-twin d does not assert
S(d)^(R)!=1, nor does it determine the product of those characters.
Localization is tied to the original root's prime set, not to the child.

This loss occurs in an actual H2 pair with a prime opposite neighbor.
Take

    n=58906,
    n−1=58905=3²·5·7·11·17,
    n+1=58907 prime.

Every prime of the composite lower neighbor has square below n+1. The
index d=99 is a proper divisor of 58905, with quotient 595. Its exact
child obstruction is

    S(99)=6125/51=5³·7²/(3·17) != 1.

But every prime of that rational belongs to the root's R, so

    S(99)^(R)=1.

Thus nontriviality of this child disappears entirely from (1) and (2).
The root is not asserted to satisfy (H); the example refutes a transfer
based only on H2 and child nontriviality. A valid proof using (H) would
still need a new coupling argument for the full correction product.

The small root n=2400 independently checks (1) exactly using its three
children 7,49,343 and R-primes 7,2399. This verifies the transformation;
it does not establish a uniform sign for (2).

## 6. A weaker prime-opposite residue guess also fails

Before isolating the exact correction, a fixed capped test considered the
stronger generic claim that D(m) is never one modulo a prime m±2. It fails
at n=52, with composite neighbor51 and prime neighbor53:

    D(51)=85/1728 != 1, but 85/1728 = 1 mod53.

The two other failures within the fixed test m<=10000 were n=162 and
1908. All three are H1. The test included 2045 eligible neighboring pairs,
of which 585 were H2; no H2 failure was found. This finite absence is not
a candidate theorem or a reason to expand the prefix. No further prefix
scan was made. Formula (2), rather than a larger sample, is the remaining
mathematical issue.

## 7. Exact verification and reproduction

`local_unit_probe.py` evaluates the canonical recurrence in
Z x F_p^*, with elementary trial factorizations, for the six specified
cofactor cases. `paired_unit_probe.py` evaluates only the four saved power
cases and the explicitly capped residue test above.

`independent_local_unit_audit.py` imports neither script. It builds the
finite dependency graph by paired trial divisors, propagates signed source
weights in descending index order, and evaluates the resulting product
of ordinary integer sources. This independently reproduces both own-zero
valuations and both square-unit residues at m=373649·1933², with explicit
square roots. The dependency closure has 13373 indices. It also checks
D(2401), S(99), the H2 factorizations, and identity (1) at n=2400 by literal
`Fraction` arithmetic. The two evaluation methods agree.

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/paired_arithmetic_second_track/local_unit_probe.py
python research/oeis-2026-12-01/a277439/paired_arithmetic_second_track/paired_unit_probe.py
python research/oeis-2026-12-01/a277439/paired_arithmetic_second_track/independent_local_unit_audit.py
```

All outputs are saved alongside the scripts. The source-weight audit is
exact arithmetic, not a Lean certificate or a full rational expansion of
the large cofactor product. The examples refute specific stronger routes;
none is a counterexample to A277439. The sign of the correction in (2)
under (H), or another invariant forcing some coordinate to survive,
remains unproved.
