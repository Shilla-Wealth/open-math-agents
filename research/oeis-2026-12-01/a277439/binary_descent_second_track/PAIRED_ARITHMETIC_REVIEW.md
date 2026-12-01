# Independent review of the paired local-character argument

Date: 1 December 2026. **Accepted within its stated scope.** This reviews
`../paired_arithmetic_second_track/README.md` and the specified exact
examples. It does not assert a proof of A277439.

## 1. The large own-prime local-square failure

For p=373649, q=1933 and m=pq²=1396135378361, I independently computed
the squareclass of D(m) directly from the canonical recurrence. The
implementation in `review_local_characters.py` propagates sets of primes
with odd valuation, using symmetric difference; it also propagates the
two exact integer own-prime valuations. It imports neither the originating
unit-recursion program nor the signed-source propagation program.

The dependency closure has 13373 indices. The final squareclass support
has 739 primes, all listed in `local_character_review.json`. The two
own valuations are exactly zero. The squareclass representative has
residue 223101 modulo p and 809 modulo q; each residue has Legendre
symbol +1. These residues need not equal the full normalized-unit
residues, because passing to squareclass discards rational square factors.

I also reviewed and reran `independent_local_unit_audit.py`, which uses
descending signed source weights. It confirms the full normalized-unit
residues 50027 and 1634. Their displayed roots satisfy

    33218² = 50027 modulo373649,
    668² = 1634 modulo1933.

Thus D(m) is a square in both odd local fields at its own primes, while
the non-one normalized residues already prove D(m)!=1. This is a valid
counterexample to the proposed own-prime local-square obstruction.

It is not a counterexample to A277439 or a complete evaluation of either
original root m±1. Both opposite neighbors are composite, as the originating
note states. No omitted opposite divisor product is assumed to be one.

## 2. The localization correction is exact

Let R=rad((n−1)(n+1)) at an even root n>2. Localization outside R deletes
the prime-power coordinates at primes dividing R; it is a homomorphism
on nonzero rationals. The source product

    P(n−1)P(n+1),   P(m)=product_{1<d<m,d|m}d,

is supported entirely on those primes. Applying localization to

    S(n)=P(n−1)P(n+1)/product_{d in A_n}S(d)

therefore gives

    S(n)^(R)=product_{d in A_n}(S(d)^(R))^(-1).

The additional hypothesis that every own valuation of S(n) is zero is
used precisely to replace S(n)^(R) by S(n). Under that hypothesis, the
stated rational identity and the resulting character identity are valid.
The product retains all child multiplicities.

For the normalized character Psi_R, each own-prime power r^e contributes
gamma_r^e, with gamma_r=product_{s|R,s!=r}(r/s). The zero-own-valuation
hypothesis equates the source exponents with the corresponding sum of
descendant exponents. Every gamma contribution therefore cancels.
There is no leftover universal −1 supplied by reciprocity. This calculation
does not prove the remaining external character is +1 either; its sign
still depends on the localized descendant product.

## 3. Small literal-rational audits and the transfer limitation

An independent literal recurrence verifies

    D(2401)=477420775/926323347210346778591232.

It has zero valuation at both 7 and2399, residue4 at7, and residue1349
at2399, the latter a quadratic nonresidue. The localized correction from
children7,49,343 reproduces this full rational exactly. The prime2399
and the H2 conditions are checked directly.

At n=58906, the verified lower-neighbor factorization is

    58905=3²*5*7*11*17=99*595,

and the upper neighbor58907 is prime. The child obstruction
S(99)=6125/51 is nontrivial but localizes to one outside the root's prime
set. This correctly disproves a transfer based only on H2 and child
nontriviality. The note expressly does not assert the zero-own-valuation
hypothesis at this root, so it does not claim a counterexample to a
stronger transfer that additionally exploits that hypothesis.

No numerical or proof defect was found. All original-target and uniform
character conclusions remain explicitly open.
