# Sources on squares and a genuine obstruction to quotient commutation

2 December 2026. **A277439 remains unproved.** This continuation derives
an exact compressed squareclass recurrence, then disproves a natural
premise that would allow the existing Frobenius identity to pass through
neighbor shifts modulo the root source classes. The obstruction holds
on an entire prime-square family and includes actual H2 roots.

The complete source-span candidate itself survives one targeted reuse
of previously saved difficult inputs. This is finite evidence only. No
original-conjecture interval was generated or extended, and no new Lean
module is claimed. A separate coordinating mathematical review accepts
the stated identities and obstructions in
[`COORDINATING_REVIEW.md`](COORDINATING_REVIEW.md).

## 1. Exact source compression

Work over the squareclass space `V=Q_(>0)/(Q_(>0))²`, with addition of
prime-valuation parities. Write `a(n)=[n]`, `u(n)=[c(n)]`, and extend
both by zero at 0 and 1 where appropriate. Let

    (P f)(n) = sum_(1<d<n, d divides n) f(d),
    (L f)(n) = f(n-1)+f(n+1),       Z=I+P.

The canonical relation is `(I+LP)u=a`. Define the transformed source
`h=Za`, the squareclass of the product of all divisors of n. If
`n=product p^(e_p)`, its p-coordinate is exactly

    e_p*(e_p+1)/2 * product_(q!=p)(e_q+1) mod2.       (1)

Summing the p-exponents over every divisor proves (1). It yields the
complete classification:

- If every exponent is even, `h(n)=[sqrt(n)]`.
- If exactly one exponent is odd, at a prime p, then `h(n)=[p]` when
  that exponent is 1 modulo 4, and `h(n)=0` when it is 3 modulo 4.
- If at least two exponents are odd, `h(n)=0`.

Thus nonzero h is supported on squares or integers that are a prime
times a square, with the displayed further exponent restriction. A
fourth power has h=0. This statement is about the ordinary integer
source, not about the canonical value c(n).

Multiplying the canonical relation on the left by Z gives

    (I+P+LP+PLP)u=h.

Consequently, if `Q=P+LP+PLP`,

    u=h+Q u,     u=sum_(j>=0) Q^j h.                 (2)

All sums are locally finite: every index in P, LP, or PLP is strictly
below its input whenever it contributes. In PLP, first take a proper
divisor d, then a proper divisor of d-1 or d+1. The cases n=1,2 have
empty relevant sums. Hence (2) is a valid alternative well-founded
recurrence, not a formal inversion of a nontriangular operator.

This compression does not establish noncancellation. It creates three
types of smaller-index edges and retains their characteristic-two
multiplicities. It does not turn an arbitrary descendant collection
into the two complete neighboring divisor sets of a smaller root.

## 2. The commutator remains nontrivial modulo the root source span

The earlier squareclass work proved a Frobenius identity for P, but P
and L do not commute. A possible repair would have been to claim that
their commutator on the canonical source is absorbed by

    W_n=span_F2{[n-1],[n],[n+1]}.

That premise is false, even at actual H2 roots.

**Theorem.** For every odd prime p and `n=p²+1`, the p-coordinate of

    ((PL+LP)a)(n)

is one, whereas the p-coordinate of every vector in W_n is zero.
Thus the commutator lies outside W_n.

### The LP contribution

The proper divisors greater than one of `n-1=p²` consist only of p.
They give p-coordinate one. No divisor of `n+1=p²+2` is divisible by
p, since p is odd. Therefore `(LP a)(n)` has p-coordinate one.

### The PL contribution

Here the ordinary integer product underlying the squareclass is

    product_(1<d<n, d divides n) (d²-1).             (3)

Pair each proper divisor d with `k=n/d`. This involution has no fixed
point: p²<n<(p+1)², so n is not a square. Both d and k lie between 2
and `(p²+1)/2`.

For each such d, `v_p(d²-1)` is either zero or one. Indeed, if p²
divided `(d-1)(d+1)`, the odd prime p could not divide both factors,
so d would be congruent to +1 or -1 modulo p². Neither residue has a
representative in `2<=d< p²-1`.

Since `dk=n=1 modulo p²`, d is congruent to +1 or -1 modulo p exactly
when k is. The two valuations in each pair are therefore equal, and
their sum is even. The entire product (3) has even p-valuation. Thus
`(PL a)(n)` has p-coordinate zero. Adding the preceding LP contribution
proves the theorem.

Finally `[p²]` has zero p-coordinate because its exponent is two, and
neither p²+1 nor p²+2 is divisible by p. Therefore the same prime
coordinate annihilates all of W_n and separates the commutator.

### Actual H2 examples

At p=3, n=10 is H2: the composite neighbor is the lower square 9 and
the upper neighbor 11 is prime. The commutator class is `{2,3}`.

At p=5, n=26 is H2 with both neighbors composite, 25 and 27. It has

    (PL a)(26)={2,7},       (LP a)(26)={3,5},
    ((PL+LP)a)(26)={2,3,5,7}.

The three source classes are `{}`, `{2,13}`, and `{3}`. The coordinate
at 5 already separates the commutator from their span. Thus the failed
premise cannot be rescued by requiring H2 or a nonempty composite-child
set.

The theorem concerns the commutator on a. It does not claim that every
more elaborate reordering error on an unknown sequence is nontrivial,
nor does it refute the conjectured position of the actual `[S(n)]`.
Any operator proof would need additional cancellation identities that
are specific to the canonical solution; the root source quotient alone
does not justify commuting P and L.

## 3. The exact one-step unit condition and the lost geometry

Let A_n be the **parity** multiset of the actual children of n: an index
occurring in both branches is removed modulo two. For each k let Q_k
be the parity row of Q in (2). Define

    B_n = symmetric difference of Q_k over k in A_n,
    H_n = sum_(k in A_n) h(k),
    G_n = product_(d in B_n) c(d).

Applying (2) to the entire actual product gives the exact identity

    [S(n)] = H_n + [G_n].                            (4)

In particular, a hypothetical rational unit S(n)=1 must satisfy

    [G_n] = H_n.                                    (5)

This is a concrete necessary equality, not a smaller original unit
product. The set B_n is completely determined by the original two
divisor lists and the three explicit edge types in Q.

### The correction is explicit in the root integers

Write `r(m)=product p^floor(v_p(m)/2)`, the largest integer whose
square divides m. The valid Frobenius identity gives

    P²a(m)=(tau(r(m))-1)[m],

because every source `m/q²` has the same squareclass as m. Since
`h=(I+P)a`, we have `P h=P a+P²a`. The ordinary product-of-divisors
formula therefore yields

    (P h)(m) = [sqrt(m)]                    if m is a square;
    (P h)(m) = (tau(m)/2+tau(r(m)))[m]       if m is nonsquare,

where the integer coefficient is reduced modulo two. Thus H_n is
known explicitly from the factorizations of n-1 and n+1.

If both neighbors are nonsquares, **H_n belongs to W_n**. In that
case (4) preserves the root-source coset:

    [S(n)]+W_n = [G_n]+W_n.                           (6)

If there is a square neighbor, the extra class is its square root.
Modulo W_n, H_n is exactly the sum of these square-root classes. Two
neighbors of an input n>2 cannot both be integer squares differing
by two. This describes the full source correction; no hidden higher
source remains in (4).

### Even the source-free case does not preserve an actual support

At the actual even H2 root n=28, A_28={3,9}. Direct calculation of Q
gives

    Q_3={2},       Q_9={2,3,4,5},
    B_28={3,4,5},  H_28=0.

The set B_28 is not the parity child set of **any** original root.
An even root has only odd children. At an odd root t>=5, the largest
proper divisor of t+1 is (t+1)/2. It cannot divide t-1, because their
greatest common divisor divides 2 and (t+1)/2>2. It is therefore the
largest surviving child. A largest surviving child of 5 forces t=9,
whose parity child set is {4,5}, not B_28. The boundary root t=3 has
only child 2 and also fails.

The exact values are

    G_28=c(3)c(4)c(5)=5,
    S(28)=81/80=G_28*(9/20)².

Thus (6) is valid, but it has left the class of actual neighboring
products. Replacing B_n by an arbitrary divisor-closed set would also
be invalid; the previous closed-set square example already rules out
the generic nonsquare premise.

At n=26 the transformed support happens to be an actual smaller one:

    A_26={3,5,9},   B_26={4,5}=A_9,   H_26=[5],
    S(26)=5*S(9)*(9/80)².

Here n=9 is H1, not H2, and [5] is outside W_26. Both the H2 condition
and the desired source quotient are lost. These are failures of the
unconditional transformation as a descent. They do not refute a new
transformation that makes essential use of a genuine unit hypothesis.

### An exact rational equality, retaining all multiplicities

The preceding obstruction is not just an artifact of forgetting
multiplicities. There is an exact rational lift. Let A*_n contain both
actual proper-divisor lists with their original multiplicities. Write

    Delta(k) = product_(d divides k) d,
    q(k,d) = the nonnegative integer multiplicity of d in
             the three edge types P+LP+PLP at k,
    b_n(d) = sum_(k in A*_n) q(k,d),
    J_n = product_(k in A*_n) Delta(k),
    K_n = product_d c(d)^b_n(d).

Multiplying the defining identity

    c(k) * product_(d in children(k)) c(d) = k

over k itself and every proper divisor of k gives

    c(k) * product_d c(d)^q(k,d) = Delta(k).

Multiplication over A*_n now yields the exact positive-rational identity

    S(n) K_n = J_n.                                  (7)

Thus a hypothetical unit root must satisfy **K_n=J_n**, not merely
equality modulo squares. Every canonical term occurring in K_n has
index at most floor((n+3)/4): each first child is at most (n+1)/2,
and each of the three Q edge types then lowers the index to at most
(k+1)/2. The integer J_n is explicit in the neighboring factorizations.

For m=product p^e_p, the contribution of that branch to v_p(J_n) is

    binom(e_p+2,3) * product_(q!=p) binom(e_q+2,2)
       - e_p*(e_p+1)/2 * product_(q!=p)(e_q+1).        (8)

To prove (8), sum v_p(Delta(k)) over all k dividing m using
sum_(j=0)^e j(j+1)/2=binom(e+2,3), then subtract Delta(m).
The excluded divisor 1 contributes zero. In particular, every prime
factor of J_n divides n-1 or n+1.

The examples above have

    n=28: J_n=81,  K_n=c(2)^4*c(3)*c(4)*c(5)=80;
    n=26: J_n=405, K_n=c(2)^6*c(3)^2*c(4)*c(5)=480.

Equation (7) genuinely reduces the largest term index, but the weights
b_n(d) do not give another original root product. A full-unit descent
would need to use K_n=J_n to force a smaller actual H2 equality; merely
having a shorter weighted identity does not do that.

### The remaining algebraic step

A proof from (4) needs additional information about B_n that prevents
(5), or a unit-dependent rewriting of (5) as the full unit equality at
a strictly smaller actual H2 root. The current identities give neither.
Even when H_n is absorbed by W_n, nothing proves that the exact
transformed support is an actual pair or that a replacement preserves
the relevant quotient. The n=28 classification shows this is a real
missing structural step rather than an omitted formal manipulation.

## 4. Targeted stress test of the surviving full-span candidate

The existing frozen `v2_zero_non_twins.csv` contains 455 saved roots,
ending at 9975222. Exactly 28 of those roots are H2. Their 2-coordinate
vanishes as an integer, so they form a principled difficult test set
for the stronger full squareclass assertion.

`frozen_span_probe.py` factors those saved inputs exactly, computes
their complete canonical parity vectors, and compares each `[S(n)]`
with all eight combinations of the three root source vectors. All 28
lie outside the span; none is a rational square. The saved 3-coordinate
parities agree independently with every corresponding CSV row.

This calculation uses 6801 canonical term states. It enumerates no new
root interval. The input CSV digest and every tested full squareclass
are saved in `frozen_span_results.json`. The finite absence of a failure
does not prove the all-H2 span assertion and is not being used as such.

## 5. Verification and remaining obligation

`verify_compression.py` compares the canonical and compressed recurrences
on exactly those 28 saved roots and their actual denominator products.
The evaluators share elementary exact factorization and divisor lists;
the compressed evaluator never calls the original recurrence. Four
separate literal rational evaluations with trial-divisor enumeration
check small boundaries. Seventeen fixed source factorizations exercise
all branches of (1). Six fixed odd primes check the commutator identity
both as squareclass vectors and as valuations of literal integer
products, retaining the complete divisor-pair involution.
The two one-step examples at 26 and 28 additionally check the exact Q
rows, explicit source corrections, literal square ratios in (4), the
full rational identity (7), and the exponent formula (8).

Run both scripts from this directory. Outputs are
`frozen_span_results.json` and `compression_checks.json`.

The global obligation remains to prove that the full actual H2 product
has a nonzero coordinate, or to produce an exact unit counterexample.
Equations (1)–(2) provide an exact alternative representation. The
commutator theorem explains why the most immediate quotient/Frobenius
descent from that representation is invalid. No completed global
descent is claimed. The independent coordinating review is linked above;
it accepts these scoped results without certifying the missing descent.
