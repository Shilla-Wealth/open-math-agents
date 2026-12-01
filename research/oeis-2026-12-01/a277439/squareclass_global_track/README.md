# Full squareclasses and a three-source obstruction

1 December 2026. **The unrestricted A277439 theorem remains unproved.**
No counterexample to the original statement is obtained here. The exact
operator identities and failed generic shortcut below are proved; the
actual-neighbor span assertion is an explicitly unproved candidate.

This track uses the canonical positive rational recurrence

    c(1)=1,
    c(n)=n/[D(n-1)D(n+1)]  (n>=2),
    D(m)=product_(1<d<m, d|m) c(d).

Write `S(n)=D(n-1)D(n+1)`. In the squareclass vector space
`V=Q_(>0)/(Q_(>0))^2`, write `[x]` additively. Its coordinates are all
ordinary prime valuations modulo two. No coordinate is discarded in the
full-vector calculations.

## 1. A valid Frobenius identity for proper divisors

For a `V`-valued sequence `f` with `f(1)=0`, define

    (P f)(m)=sum_(1<d<m, d|m) f(d).

For every integer `r>=0`,

    (P^(2^r) f)(m)
      = sum_(q>=2, q^(2^r)|m) f(m/q^(2^r)).             (1)

To prove this, let `T_q f(m)=f(m/q)` when `q|m`, and zero otherwise.
Then `P=sum_(q>=2) T_q` on sequences vanishing at 1. The sums are locally
finite, the operators commute, and `T_a T_b=T_(ab)`. In characteristic
two, squaring eliminates the mixed terms. Iterating gives (1). In
particular, `P^2` retains exactly the nontrivial square quotients.

This identity is not itself a descent for the canonical recurrence.
Let `u(m)=[c(m)]`, `a(m)=[m]`, and `v=P u`. Extend these sequences by
zero at index 0. With the neighbor operator `L f(m)=f(m-1)+f(m+1)`,
also using `f(0)=0` at the boundary, the canonical equations are

    u=a+L v,       v=P a+P L v,       [S(n)]=(L v)(n).  (2)

The operators `P` and `L` do not commute. For example, for the scalar
sequence supported only at index 3, `(P L f)(6)=1` but `(L P f)(6)=0`.
Consequently squaring the divisor operator does not replace iterations of
`P L` by a square-divisor operation. No claim of nonvanishing follows from
(1) alone.

## 2. A root-specific candidate, still unproved

The concrete assertion investigated was:

> At every non-twin H2 root `n>2`, the vector `[S(n)]` lies outside the
> F2 span of `[n-1]`, `[n]`, and `[n+1]`.

Here H2 has the existing meaning: for every prime `p` dividing a composite
neighbor, `p^2<n+1`. The statement is stronger than nonsquareness at these
roots. Since zero belongs to the indicated span, it would in particular
exclude `S(n)=1` throughout H2. It has not been proved.

Equivalently, finite-dimensional linear algebra says that the assertion
at one root holds exactly when there is a finite parity character

    chi(x)=sum_(p in F) v_p(x) mod 2

which vanishes on all three root integers and takes value 1 on `S(n)`.
All vectors involved have finite support, so the usual separation of a
vector from a subspace applies. The character may use several primes.

For example, at `n=26`, `S(n)=27/32` has squareclass `{2,3}`, while the
three root squareclasses are `{}, {2,13}, {3}`. There is no prime in the
support of `[S(n)]` outside the union of the three source supports. The
two-coordinate character `v_2+v_13 mod 2` nevertheless separates them.
Thus requiring one new external prime would be an unjustified stronger
shortcut even at a small H2 input.

The H2 qualification matters: at the H1 root `n=11`,

    S(11)=120,       [S(11)]=[10]+[12].                 (3)

This refutes the same span assertion without the H2 restriction. It is
not a counterexample to A277439, since `120!=1`.

### Frozen finite evidence

`span_probe.py` recomputes the existing prefix through `n=2000` by the
literal full-vector canonical recurrence. All **263** H2 non-twin roots
in `3<=n<=2000` lie outside the span. An initial count of 264 included
the endpoint `n=2001`; the saved reproducible result uses the smaller
explicit endpoint 2000. No range extension was made.

The separate `targeted_squareclasses.py` checks four fixed previously
saved prime-power roots. Their nonsquareness had already been proved by
Legendre characters in `../paired_arithmetic_second_track/README.md`,
section 3, and is not claimed as new here. The full-vector recomputation
also supplies the following three-source-span witnesses:

| Root n | Prime-power neighbor | Odd valuation witness | Active source nodes |
|---:|---:|---:|---:|
| 2400 | 7^4 | 17 | 24 |
| 24137568 | 17^6 | 19 | 676 |
| 824843587680 | 953^4 | 13 | 7677 |
| 350548070339040 | 4327^4 | 17 | 42930 |

Each listed prime has odd valuation in `S(n)` and divides none of
`(n-1)n(n+1)`, so its single coordinate annihilates all three root
integer classes. These are four finite certificates, not a universal
survival theorem. Intermediate factorizations are recomputed and exactly
certified by trial division; the saved JSON retains compact witness
summaries rather than the large factorization cache.

## 3. A generic odd divisor-closed square obstruction fails

The nonempty odd set

    T={3,5,7,15}

is closed under proper divisors greater than one, yet

    c(3)=3/2,       c(5)=5/6,
    c(7)=7/24,      c(15)=135/224,

and therefore

    product_(d in T) c(d)=225/1024=(15/32)^2.            (4)

This is a decisive failure of nonsquareness for arbitrary odd
divisor-closed products. It does not give an actual unit product, and
`T` is not a full neighboring-divisor support. Any use of the existing
H2 embedding construction introduces additional children whose
squareclasses must be retained. Thus abstract divisor closure cannot
replace the exact neighboring supports in a proposed squareclass proof.
`span_probe.py` independently checks (4) using exact `Fraction` values
from the literal recurrence.

## 4. A twin-prime-parameter family with square ordinary source products

There is also an elementary stress test for a fresh-source argument.
Take any twin prime pair `L-2,L` with `L>=5`, and put

    n=L*(2L-3)^2-1.

The exact neighboring identities are

    n-1=(L-2)*(2L-1)^2,
    n+1=L*(2L-3)^2.                                    (5)

These are even H2 roots from the already known twin-square construction;
the construction itself is not new here. Define the ordinary divisor
source product, as distinct from the canonical product `D`, by

    A(m)=product_(1<d<m, d|m) d.

Both `A(n-1)` and `A(n+1)` are squares for every parameter in (5).
Indeed, if `m=r*a^2`, with `r` prime and `gcd(r,a)=1`, then
`tau(m)=2*tau(a^2)` and `tau(a^2)` is odd. The product-of-divisors
identity gives

    A(m)=m^(tau(m)/2-1),

whose exponent is even. On the upper side the needed coprimality follows
from `gcd(L,2L-3)=gcd(L,3)=1`. On the lower side
`gcd(L-2,2L-1)=gcd(L-2,3)`; the sole exception is `L=5`, where the
neighbor is `3^5` and its ordinary proper-divisor product is `3^10`,
also a square.

Thus all ordinary source contributions from the top neighboring divisor
sets cancel modulo two in this family. Any nonzero `[S(n)]` is supplied
by the descendant recurrence, which is exactly the part not removed by
the Frobenius identity.

The saved test uses only the twelve declared parameters

    5,7,13,19,31,43,61,73,103,109,139,151.

All twelve exact full squareclass vectors lie outside the three-source
span. For the first root `n=244`, the root integer classes are
`{3}, {61}, {5}`, whereas `[S(244)]={2,3,11,13,17,41}`. The integer
2 divides `n` to an even power, so its parity character is a separator.
This is evidence on a structured family, not a proof for all its
parameters and not a new range scan.

## 5. Reproduction and remaining gap

Run from this directory:

```sh
python targeted_squareclasses.py
python span_probe.py
python review_prime_basis_square.py
python review_saved_two_prime_basis.py
```

The first two programs save the corresponding JSON records. The third
belongs to the independent audit of the other track's new universal
prime-basis square and cube-neighbor theorems; see
`PRIME_BASIS_SQUARE_REVIEW.md`. It uses a fresh literal rational
recurrence and descending literal prime-column elimination and agrees
with all six square boundaries and eleven fixed original-root examples.
The fourth program independently audits two declared mixed-prime branches;
its review records simultaneous vanishing of both own prime-basis
coordinates in one branch, which is a limitation of that proposed detector
and is not a unit-product counterexample.

The root and paired-arithmetic researchers independently audited the
Frobenius argument, noncommutation witness, closed-set square failure, and
twin-parameter ordinary-source proof. The paired track's separate exact
checks are saved in
`../unit_constraint_track/review_squareclass_identities.py` and
`../unit_constraint_track/squareclass_identities_review_checks.json`.
They reproduce (4), the `(1,0)` noncommutation values at index 6, both
ordinary source squares at `n=244`, and its full squareclass. This review
does not assert the unproved all-H2 span candidate.

This squareclass route currently lacks an argument separating `[S(n)]`
from the three root source classes at every H2 input. The exact
Frobenius identity neither commutes past the additive neighbor shifts
nor controls the remaining descendant cancellation. The frozen finite
tests and the valid source-square family observation do not close that
gap. No Lean theorem or completion of the canonical target is claimed.
