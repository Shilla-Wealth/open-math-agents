# Companion-prime repair and an infinite covering obstruction

2 December 2026. **A277439 remains open.** This pass independently
reviews the all-multiplier ray theorem, derives a second-prime repair
for every odd-multiplier cancellation class, and proves that a prime
cannot always be found along the resulting companion chain. The last
failure occurs at an actual H2 input and is certified without expanding
its enormous rational denominator.

The review is in `RAY_REVIEW.md`. It accepts the theorem with its
explicit source and alias bounds, and clarifies that the half-slope
adjacent coefficients vanish even when their indices are eligible.
No additional Lean module is claimed.

## 1. Exact half-slope coordinate

Write

    c(n)=n/S(n),  S(n)=D(n-1)D(n+1),
    D(m)=product_(1<d<m, d|m) c(d).

Let L>1 be odd, p>2L prime, sigma,epsilon in {-1,1}, and

    d=2p+sigma,  m=Ld,  n=m+epsilon.

The reviewed half-slope theorem computes the **complete** coordinate
`v_p(S(n))`, independently of either sign. Writing L=3^e h with
3 not dividing h, its value is

| Odd multiplier | Nonzero case | Coordinate in the nonzero case |
|---|---|---:|
| h=1, so L=3^e>1 | e odd | -1 |
| h>1 | e even | -1 |

In the other cases the coordinate is zero. Thus a zero forces e>=1
and L>3. The actual child 3d then belongs to the **same** proper-divisor
set, with cofactor L/3. This companion requirement does not need the
previous bound M<7p on the maximum child.

## 2. A companion prime repairs every zero class

**Theorem.** In the preceding setting, if

    q=3p+2sigma

is also prime, then c(n)!=n, for either orientation epsilon.

If the p-coordinate is nonzero, it already excludes a unit. Suppose
instead that it is zero. Then 3|L and L/3>1, and

    3d = 2q-sigma,
    n = (L/3)(2q-sigma)+epsilon.

The bound p>2L gives q>2(L/3). Removing one factor three flips the
parity of e, while leaving the distinction h=1 versus h>1 unchanged.
The table therefore gives

    v_q(S(n))=-1,  v_q(c(n))=1,  q does not divide n.

This proves the theorem. It retains every source and alias through the
exact half-slope result; it does not argue from an isolated primitive
coefficient alone. It applies whether the other neighbor is prime or
composite, and makes no claim that q is always prime.

For example, the previously saved H2 cancellation at n=1574 has
L=15,p=53,sigma=-1,epsilon=-1. Its 53-coordinate is zero, but
q=157 is prime and its denominator coordinate is -1. Literal rational
arithmetic independently verifies both values.

### Odd-length companion chains

For odd j>=1 with 3^j dividing L and L_j=L/3^j>1, put

    sigma_j=(-1)^j sigma,
    p_j=(3^j d-sigma_j)/2.

These are positive odd integers, and `3^j d=2p_j+sigma_j`.
The bound p>2L implies p_j>2L_j. If the original p-coordinate is zero,
the same parity flip shows that any prime p_j gives

    v_(p_j)(S(n))=-1.

Hence a hypothetical unit forces **every such odd-step companion to be
composite**. For pure L=3^e in the zero class, e is even and the last
odd step is j=e-1, with cofactor three. That selected child is the
actual maximum: m/3 is maximal in the owning branch, and the opposite
odd neighbor has no factor three and therefore no larger proper divisor.

This endpoint fact does not make its half-index prime. Section 3 gives
an explicit obstruction to that missing assertion.

## 3. A fixed covering system defeats all odd-step companions

Take sigma=1 and suppose

    p = 22216 mod33215,  33215=5*13*7*73.

For every k>=0 define

    Q_k = (3^(2k+1)(2p+1)+1)/2
        = (3(2p+1)9^k+1)/2.

The following fixed congruence classes cover all nonnegative k:

| Prime divisor of Q_k | Class of k | Corresponding residue of p |
|---:|---|---|
| 5 | k even | p=1 mod5 |
| 13 | k=1 mod3 | p=12 mod13 |
| 7 | k=2 mod3 | p=5 mod7 |
| 73 | k=3 mod6 | p=24 mod73 |

The four p-residues combine to the displayed progression. The modular
periods follow from `9²=1 mod5`, `9³=1 mod13`, `9³=1 mod7`, and
`9⁶=1 mod73`. Substitution at each representative exponent proves the
listed divisibility. An even k is in the first class. An odd k is in
one of the next two classes unless divisible by three, in which case
it is 3 mod6. This proves coverage for **every** k, without a finite
search replacing the infinite statement.

Every positive p in the progression is at least 22216, so Q_k exceeds
all four possible divisors. Consequently every odd-step companion is
composite. No assertion about infinitely many prime p in this
progression is needed; the next section certifies one prime instance.

## 4. The covering failure occurs inside actual H2

Use the exact integers

    p = 9845446441,
    d = 2p+1 = 3^10 * 31^2 * 347,
    L = 3^10 = 59049,
    m = Ld = 3^20 * 31^2 * 347,
    n = m+1 = 1162727533848268.

The integers p and `n+1=1162727533848269` are prime. All prime factors
of the composite lower neighbor m have square below n+1, so this is
an actual even H2 input with a prime opposite neighbor. Also p>2L.

Because e=10 is even, its complete p-coordinate vanishes. Moreover
p has the stated residue modulo 33215, so **every odd-step companion
Q_k is composite**, including all available steps j=1,3,5,7,9. At the
last step, `3^9 d=m/3` is the actual maximum child. Thus maximality does
not rescue prime availability at the end of the chain.

This is not a counterexample to the original conjecture. Set

    ell = 2981352650893.

This is prime, and the maximum satisfies

    M=m/3=130ell-1,  n=390ell-2.

Since n<ell², the exact first-source interval consists only of
coefficient 390, and the complete valuation is

    v_ell(c(n)) = C(390,-2) = -C(130,-1) = 4.

The final kernel value uses `C(130,-1)=-tau(65)=-4`.
Since ell does not divide n, this independently excludes c(n)=n.
Equivalently `v_ell(S(n))=-4`.

The example gives a rigorously certified boundary of this particular
proof route. It does not disprove a descent using a different coordinate
or an invariant combining the complete neighboring divisor sets.

## 5. Verification and primality certificates

Run from the repository root:

    python research/oeis-2026-12-01/a277439/ray_independent_continuation/verify.py

The checker uses only the Python standard library. It evaluates the
declared kernel boundaries, six literal rational root products, the
covering system's periods and residue coverage, and both complete
prime coordinates of the large H2 example. It does not expand the full
large rational denominator. The exact data are in `checks.json`.

`lucas_certificates.json` proves the three large primes p, n+1 and ell,
with nine recursively checked nontrivial certificates. Each factorization
of N-1 is exact; every prime factor is itself certified or exhaustively
trial-divided below 10000. The verifier checks a base a satisfying
`a^(N-1)=1 modN` and
`gcd(a^((N-1)/r)-1,N)=1` for every prime r dividing N-1. These are the
full-factorization Lucas criterion: for every prime divisor q of N, the
order of a modulo q is divisible by every full prime power in N-1,
so q-1>=N-1 and q=N.

The optional `build_certificates.py` uses SymPy only to propose the
factorizations and bases for those three fixed targets. The independent
verifier does not import it or use an oracle for primality.

This pass has a fixed, declared scope. It does not extend a consecutive
verification interval, establish prime existence along arbitrary chains,
or add a tenth checked Lean module.

## 6. Independent reviews completed in this directory

- `RAY_REVIEW.md` audits the all-multiplier dyadic-ray theorem, including
  the half-slope source isolation and all parity/central boundaries.
- `HEIGHT_REVIEW.md` confirms the two odd-H2 residual-height failures by
  a separate scalar recurrence and literal rational reconstruction.
- `MINIMAL_SUPPORT_REVIEW.md` reviews the near-multiple formula,
  prime-power inheritance, and the exact quartic own-basis zero at
  `p=269` by an independent ordinary-column elimination.
- `SHARP_SUPPORT_REVIEW.md` gives a complete independent path proof of
  `q^2<10p-1 => B_p(D(pq^2))>=1` for odd primes `q<p`, including all
  source-prime corrections and prime stops below `5p`.
- `MINIMAL_SEMIPRIME_REVIEW.md` proves arithmetically that the remaining
  two-composite-child H2 unit configurations must have a prime opposite
  neighbor, using the previous support classification.

The accompanying `review_height.py`, `review_minimal_support.py`, and
`review_sharp_support.py` each save their exact declared checks in the
corresponding JSON artifact. These reviews preserve the distinct scopes
of ordinary valuations, prime-basis coordinates, branch-only failures,
and actual H2 roots.
