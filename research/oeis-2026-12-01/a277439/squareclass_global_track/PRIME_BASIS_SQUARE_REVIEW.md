# Independent review of the prime-basis square theorem

1 December 2026. Reviewer: the squareclass/operator research track.

**Accepted as a partial theorem about the canonical recurrence.** This review
does not establish the unrestricted A277439 statement. The reviewed source is
`../unit_constraint_track/PRIME_BASIS_SQUARE.md`. No Lean compilation is claimed
for this new argument, and no use is made of the unproved canonical main.

## Coordinate and path audit

The integral basis `2, c(q)` for odd primes `q` is the previously proved
triangular basis. Its coordinate `B_p` is an additive homomorphism of positive
rationals, not an ordinary prime valuation. At a prime index the prescribed
basis value is final. The contracted recurrence is applied only at composite
indices, and retains both the ordinary factor multiplicity and canonical
branch multiplicity.

For a new factor-prime edge `x=hq`, `q=kd+epsilon`, the affine relation is
`x=hk*d+h*epsilon`, with `h,k>=2`. Its defect is at least two. A canonical
edge has relation `x=kd+epsilon` and defect at least one, attaining one only
when `k=2`. Composition therefore gives `x=Qt+B`, `|B|<=Q-1` for every
source path. Equality requires only canonical quotient-two edges with
aligned signs. The positive edges cannot occur in an extremal path. This
also proves that a claimed extremal path has multiplicity one, if it survives
the prime-index stops.

For `R<=p^2-1` and `R=+/-1 mod p`, a path from a proper divisor `d=R/k`
would give `R>=kQ(p-1)+k`. Thus `kQ<=p` and `|kB|<=p-2`. The congruence
forces `kB=+/-1`, impossible because `k>=2`. This argument concerns path
existence and is unaffected by cancellation signs.

At `R=p^2+1`, the same estimates give `kQ<=p+1` and `|kB|<=p-1`.
The congruence leaves `kB=1-p`; consequently
`k | gcd(p-1,p^2+1)=2`. The only possible child has `k=2`, and then
`Q=(p+1)/2`, `B=-(Q-1)`, terminal `t=p`. The possible path is unique and
entirely dyadic. All nonterminal indices, **including the starting child**,
must be composite. This guard correctly excludes the superficially negative
endpoint at `p=3`, because its starting index is the prime 5.

## Exact coefficients and extension

The extra positive term at the composite source `p^2` is explicitly
`2*sum_(d in A_p) b_p(d)=0`; every such child is below `p`. It is not silently
discarded. If the dyadic endpoint survives for `p>3`, the Mersenne primality
factorization makes its length even. At `p=3` it does not survive. Therefore

    B_p(c(p^2)) in {1,2},
    B_p(D(p^3)) in {2,3}.

For distinct odd primes `q<p`, the bound `pq+1<=p^2-1` lets the same closure
argument eliminate all neighboring `D` coordinates at `pq`. The source
weights are `B_p(p)=1`, `B_p(q)=0`, so `B_p(c(pq))=1`. Listing the four
proper divisors of `p^2*q` gives

    B_p(D(p^2*q))=2+B_p(c(p^2)) in {3,4}.

At an actual even root the two odd neighbors are coprime. If the opposite
neighbor is prime or semiprime, its proper-divisor product is a product of
prime-index basis columns whose primes all differ from `p`. A prime square
contributes its one proper prime divisor once. Thus the opposite coordinate
is exactly zero. The positive displayed coordinates prove `S(n)!=1` and
therefore `c(n)!=n` for both stated families. Ordinary valuations would not
justify this step; the reviewed proof correctly uses the integral basis.

## Small composite-support classification

The counting formula `tau(m)-omega(m)-2` applies to a **composite** neighbor
`m`; a prime neighbor has zero composite proper divisors separately. This
qualification was requested in the source during review.

For a composite prime power `p^a` the count is `a-2`. For two distinct
prime factors it is `(a+1)(b+1)-4`. Three or more distinct prime factors
already give at least `2^3-3-2=3`. Therefore zero, one, and two composite
proper divisors have, respectively, the forms

    p^2 or pq;       p^3;       p^4 or p^2*q.

A prime neighbor is also a zero case. Exactly two composite children cannot
be split over two cube branches: distinct positive cubes greater than one
cannot differ by two. Hence the reviewed classification is exhaustive.
The new repeated-largest-prime exclusion leaves precisely a `p^4` branch
or a `p*q^2` branch with `q<p`, opposite a prime or semiprime, among possible
even non-twin unit roots having exactly two composite children. No exclusion
of those remaining forms is claimed.

## Independent numerical audit

`review_prime_basis_square.py` is an independent implementation using the
literal `Fraction` canonical recurrence and descending elimination by the
literal prime-index values. It imports none of the reviewed implementation
and does not use the contracted recurrence or its endpoint theorem to
calculate a coordinate. It checks the same six declared square boundaries
and eleven declared actual roots against the saved certificate. The fixed
checks cover the `p=3` starting-prime cut and the later prime cut at 1009.
These checks audit the formulas; the all-parameter statements rest on the
path argument above. They are not a range verification of the main theorem.

## Two fixed mixed-prime coordinate audits

The separate `review_saved_two_prime_basis.py` independently evaluates the
two previously selected branches `m=p*q^2`, whose child order is
`[q,p,q^2,pq]`. It imports no code from the reviewed track. Its two-function
source-weight and canonical recurrence uses only the zero rule for indices
below the target prime, not the sharper `2p-1` band cutoff. All 73,390
factorizations used in this calculation have their prime factors certified
by complete trial division through an Eratosthenes sieve.

The exact term vectors are:

| p | q | B_p terms | B_q terms | Coordinate sums |
|---:|---:|---|---|---|
| 373649 | 1933 | (0,1,-2,1) | (1,0,2,-3) | (0,0) |
| 1622617 | 6977 | (0,1,-2,1) | (1,0,2,1) | (0,4) |

Both agree with `../unit_constraint_track/saved_two_prime_basis_checks.json`;
the independent result is `saved_two_prime_basis_independent_checks.json`.
The first branch therefore refutes guaranteed detection by its two own
prime-basis coordinates. The calculation does not assert that its full
vector vanishes or that it is an original counterexample. The second
branch is the one appearing in the previously certified prime-opposite
root 78986608690392; its smaller-prime basis coordinate does survive. The
new computation audits the branch coordinates, while primality of that
opposite neighbor is part of the prior saved certificate.
