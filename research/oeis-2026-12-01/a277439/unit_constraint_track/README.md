# Unit equations with an actual neighboring divisor support

1 December 2026. **A277439 remains unsolved.** This track uses the existing
integral prime basis to separate two exact obligations: the unique prime
completion of a proposed composite support, and realization of that support
by the two actual neighbors. It also proves a new square-coordinate lemma
and two original-input family exclusions in `PRIME_BASIS_SQUARE.md`.
The coordinating researcher and the independent review in
`../squareclass_global_track/PRIME_BASIS_SQUARE_REVIEW.md` accept that
proof, with a separate literal-rational audit of every declared example.
No additional Lean verification is claimed.

## 1. A unit fixes every prime-index coefficient

The reviewed integral multiplicative basis is

    2, c(p) for odd primes p.

For an odd index d write its unique normal form as

    c(d)=2^t(d) product_p c(p)^beta_p(d).

Let C be a finite set of odd composite indices. Put

    t(C)=sum_(d in C)t(d),
    beta_p(C)=sum_(d in C)beta_p(d),
    z_p(C)=-beta_p(C).

If C is the composite part of a binary odd unit product, its selected
prime indices must have coefficients **exactly** z_p(C). In particular,

    t(C)=0,       z_p(C) in {0,1} for every odd prime p.    (1)

Conversely, if (1) holds, adjoining exactly the primes with z_p(C)=1
gives a binary unit product. The completion is unique. These assertions
are direct consequences of the basis theorem, not a new nonvanishing
claim for arbitrary binary sets.

An actual denominator support is divisor-closed. Thus every prime
dividing any member of C must occur, and it must satisfy

    z_p(C)=1 for every p dividing lcm(C).                  (2)

Conditions (1)-(2) are necessary, but they still do not impose the full
shape or spacing of two neighboring divisor ideals. The next result
does impose those restrictions.

## 2. Reconstructing the composite-bearing branches

For an even n>2, let A_n be the union of the proper divisors greater
than one of n-1 and n+1. The two branches are coprime and disjoint.
Let C be the composite members of A_n. Form a graph on C by joining
two different indices when their gcd is greater than one.

**Reconstruction lemma.** Each nonempty connected component C_i is
exactly the full set of proper composite divisors of one neighbor m_i.
There are at most two components. If L_i=lcm(C_i), then

    m_i = p*L_i, if L_i is a power of the prime p;
    m_i = L_i,   if L_i has at least two distinct prime factors.  (3)

Consequently each component determines its branch uniquely.

### Proof

Indices from different branches are coprime, so no graph edge crosses
branches. A branch has a composite proper divisor exactly when its
prime-factor count with multiplicity Omega(m) is at least three.

If m is a prime power p^a, a>=3, its composite proper divisors are
p^2,...,p^(a-1). They form a connected chain and their lcm is p^(a-1),
proving the first part of (3).

Otherwise m has at least two distinct prime factors. Any two coprime
composite divisors d,e can be connected by choosing p|d and q|e: pq is
a composite proper divisor of m because Omega(m)>=3, and joins d to e.
Divisors already having a common prime are directly joined. Thus the
branch contributes one connected component. If p and q are two distinct
prime factors of m, both m/p and m/q are composite proper divisors and
their lcm is m. This proves the second part of (3).

### A necessary completeness guard

For a proposed set C, connectedness and (3) alone are insufficient.
After reconstructing m_i one must check the **exact equality**

    C_i = {d : d|m_i, 1<d<m_i, d composite}.              (4)

For example C={15} is connected, and its lcm has two prime factors, but
the reconstructed m=15 has no proper composite divisor. It fails (4).
Likewise a connected set missing a required composite divisor is not a
valid branch. This equality is explicit in the characterization below
and in the checker.

## 3. An exact characterization of possible unit completions

Assume C is nonempty and satisfies (1)-(2). Compute its gcd components,
the candidate branches m_i by (3), and check (4). Require at most two
components and pairwise coprime m_i. Let

    P = {primes dividing lcm(C)},
    E = {p outside P : z_p(C)=1}.

Then C can be the composite part of an actual even-root **unit** support
if and only if one of the following cases holds.

| Composite components | Extra primes E | Necessary and sufficient neighboring realization |
| --- | --- | --- |
| Two | Empty | The reconstructed m_1,m_2 differ by exactly 2. |
| One | Empty | At least one of m_1-2,m_1+2 is prime. |
| One | {r} | The other neighbor is r^2 and |m_1-r^2|=2. |
| One | {r,s}, r!=s | The other neighbor is r*s and |m_1-r*s|=2. |

No other case is possible. All proposed neighbors are positive odd
integers greater than one; the prime alternative must pass an actual
primality check, not just have an empty proposed divisor list.

To prove necessity, the branches containing composites are already
fixed by section 2. Every prime factor of such a branch is a selected
prime divisor, giving exactly P. Any additional branch has no composite
proper divisor, so it is prime or semiprime. A prime contributes no
child, a prime square contributes its prime once, and the product of
two distinct primes contributes both once. There is only one spare
branch when C has one component, and none when it has two.

For sufficiency, construct the specified pair. Equation (4) gives its
entire composite support C. Its prime support is exactly P union E,
which agrees with z_p(C) by (1)-(2). The normal form then has zero
2-coordinate and zero every prime-index coordinate, proving S(n)=1.

Thus a nonempty C gives **at most two** possible original roots, both
m_1-1 or m_1+1 in the one-component case, and at most one in the
two-component case. If C is empty, triangular independence of prime
columns shows a unit support must itself be empty, hence both neighbors
are prime. This is an exact equality-dependent reconstruction, not a
method that replaces an arbitrary nonunit support by a smaller one.

## 4. New proof consequences and the remaining smallest pattern

`PRIME_BASIS_SQUARE.md` proves, for every odd prime p,

    beta_p(p^2) in {1,2},
    B_p(D(p^3)) in {2,3}.

For distinct odd primes q<p it also proves

    beta_p(p*q)=1,
    B_p(D(p^2*q)) in {3,4}.

The proof expands a contracted recurrence whose extra factor-prime edges
have affine defect at least two. The old square-boundary path estimate
therefore still applies; at the upper boundary only a single extremal
dyadic path can survive, and a prime-index node stops that path.

These positive coordinates exclude an actual input if one neighbor is
p^3, or p^2*q with q<p, and the other neighbor is prime or semiprime.
The opposite branch's prime-index columns cannot change the coordinate.
As a result, a non-twin even counterexample must have at least two
composite children. If it has exactly two, it must have one branch p^4
or p*q^2 with q<p, and a prime or semiprime opposite branch. These last
two forms remain unresolved in general.

## 5. Targeted exact checks and limits

`verify_composite_reconstruction.py` checks eight fixed actual supports,
including both one- and two-component cases, and one factorization-only
large branch. It reconstructs the complete composite ideals, including
the existing large p*q^2 own-cancellation example. No large canonical
value is computed for that example.

Six fixed normal forms are reduced from complete canonical prime-exponent
vectors and reconstructed with literal Fraction arithmetic. A useful
boundary is

    m=1455=3*5*97,
    C={15,291,485},       t(C)=0.

Its unique required prime coefficients at 3,5,97 are respectively
4,15,-2, whereas divisor closure requires 1,1,1. Thus zero height does
not provide a unit completion even for this complete one-branch ideal.
At the saved own-prime cancellation m=7^4, the ordinary 7-valuation is
zero, but the c(7)-basis coordinate is -2. Neither observation supplies
a universal own-coordinate survival theorem.

`verify_prime_basis_square.py` checks six declared square boundaries and
eleven declared original roots by complete canonical vectors, integral
basis elimination, and literal rational reconstruction. The cases include
p=3, later prime stopping at 1009 for p=127, a prime-square opposite
branch at n=362, and both orientations of semiprime opposite branches.
The all-parameter conclusions rely on the written path proof, not these
finite tests.

`prime_basis_own_coordinate.py` retains four pre-existing own-prime-zero
power branches, the separate saved 3^9 family (ordinary own coordinate
119), and a frozen inconclusive 19-prime diagnostic. All exact
scopes and outputs are in their JSON files. There is no extension of a
consecutive verification interval, no new binary block pool, and no
claim that the unrestricted prime-basis own-survival assertion is true.

The final two saved-case checks sharpen that caution. As proved and
independently verified in `OWN_BASIS_LIMIT.md`, larger-own cancellation
persists in the conditional family q^2=10p-1, q<p. At the saved branch
373649*1933^2 both own prime-basis coordinates vanish simultaneously.
At the actual prime-opposite branch 1622617*6977^2, the larger coordinate
still vanishes but the smaller coordinate is4. Thus generic all-own
survival for a single divisor product is decisively false in this basis
as well; the actual-prime-opposite example is detected by the changed
coordinate. Neither table supplies an original counterexample.

Reproduce from the repository root:

```sh
python research/oeis-2026-12-01/a277439/unit_constraint_track/verify_composite_reconstruction.py
python research/oeis-2026-12-01/a277439/unit_constraint_track/verify_prime_basis_square.py
python research/oeis-2026-12-01/a277439/unit_constraint_track/prime_basis_own_coordinate.py
python research/oeis-2026-12-01/a277439/unit_constraint_track/saved_two_prime_basis.py
```

## Remaining obligation

The reconstruction theorem makes the necessary nonlinear compatibility
explicit. A successful descent must preserve zero height, every forced
prime bit, completeness of each proper-composite-divisor ideal, and the
gap of exactly two between the reconstructed neighbors. Merely deleting
a composite column or choosing a different set of prime repairs does
not preserve these conditions. No general reduction preserving them,
no proof excluding the remaining p^4 or repeated-smaller-prime pattern,
and no original counterexample has been obtained here.

## Parallel-checkpoint reconciliation

Before this pass was saved, checkpoint `a226a7a2` added an independently
developed reconstruction for actual even H2 supports in
`../actual_integer_lattice_track/README.md`. The arguments agree on
component reconstruction and the need for full divisor saturation. The
version above states the general even-root prime/semiprime alternatives;
in H2 a composite branch without composite children can only be a lower
prime square, as the parallel proof explains. Both proofs are retained.
The parallel `(0,4)` audit of the large prime-opposite example also
agrees with this pass and is not additional original-input coverage.
