# Independent global assessment of A277439

Date: 2026-12-01. This is a research checkpoint, not a proof of the conjecture.

## Outcome

No unrestricted proof and no counterexample were obtained. In particular, this
attack did not establish a descent that preserves the two full neighboring
divisor sets. The existing large-prime and valuation-kernel theorems remain
valid; none of the observations below closes their global coverage gap.

## 1. What quotienting out composite sources actually gives

This finite-dimensional formulation makes one obstruction to a proposed
triangularity argument explicit. It is an exact reformulation, not a new
nonvanishing theorem.

Fix an upper index N and use coordinates 2,...,N. Let B be the strictly
lower-triangular integer matrix whose entry B(n,d) is the number of times d
occurs as a proper divisor greater than 1 of n-1 or n+1. Both branches are
retained, including multiplicity. Put R=(I+B)^(-1), which is an integer
matrix because B is nilpotent. Let F have entries F(m,p)=v_p(m).

The complete prime-valuation matrices of c(n) and S(n)=n/c(n) are exactly

    valuations(c) = R F,
    valuations(S) = B R F = (I-R) F.

On the free abelian group with basis e_2,...,e_N, the kernel of the
prime-factorization map F has the following explicit integer basis, indexed
by composite m:

    r_m = e_m - sum_{p|m} v_p(m) e_p.

Indeed, subtracting the corresponding multiples of r_m eliminates every
composite coordinate of a vector. Its remaining prime coordinates are
exactly its image under F, so they vanish precisely when the original
vector belongs to the displayed span. Linear independence follows by
reading the composite coordinates.

Consequently, S(n)=1 says that the specific signed row B(n,.) R is an
integer combination of these composite-source relations. Its largest
nonzero index has a positive coefficient coming from an immediate
denominator child. That fact alone proves nothing: a relation r_m itself
has a positive coefficient at its largest, composite index. Thus the
unipotent triangular structure does not prevent rational cancellation.
A successful argument here needs an additional restriction on these
particular rows, derived from the adjacent full divisor sets. No such
restriction was proved.

## 2. Reachable maximal primes can cancel inside a single D(m)

An explicit small example is useful because cancellation is not confined
to combining D(n-1) and D(n+1). The proper divisors greater than 1 of 160
are

    2, 4, 5, 8, 10, 16, 20, 32, 40, 80.

The largest prime appearing anywhere in their complete, uncancelled
recurrence dependency graph is 13. Nevertheless,

    D(160) = 2^45 * 5^5 * 7 / (3^12 * 11),

so its 13-adic valuation is zero. In particular,

    c(40) = 1120/13,
    c(80) = 931840/19683 = 2^11 * 5 * 7 * 13 / 3^9.

These are the only two displayed divisor terms involving the prime 13,
and their valuations cancel. The term c(80) receives its 13 contribution
through c(27), where

    c(27) = 1215/728 = 3^5 * 5 / (2^3 * 7 * 13).

No larger prime can occur: for c(80), the nontrivial root branch is D(81),
whose children are 3,9,27; the other neighbor 79 is prime. For c(40), the
children are 3 and 13 from D(39), while 41 is prime. Direct inspection of
the remaining listed divisor terms gives dependency primes at most 11.

The displayed rational values and D(160) identity were independently
checked using Python Fraction and the defining proper-divisor products,
after the example was first found by exact integer prime-exponent
recursion. This is a counterexample to an extremal-prime shortcut, not to
the A277439 conjecture. An already recorded example at D(275) has the same
kind of cancellation.

## 3. Independently reconfirmed local kernel identity

This identity was already obtained in the earlier large-prime work; it is
recorded here only as an independent confirmation, not as a new result.
For the centered universal kernel C,

    C(a,0) = 1,
    C(a,1) = 1 - tau(a) - 1_{2|a} C(a/2,1).

The first equation follows immediately because no q>=2 divides either
1 or -1. The second follows because one branch has offset zero and
contributes tau(a)-1, while the other can only have q=2.

Writing a=2^r u with u odd gives

    C(a,1) = C(a,-1)
           = 1_{r even} - (floor(r/2)+1) tau(u).

It is strictly negative for every a>1. Thus the band centered at ap has
a nonzero first off-center coefficient. The global valuation, however,
adds contributions from every admissible band and prime power. Beyond
the isolation hypotheses, the other bands may cancel this contribution.
The formula cannot be used as an unrestricted witness for a prime
dividing n-1 or n+1.

## 4. Why the modular and reciprocity ideas did not finish

For a direct edge d|(n-1) or d|(n+1), the index n is congruent to +1 or -1
modulo d. The source factor d can therefore interact simply with an
appropriate residue symbol. The rational c(d) also contains primes
introduced by its descendants, and the same congruence supplies no
control over those primes. Ordinary Jacobi symbols can additionally lose
their required coprimality. Replacing them by Hilbert symbols removes
that domain problem but does not supply the missing recurrence identity.

The previous simultaneous-splitting observation against n-1,n,n+1 was
not assumed to imply that a general rational first argument is a square.
The previously documented counterexample to that generic implication
still applies. No identity particular to the actual S(n) was obtained
that would repair the inference.

## Status

This independent pass confirms where the global difficulty lies without
resolving it. Neither source triangularity, maximal reachable primes,
nor a direct-edge reciprocity calculation forces a nonzero final prime
valuation. The remaining task is a genuinely additional noncancellation
argument using the exact adjacent divisor structure, or an exact
counterexample. None is claimed here.
