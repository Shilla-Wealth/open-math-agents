# Independent review of the primitive-divisor route

1 December 2026. This review checks the fixed failures in
`../primitive_divisor_track/primitive_probe_results.json` and the corrected
small-support lemma supplied by that track. It makes no claim to solve
A277439. The numerical checks use literal rational arithmetic, independently
of the originating memoized scalar valuation evaluator.

## 1. Two order-based shortcuts are false

The successive powers of 17 modulo 7, for exponents 1 through 6, are

    3, 2, 6, 4, 5, 1.

Thus the multiplicative order is 6 and the first occurrence of either
sign of 1 is at exponent 3. Nevertheless the independently computed
canonical values satisfy

    v_7(c(17))=v_7(c(289))=v_7(c(4913))=0,
    v_7(D(4912))=7,
    v_7(D(4914))=-7.

The branch sums cancel exactly, even though 7 divides 17^3+1. Since
the nontrivial proper divisors of 17^4 are 17,289,4913, this gives

    v_7(D(17^4))=0.

The full reduced fraction for that product is saved in
`primitive_independent_checks.json`; its numerator and denominator have
138 and 447 bits respectively. This is a failure of a primitive-divisor
survival lemma, not an original counterexample.

There is a separate early-support failure. The first five powers of 3
modulo 11 are 3,9,5,4,1, so their first signed order is 5. Yet

    v_11(c(3^4))=v_11(c(81))=-1.

Absence of an earlier direct prime-power neighbor does not exclude
support appearing through descendants.

The subsequent fixed sign example also passes independent rational
verification: Phi_6(19)=7^3, while the 7-valuations at c(19),c(19^2),
c(19^3) are 0,1,4. Their product D(19^4) therefore has 7-valuation +5.
It refutes a mandatory negative sign, not the existence of some
surviving primitive prime in every case.

## 2. The corrected support lemma is valid

**Lemma.** Let ell be prime, let M>0, and suppose

    M congruent to either 1 or -1 modulo ell,
    M<=ell^2-1.

For every proper divisor d>1 of M, one has v_ell(c(d))=0. Consequently
v_ell(D(M))=0.

**Proof audit.** If the valuation at such d were nonzero, at least one
canonical signed divisor path would end at an ell-divisible terminal
t>=ell. Write

    M=kd,       k>=2,
    d=Qt+B,     Q>=1,       |B|<=Q-1.

The zero-length path is included by Q=1,B=0. The lower bound gives

    kQ(ell-1)+k <= M <= ell^2-1.

If kQ>=ell+1, the left side is at least ell^2-1+k, a contradiction.
Thus kQ<=ell and

    |kB|<=kQ-k<=ell-2.

But kB is congruent to the selected sign of 1 modulo ell. The size
bound leaves only kB=1 or kB=-1, incompatible with k>=2 dividing it.
For ell=2 the bound |kB|<=0 immediately excludes the odd congruence;
there is no missing small-prime case. This rules out every possible
source path, so no cancellation assumption is involved.

The bound cannot simply be enlarged to ell^2+1: at ell=3,M=10,
the actual value has v_3(D(10))=-1.

## 3. Guard on the strict-negativity corollary

For M=p^j with p prime, j>=1,

    D(p^(j+1))=c(M)D(M).

If M>2 and a neighbor M+/-1 is a **composite multiple** ell*h with
h>=2, the checked large-prime theorem gives v_ell(c(M))<0 under
ell^2>=M+1. The lemma above gives v_ell(D(M))=0. Hence

    v_ell(D(p^(j+1)))<0.

No multiplicative-order hypothesis is needed. The composite-neighbor
guard is necessary: M=4,ell=5 satisfies the congruence and size bounds,
but its selected neighbor 5 is prime and v_5(D(2^3))=0. For odd p and
odd ell, with M=p^j>2, the selected even neighbor is automatically a
composite multiple, but that parity argument or the explicit guard must
remain in the statement.

This is a sufficient conditional obstruction. No assertion that a
suitable large prime ell always exists in those neighbors has been
proved. Any application back to an original root with a p-power neighbor
must also control the other neighboring D-product; the usual prime-other-
neighbor hypothesis supplies that control.

## 4. Local order windows in the completed note

The two local formulas in section 5 of the originating note are valid.
For ell>=5, below 2ell-1 every c(h) has only its direct ell-source.
For an odd root n<4ell-3, only the child ell can contribute, and only
at n=2ell+/-1. This gives its first formula.

For the second formula, n<8ell-7 makes every child smaller than
4ell-3. Such children have positive ell-coordinates at ell,2ell,3ell,
and negative coordinates at 2ell+/-1 and 3ell+/-1. Their positive
contributions at the odd root have multiplicities 1,2,3 at
2ell+/-1,4ell+/-1,6ell+/-1. The negative children return through
quotient two, adding one back at 4ell+/-1 and 6ell+/-1 and adding
one at the two +/-3 offsets around each center. Higher quotients
are excluded by parity or the strict bound. The resulting coefficients
are exactly those in its displayed formula (3). The retained direct
valuation v_ell(n) correctly includes ell=5,n=25.

The stated order consequences follow by excluding the +/-1 offsets;
for base 3, division by 3 excludes the +/-3 offsets at every earlier
exponent >=2. Its exponent-one case is smaller than ell. The strict
boundary failures at (p,ell,n)=(5,7,25) and (3,11,81) are valid.

This review accepts these elementary formulas and their conditional
consequences. It does not independently audit the external primary-source
scan or relabel Zsigmondy's theorem as a result proved here.

## 5. Independent computation

Run from the repository root:

    python research/oeis-2026-12-01/a277439/six_step_track/review_primitive.py

This script constructs c and D by forward multiplication over proper
divisors using Fraction, through the largest fixed required neighbor 6860.
It imports neither the originating script nor any saved valuation data.
It saves the full branch products, all three 17-power values, their
product, c(81), the modular residues, and the 19-power sign failure.
It also checks the corrected
support lemma for the ten primes from 2 through 29, every permitted M
below ell^2, and each individual proper divisor. These finite checks
audit the proof boundaries; the universal conclusion follows from the
path inequality above. The two order-window formulas are independently
checked in 72 first-band and 148 second-band instances at the four
declared primes 5,7,11,19.

The corrected support lemma and the guarded corollary are accepted as
written mathematics. No Lean compilation is claimed by this review.
