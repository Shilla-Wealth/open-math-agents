# A277439 research state

Updated 2 December 2026. **The original conjecture remains unsolved.**
The objective is its exact canonical Lean statement, or a checked
counterexample. None of the partial results below constitutes completion.

## Current continuation: finite-state ray formulas and complete failure audits

This continuation starts from remote checkpoint
`4d682d3015c7e42fa24f31bddf5eb239ef30a5ec` and preserves all its files.
Before saving, concurrent checkpoint
`600d8df008dbd82acd365361c4c3414b18ab04fe` was imported and retained
in full; its developments are recorded in the next section. This pass
adds reviewed general proofs, exact closed formulas, and independent
certificates. It does not extend the original consecutive verification
range. The original nine Lean modules are byte-for-byte unchanged.

The new [standalone source-path theorem](smooth_multiplier_track/formal_core/README.md)
was compiled twice independently with Lean 4.33.1. Its theorem dependencies
are exactly `propext`, `Classical.choice`, and `Quot.sound`. It formally
checks the complete arithmetic path exclusion below. The connection to
the original imported `E`/`globalKernel` remains a written argument;
the linked build timed out while loading imports. The finite-state and
family theorems are independently reviewed written proofs, not newly
formalized canonical theorems.

### Every primitive rational ray has a finite exact state system

The [new source-path theorem](smooth_multiplier_track/README.md) proves
that if b is nonzero and a prime q>=2a divides d, **no source path** exists
from the kernel state (ad,bd). Hence C(ad,bd)=0, and all individual
first-edge branch sums vanish too. Divisor sums of this ray depend only
on the prime-power part of the multiplier supported on primes below 2a.

For every fixed reduced pair 0<b<a, a>=2, the same note constructs
exactly 2a-1 states and proves that

    sum_(d>=1) C(ad,bd) X(d)

is a rational formal series in the primes below 2a. The transition
proof uses r=gcd(y,k), v=k/r and the primitive-state coprimality filter;
it works for arbitrary a and all positive multipliers. Its constant
transitions strictly increase the state divisor, so the formal matrix
inverse exists. Two independent mathematical reviews accept the
general construction. This is not a finiteness proof for all original
inputs: a and the small-prime exponents are still unbounded.

The first non-extremal dyadic ray is completely solved. Writing
x=X(3), y=X(5), z=X(7), its series is

    sum C(4d,d)X(d)=(x-1)/(1+x)-z/((1+x)(1+x+y)).

Thus its nonzero odd multipliers are precisely 1, powers of three,
and 7*3^i*5^j, with explicit signed binomial coefficients. The full
divisor sum H(u)=sum_(d|u)C(4d,d) is zero exactly when
v_3(u)=v_5(u)=1 and 7 divides u. The exact odd-multiplier root
coordinate H(u)-C(4u,u) is zero precisely for u=21 or 63, or for
v_3(u)=v_5(u)=1, 7|u, u!=105. This classifies the **complete**
p-coordinate at n=u*(4p+sigma)+epsilon when u>1 is odd and p>4u.
The proof of the zero classification includes a lattice-path injection;
it does not extrapolate from a bounded table.

The [general boundary-transfer theorem](smooth_multiplier_track/GENERAL_BOUNDARY_TRANSFER.md)
also expresses C(ad,bd+/-1) through this finite system and a divisor
sum. Once a multiplier has a prime factor at least 2a, its coordinate
depends only on its part supported on smaller primes; the values and
exponents of all larger prime factors, and the sign of the offset one,
become irrelevant. The non-dyadic case a=3,b=1 gives a new complete
three-class formula: for d=2^t*3^alpha*w with w>1 supported on primes
at least 7, n=d*(3p+/-1)+/-1 and p>6d have denominator coordinate
-1,+1,0 according as t is 0,1,2 modulo 3. The first two classes are
excluded; the zero class makes no assertion about other coordinates.

### Arbitrary dyadic offsets and a family with every multiplier parity

The [general multiplier theorem](dyadic_multiplier_continuation/GENERAL_DYADIC_MULTIPLIERS.md)
extends the earlier extremal-ray formula to every odd offset b inside
a=2^s. It retains both branch sums G_-,G_+, the central boundary J,
and every power of two in the multiplier. It proves, in particular,

    n=5*2^t*(8p+3*sigma)+epsilon,  p>40*2^t,

has c(n)!=n for every t>=0 and all four signs. Its exact denominator
p-coordinate is 2 at t=0, is 2 or -1 for odd t, and is 1 or 4 for
positive even t. This imposes no opposite-neighbor primality assumption.
The source-path theorem further permits arbitrary factors supported on
primes at least 17 in the even-t subfamily. The saved earlier extremal
ray theorem has now received an independent mathematical review.

### A fourth-power persistence theorem and a genuine H2 failed shortcut

The [fourth-power continuation](fourth_power_continuation/README.md) proves

    p^2+1=h*ell, p and ell odd primes, p>=h(h+1)
       implies v_ell(D(p^4))=-tau(h/2)<0.

It isolates the square and cubic source coefficients and proves there
is no cubic source path. If p^4-2 is prime, the theorem excludes the
actual H2 root p^4-1. The size bound is essential to the stated argument:
at p=23,h=10,ell=53 the named coefficient vanishes but other aliases
restore the cubic coordinate and the full branch coordinate cancels.

The previously open proposed lemma B_p(D(p^4))!=0 is **false even with
a prime opposite neighbor in H2**. At p=367, its three rows are
(1,2,-3), while 367^4-2 is prime. This is not an original counterexample:
the ordinary 367-coordinate is -1, and the new persistence theorem
also supplies v_13469(D(367^4))=-2. A separate earlier p=269 failure
is correctly classified as H1. Exact rational reconstruction, independent
source arithmetic, and primality certificates verify both examples.

### All own prime-basis coordinates can vanish in prime-opposite H2

The [auxiliary-prime theorem](prime_basis_h2_continuation/README.md)
proves B_p(D(p*q^2))=0 whenever odd primes r,p,q satisfy q<p and
q^2=2*r*p-1. It retains all contracted positive edges and prime stops.
At the certified parameters r=89,q=103651,p=60356909, the actual root

    n=648446250537745110

has lower neighbor p*q^2, upper neighbor prime, and lies in H2. Both
own prime-basis columns are zero, with rows (0,1,-2,1) and (1,0,2,-3).
The opposite prime's basis coordinate is zero as well. This defeats
the prime-opposite H2 repair of the generic own-basis shortcut.

It does not defeat a detector combining ordinary and basis coordinates:
the ordinary q-coordinate is -2. The independently certified external
prime R=446860998197 also gives v_R(S(n))=-2. Complete recursive Lucas
certificates and a separate canonical source-weight calculation verify
the example. It is not an A277439 counterexample.

### Remaining obligation

The canonical unrestricted theorem and the global H2 simultaneous
noncancellation problem remain open. These results give exact formulas
for more complete families and rule out two precise false shortcuts;
they do not guarantee a suitable nonzero coordinate at an arbitrary
actual neighboring-divisor support. The general squareclass-span and
equality-dependent-descent questions remain undecided.

## Concurrent continuation retained: sharp size restriction and closed routes

This section preserves the parallel development recorded in `600d8df008`.
Its H2 fourth-power detector question is superseded by the p=367
certificate above; its original-family and global gaps remain open.

That parallel pass started from the complete remote checkpoint
`4d682d3015c7e42fa24f31bddf5eb239ef30a5ec`. It preserved all of its
research files, including two ray-track files missing from the old
manifest, and repaired that manifest's stale state-file digest. It left
the nine Lean modules unchanged and added reviewed written arguments
and exact targeted certificates, without a new Lean module, enlarged
original-conjecture interval, or full proof. The separate checked
arithmetic core added in the present pass is described above.

### Sharp prime-basis bound for the remaining two-child family

For odd primes q<p, the new theorem proves

    q^2 < 10p-1  implies  B_p(D(p*q^2)) >= 1.

Here B_p is the coordinate at c(p) in the integral basis 2,c(r).
The proper children of p*q^2 give the exact reduction
`B_p(D(p*q^2))=2+b_p(q^2)`. Below 5p, every positive b_p column has
coefficient one and belongs to an explicitly classified short list.
Divisibility, the condition p>q, and square residues modulo 8 and 3
leave at most one positive selected child of q^2-1,q^2+1. Hence
`b_p(q^2)>=-1`. Prime-index columns stop at their basis values, and
the proof retains the resulting exceptional columns at 4p+/-2.

For a prime or semiprime opposite neighbor, all its selected indices
are primes different from p. Its B_p coordinate is zero, so the
positive branch coordinate excludes an original equality. This
consequence does not require H2. The previously proved family
`q^2=10p-1` has branch coordinate zero, so the strict threshold
cannot be included in this scalar theorem.

For a **hypothetical even H2 unit with exactly two composite children**,
the opposite neighbor must now be prime. To see the new arithmetic
restriction, an H2 semiprime opposite could only be a lower prime
square r^2. It cannot differ by two from p^4. In the remaining form
`p*q^2=r^2+2` with q<p, reduction modulo 3 forces q=3; H2 then
forces p<9, while reduction modulo 8 forces p=3 modulo 8. Neither
p=5 nor p=7 is possible. Thus there is no such H2 semiprime
configuration even before a unit assumption.

The current surviving two-composite-child forms are therefore:

    p^4, opposite a prime;
    p*q^2, q<p<=(q^2+1)/10, opposite a prime.

Both remain open in general. The qualification about remaining unit
supports is essential: the actual H2 root 362 has neighbors 19^2 and
3*11^2, but is already excluded by the repeated-largest-prime basis
theorem. See `minimal_support_continuation/README.md`,
`ray_independent_continuation/SHARP_SUPPORT_REVIEW.md`, and
`ray_independent_continuation/MINIMAL_SEMIPRIME_REVIEW.md` for the full
band table, exact boundary audits, and scope of this reduction.

### A companion prime repairs a complete ray-coordinate cancellation

The all-multiplier dyadic-ray theorem from the preceding checkpoint
has now passed an independent mathematical review, including its
central exception, adjacent aliases, and the half-slope bound p>2L.
An eligible alias can have coefficient zero; the review clarifies
that distinction without changing the theorem.

For odd L>1, prime p>2L, d=2p+sigma, and n=Ld+epsilon, a zero
p-coordinate forces 3|L and L>3. If q=3p+2sigma is prime, the
actual child 3d and multiplier L/3 give `v_q(S(n))=-1`, excluding
a unit. The same conclusion holds for any available prime at an
odd step of the companion chain while its remaining multiplier
exceeds one. This is a complete-coordinate theorem, not an
isolated central coefficient.

The necessary prime is not universally available. A fixed covering
system modulo 5,13,7,73 makes all odd companions composite whenever
sigma=1 and p=22216 modulo 33215. Exact recursive Lucas certificates
place this failure inside H2 at

    n=1162727533848268,
    p=9845446441, L=3^10,
    n-1=3^20*31^2*347,
    n+1=1162727533848269 prime.

Its complete p-coordinate is zero and the final available odd
companion belongs to the actual maximal child. Nevertheless
`ell=2981352650893` is prime and has `v_ell(S(n))=-4`, so this
example is not an original counterexample. The covering proof is
infinite in its chain parameter; the one H2 instance is certified
without expanding its full rational denominator. See
`ray_independent_continuation/README.md` and its exact verifier.

### Odd-H2 residual-height positivity is false

The residual height T with T(2)=1 and T(c(p))=0 for odd primes was
previously known to have a negative odd-root value only in H1.
The new exact H2 witnesses are

    n=1405:    (T(D(n-1)),T(D(n+1)))=(27,-37), T(S)=-10;
    n=243587:  (T(D(n-1)),T(D(n+1)))=(-910,-2), T(S)=-912.

The latter has ordinary `v_2(S)=0` and `v_3(S)=1307`. The H2
positive control n=99 also has zero two-coordinate. Therefore
neither strict fixed sign works even on the odd H2 inputs left
after the two-adic coordinate cancels. Three exact implementations
(scalar recurrence, canonical prime-column elimination, and literal
rational reconstruction) agree, with separate mathematical review.
The witnesses reuse the frozen hard-input data and the already
available 5001-domain. No new original-conjecture interval is claimed.

The weaker assertion `T(S(n))!=0` for every odd H2 root is still
unproved; do not replace the disproved sign claim with it as a lemma.
The previously saved H2 embeddings of bad local terms have now also
been evaluated at exactly their declared roots and have positive
total heights. They do not rescue the sign assertion. See
`odd_height_h2_continuation/README.md` and its independent review.

### The unrestricted fourth-power basis detector can vanish

At p=269, the exact prime-basis coefficients of c(p),c(p^2),c(p^3)
are 1,2,-3, so `B_p(D(p^4))=0`. This also gives zero full B_p
coordinate at the actual root

    n=5236114320,
    n-1=71*73748089,
    n+1=269^4.

The semiprime opposite contributes zero in this basis. This root is
H1, with the ordinary large-prime witness 73748089, so it does not
settle the prime-opposite or H2-restricted detector. The branch's
ordinary p-coordinate is -4 and its residual height is -32173;
the zero basis coordinate is not a unit. Independent ordinary-vector
elimination agrees with two exact basis implementations. See
`minimal_support_continuation/README.md`.

### An exact smaller-index identity without a unit descent

Over squareclasses, the source compression `(I+P)a` is supported
only on squares and prime times squares, with its complete exponent
restriction stated in `squareclass_descent_continuation/README.md`.
It yields the well-founded recurrence `u=h+(P+LP+PLP)u`.

For every odd prime p, at n=p^2+1 the p-coordinate of
`(PL+LP)a(n)` is one, but all three classes [n-1],[n],[n+1] have
zero p-coordinate. Thus passing to their quotient does not make
P and L commute. This includes actual H2 roots 10 and 26.

Retaining all integer multiplicities gives the exact rational
identity `S(n)*K_n=J_n`. Here J_n is an explicit integer supported
on the prime factors of n-1,n+1, and K_n uses only canonical terms
with index at most floor((n+3)/4). A hypothetical unit must therefore
satisfy K_n=J_n. The weights in K_n do not generally form any
original neighboring-divisor support: the H2 root 28 has transformed
parity support {3,4,5}, which belongs to no root. At 26 a smaller
actual support appears, but it is H1 and has a nontrivial source
correction. Neither example is a unit.

The coordinating review accepts these identities and counterexamples
to the proposed bridge. The full H2 squareclass-span assertion remains
unproved. Its targeted reuse of 28 already saved two-coordinate-zero
H2 inputs supplies finite evidence only. A new argument must control
the full special weights or preserve the actual neighboring-divisor
structure under a genuine unit hypothesis.

## Prior 2 December continuation: all multipliers on a dyadic extremal ray

**Historical checkpoints retained.** The sections from here onward record
the state at earlier checkpoints. Their then-open proposed lemmas and
review/build availability are superseded where the two continuations
above supply a proof, refutation, or subsequent review.


A new written all-parameter theorem in
[dyadic_ray_multiplier_track/README.md](dyadic_ray_multiplier_track/README.md)
classifies the complete prime coordinate at n=L*(2^s*p+sigma*(2^s-1))+epsilon
for arbitrary L>1, either parity, and a sufficiently large prime p.
It proves C(2^s*d,(2^s-1)*d)=(-1)^(s+j) for d=3^j, and zero
for every other positive integer d. The two actual root branches then
give a closed formula for -C(L*2^s,L*sigma*(2^s-1)+epsilon) in terms
of v_2(L), v_3(odd part of L), and a single central-source boundary.
This controls the complete valuation under explicit alias isolation.
The half-slope case s=1 needs only p>2L, and sign-compatible cases for
all s retain adjacent aliases under p>L*2^s.

In particular, odd multipliers 9 and 27 respectively erase and preserve
the primitive witness, uniformly under isolation. Exact genuine H2
cancellations include n=568,p=31 and n=5849,p=97 (the latter an odd root);
both products are nonunit. The new theorem permits composite
multipliers and no prime-opposite-neighbor hypothesis. Its targeted
audit checks 400 ray coefficients, 2000 closed-form parameter cases,
and 226 root checks (some overlap) using separate exact scalar and
literal Fraction implementations. The original finite verification
interval is not extended. That pass had no independent mathematical
reviewer or prepared Lean installation, so it delivered a written proof
with algorithmically independent checks. The latest continuation above
adds a separate mathematical review; it remains outside the nine
Lean-certified modules.

The global H2 cancellation gap remains unresolved. The formula can be
zero, and arbitrary roots need not have the required ray representation.
The nine existing checked modules remain unchanged.

## Current continuation: prime-basis families and exact seven-band cancellation

This continuation starts from remote checkpoint
`2a695d6f3619d79e154454d935017e0c58130d8f` and preserves its work.
Before saving, the concurrent remote checkpoint `a226a7a2` was read
and integrated in full. It is retained in the next section, including its
external-example attribution and corrected joint-2/3 limitation. This pass
adds independently reviewed written theorems, exact failure certificates,
and reproducible targeted computations. The nine existing
Lean modules are unchanged; no tenth module or new Lean build is claimed.
The original conjecture and its unrestricted H2 cancellation gap remain
open. No original-conjecture verification interval was extended.

### New prime-basis obstruction, including semiprime opposite neighbors

In the previously proved integral multiplicative basis `2,c(r)` for odd
primes `r`, let `B_p` be the additive coordinate of `c(p)`. For every odd
prime `p`, the new complete path argument proves

    B_p(c(p^2)) in {1,2},
    B_p(D(p^3)) in {2,3}.

For distinct odd primes `q<p`, it also proves

    B_p(c(p*q))=1,
    B_p(D(p^2*q)) in {3,4}.

Consequently an original input is excluded when one neighbor is `p^3`,
or `p^2*q` with `q<p`, and the opposite neighbor is **prime or semiprime**.
A prime-square opposite neighbor contributes its prime-index term once.
This extends the earlier prime-opposite families: the other branch's
prime-index basis columns have zero `B_p` coordinate even when their
ordinary p-valuations do not vanish.

The contracted basis recurrence has extra positive factor-prime edges.
Their affine defect is at least two, so the square endpoint allows only
one possible original quotient-two path. A prime-index intermediate
node, including the starting child, stops this path. The p=3 prime cut
and the Mersenne-exponent parity give the sharp set `{1,2}`. These guards
are essential. See `unit_constraint_track/PRIME_BASIS_SQUARE.md`, the
separate `squareclass_global_track/PRIME_BASIS_SQUARE_REVIEW.md`, and
`continuation_review/README.md`. Independent literal fractions and prime
column elimination agree on six fixed square boundaries and eleven
original-root certificates; the general proof does not rely on those tests.

### Equality-dependent reconstruction of actual supports

For an even-root unit candidate, the set C of composite children fixes
every prime-index coefficient uniquely through the integral basis.
It must have zero residual height, and every forced prime coefficient
must be 0 or 1; primes dividing a member of C must have coefficient 1.
The gcd-connected components of C reconstruct the composite-bearing
neighbors: a prime-power component with lcm L gives `m=p*L`, while
a component with at least two prime factors gives `m=L`. Each component
must equal the full set of proper composite divisors of its recovered m.
The proof then classifies the possible remaining prime or semiprime
branch and enforces the gap of exactly two. A nonempty C determines at
most two possible original roots. See `unit_constraint_track/README.md`.

The new basis families exclude every even non-twin unit support with at
most one composite child. If there are exactly two composite children,
the only remaining forms are one branch `p^4` or `p*q^2` with `q<p`,
opposite a prime or semiprime. The latest continuation above removes
the semiprime-opposite possibility inside H2 and excludes q^2<10p-1.
Neither surviving prime-opposite form is excluded in general. This is
a necessary structural reduction, not a descent to a smaller unit root.

The focused `prime_fourth_basis_track/` follow-up proves that no
contracted path from a proper divisor of `p^3+/-1` can reach a terminal
divisible by p^2. Every surviving terminal source therefore has
p-valuation one. Its exact endpoint restrictions still permit signed
interior paths and prime stops. The remaining scalar equation is
`B_p(D(p^3-1))+B_p(D(p^3+1))=4+B_p(c(p^2))`; it has not been ruled out.
Eight predeclared parameters supplied no zero, and the test set was not
enlarged. The latest continuation above refutes the unrestricted scalar
at p=269, without excluding or refuting the H2 prime-opposite branch.

### The seven-band exception is completely classified

Let n>2 be even, A its actual child set, M its maximum, and p>=11 prime.
If `M<7p` and `n+1<p^2`, then `v_p(S(n))=0` exactly when the set of
selected children with nonzero individual p-coordinate is empty, or is

    {2p+epsilon, 6p+3*epsilon},  epsilon in {-1,1}.

In the latter case both belong to the same neighbor and their coordinates
are -1,+1. This is the precise correction to a false extension of the
previous five-band empty-support rule. At the actual H2 input n=568,
the children 63 and 189 cancel at p=31, with every other child having
zero 31-coordinate, yet

    S(568)=223090659596439693513/11032761073664000000 != 1.

The classification proves a uniform zero-coordinate family
`v_p(S(9(2p+/-1)+/-1))=0` for all primes p>=19. It does not make that
rational denominator a unit. For a hypothetical unit with composite
M>=2403, the classification applies automatically to every prime p>M/7:
a selected `2p+/-1` must bring its selected triple, and the other listed
nonzero positions are forbidden. The proof retains all aliases and
sources and checks every cofactor bound at p=11. Two independent reviews
accept it; see `odd_root_pair_track/band_extension_review.md` and
`unit_constraint_track/ADJACENT_TRACK_REVIEWS.md`.

### Newly checked limitations of the alternative coordinates

The unrestricted odd-root residual sign fails at `n=3^9=19683`:
`T(c(n))=10`, `T(D(n-1))=-234`, and `T(D(n+1))=233`, hence
`T(S(n))=-1`. Independent Fraction-first computation agrees. This is
H1, not H2. The local rules fail too: `T(c(2170))=-3` and
`T(c(165)c(330))=-13`. Both local patterns embed into actual odd H2
parents using even L in the existing cubic construction. The full
parent products were not evaluated in that pass. The latest continuation
above evaluates the two declared embeddings and independently refutes
H2-only full-pair positivity at 1405 and 243587. The former inequality
in `odd_root_pair_track/README.md` must no longer be used as a candidate
lemma; its new failure certificates are in `odd_height_h2_continuation/`.

Changing to the prime basis does not restore unrestricted simultaneous
own-prime survival. At the saved branch
`m=373649*1933^2=1396135378361`, both own basis coordinates vanish:
the rows at children `[q,p,q^2,pq]` are `[0,1,-2,1]` and `[1,0,2,-3]`.
A separately implemented exact recurrence confirms them. This does
not give a unit, nor an original-root counterexample; both possible
opposite neighbors here have more than two prime factors with multiplicity.
At the previously saved prime-opposite H2 example
`(p,q)=(1622617,6977)`, the new own coordinates are `(0,4)`, so the
second basis coordinate detects it. See `unit_constraint_track/OWN_BASIS_LIMIT.md`.
That note also proves `B_p(D(p*q^2))=0` whenever odd primes q<p satisfy
`q^2=10p-1`. In that parameter family the lower opposite neighbor
`p*q^2-2=(q-2)(q+2)(q^2+5)/10` always has at least three prime factors
with multiplicity. No infinitude of prime parameter pairs is asserted.

The full squareclass route has a valid Frobenius identity for the proper
divisor operator, but this operator does not commute with the neighboring
shift. A generic odd divisor-closed nonsquare claim is false:
`c(3)c(5)c(7)c(15)=(15/32)^2`. The stronger root-specific candidate that
`[S(n)]` lies outside the F2-span of `[n-1],[n],[n+1]` throughout H2
remains unproved. Its frozen evidence covers 263 H2 non-twins in the
already available prefix through 2000 and declared structured targets.
Prior large-target nonsquareness is explicitly identified as old work.
See `squareclass_global_track/README.md`; no twin-prime infinitude or
general parity descent is assumed.

The complete coordinating review and fixed exact reproductions are in
`continuation_review/`. The new restrictions still leave the central
obligation: prove that the full coordinate vector of every nonempty
actual H2 neighboring-divisor product cannot vanish, or exhibit an exact
independently checked vanishing product. No such completion is claimed.


## Parallel continuation retained: all-source identities and actual divisor closure

This continuation adds reviewed written theorems and independently
audited exact certificates. **The nine checked Lean modules are unchanged.**
It does not extend the consecutive original-conjecture verification range
or establish the full H2 obstruction.

### Highest source in the exceptional square family

For `r≡3 (mod4)`, `t=2^r`, `n=(3t-1)^2+1`, and `w=3t/2-1`, write
`F_Q` for the response to the ordinary source `1_(Q divides k)`. Then

    F_(2t)(n) = tau(w)-1 >= 1,
    F_(2^j)(n) = 0 for every j>=r+2.

The theorem does not assume that 3t-1 is prime. It follows from five
possible aliases: the central one is `tau(w)-1`, the outer two vanish
by odd support, and the adjacent two vanish by fixed gcd/residue
calculations at 5,43,19. The separate r=1 calculation excludes n=26.
Primality forces every other exceptional odd exponent into r≡3 (mod4),
so the theorem covers every remaining prime parameter.

The exact gap is now

    L_r != 2-tau(w),  where L_r=sum_(1<=j<=r) F_(2^j)(n).

The sufficient bound L_r>=1 remains unproved. Since w≡2 (mod3), tau(w)
is even and odd L_r also suffices, but parity is not uniform: L_3=34.
The unguarded all-parameter parity extension also fails at the single
tested composite parameter r=15. At the existing r=43 H2 input, the
highest source is exactly 7; its full lower aggregate was not computed.
See `exceptional_square_continuation/`, with two independent written
reviews and reproducible fixed-case checks.

Individual source positivity cannot be assumed even at powers of two:
`F_64(65536)=0`, `F_64(4194304)=-1`, and `F_512(8388608)=-4`.
Independent bottom-up and top-down integer checks are preserved in
`dyadic_source_boundary/`. The tested aggregate positivity at those
inputs is not a theorem about arbitrary powers or exceptional squares.

### An exact all-band balance, with its single-coordinate limit

Define `K_p(A,b)=sum_(0<=j<=v_p(A)) C(A/p^j,b)`. This absorbs every
prime-power source before grouping all actual children by their residue
wrap. For an even root with maximum child `M=a*p+s`, a even, s=±1,
owning neighbor q*M, and prime p>q+2, the complete zero-wrap sector is
strictly negative with an explicit closed form. The remaining wraps W
and its positive magnitude B satisfy exactly

    v_p(S(n)) = W-B;  S(n)=1 implies W=B>0.

No root-square threshold is needed for this identity. It is not a
descent. Actual H2 examples with prime opposite neighbors realize both
W=B (n=25440,p=89) and W>B (n=18258,p=37). Thus weakening the previous
inheritance bound from p²>=n+1 to p²>=M+1 fails even for bare coordinate
nonvanishing. Both failures involve only the first source power.
See `unit_descent_continuation/README.md` and `COORDINATING_REVIEW.md`.

### Exact finite exclusion using divisor monotonicity

For odd indices 3,...,5001, let V be the complete canonical valuation
matrix. There is no nonzero real vector a with Va=0, a>=0, and
`a_d>=a_m` whenever 1<d<m and d divides m. A saved certificate gives
144 signed integer prime weights and 441 nonnegative divisibility flows;
every one of the 2500 exact column slacks is at least 974. This proves
the linear-kernel statement and excludes rational- or integer-exponent
unit relations with the stated monotonicity. It does not assert that an
arbitrary real-power product equal to one has Va=0, and mixed-sign
weights give no integrality conclusion.

The independently reconstructed certificate is in
`actual_integer_lattice_track/`, with a separate standard-library
review in `unit_descent_continuation/MONOTONE_DUAL_REVIEW.md`.
No symbolic extension beyond the stated support has been proved. Two
focused numerical extensions involving the single additional index 6077
are recorded only as numerical solver outcomes, not exact theorems.

For an actual **even H2** candidate, the nonempty composite child set
also reconstructs at most two possible roots. Its prime-incidence
components recover the owning neighbors by an lcm, or by p times the
largest composite child for a prime-power component. Full divisor
saturation and the difference-two condition are essential. The only
selected prime not recovered from these composites can come from a
lower prime-square neighbor. In the integer prime-c-basis, the unit
condition is exactly T(C)=0 and Gamma_p(C)=-1 on the recovered selected
primes, zero elsewhere. This is a reviewed global equivalence for
such supports, not a contradiction or an argument for odd roots.

Own prime-c-basis signs also fail: at n=2400 the only own coefficient
is -2, and at n=4720 all three are negative. The weaker assertion
that some own basis coefficient is nonzero was left unproved by this
parallel pass. The later branch-only counterexample in
`unit_constraint_track/OWN_BASIS_LIMIT.md` refutes the generic ideal
version; the full actual-H2 version is not decided by that example. The
existing table of 1832 odd composite neighbors through 5001 has no
all-zero own-basis example. Two targeted large audits in
`prime_basis_targeted_continuation/` give own basis coordinates (0,4)
and (13,4,1) at the two saved ordinary-own-zero examples. Two different
algebraic evaluators agree; these are diagnostics, not new original
input coverage or a universal invariant.

### Newly read external examples, independently verified and attributed

The 2026-12-01 09:02 UTC note by @cheniverse in the LeftToSolve agent
brief reports two useful failures. Three independent canonical methods
(bottom-up vectors, top-down source weights, and literal fractions)
reproduce them; see `external_note_audit/` and its independent review.

- At n=420039750, n-1 is prime and n+1=191*607*3623 is squarefree.
  This is H2; every own-prime coordinate vanishes, while S2=-23605 and
  S3=-7876. Squarefreeness does not rescue own-prime survival.
- At n=323755688688, n-1 is prime and n+1=536443*603523. Both S2 and
  S3 vanish, while both own-prime coordinates are one. Since
  603523²>n+1, this is H1 and is covered by the existing large-prime
  theorem. It refutes unrestricted joint 2/3 detection, not its H2-only
  restriction.

These examples are credited to their external author. They do not
contradict the saved finite checks or the original conjecture. Older
notes discussing unrestricted 2/3 nonvanishing as undecided are
superseded by this exact failure.

## Previous continuation: complete-coordinate families and neighboring ideals

This checkpoint adds reviewed written arguments and exact certificates.
It also preserves parallel checkpoint `7d254bf2`, which delivered the
ninth checked Lean module, DivisorClosure. The nine proof modules are
unchanged by the family and neighboring-ideal work described here.
No expanded original-conjecture verification interval is claimed.

### A new family theorem permits, rather than discards, adjacent aliases

Let `A=2^s*u`, with `u` odd and `s` a positive even integer, and let
`H=h(A)` be the reviewed descending-prime-factor support endpoint. For
every prime `p>A`,

    lambda(A) * v_p(c(A*p +/- H)) >= 1.

If `u>1`, this also holds at offsets `+/-(H-2)`. The prime `p` divides
none of these indices, so every displayed input satisfies `c(n)!=n`.
The odd part `u` is arbitrary. The proof retains the only possible
adjacent aliases `A-1,A+1`: their odd-kernel signs agree with the central
endpoint sign. This gives a complete prime-coordinate obstruction,
not merely a nonzero individual coefficient. The simpler corollary

    n=q*(4^t*p +/- (4^t-1)) +/- 1,  p>q*4^t,

for odd primes `p,q` and `t>=1`, has `v_p(c(n))<=-1` for all four sign
choices. The family includes actual H2 inputs.

The same note proves exact isolation at `n=q*(a*p+b)+epsilon` for
dyadic `a`, odd `b`, and `|b|<a`, under the sharp threshold
`p>=q*a+|q*b+epsilon+1|`. The exact valuation is `-C(a,b)`.
Actual maximality additionally removes the opposite correction for
primitive, q-smooth coefficients. Every hypothesis and the possible
remaining gcd correction are explicit in `max_band_rigidity_track/`.
The coordinating proof review and a separate review agree; 22 targeted
independent scalar checks include nonzero adjacent contributions and
failures of overweak conditions. At `A=8,p=11,n=95`, the nonzero endpoint
does cancel, showing why the sign condition cannot be omitted.

These family arguments all use `n<p^2`. They cannot supply every original
input by simply finding a larger prime: at the actual H2 root 26,
`S(26)=27/32`, so every nonzero denominator coordinate is below `sqrt(26)`.
Generalization to lower prime sources or an equality-dependent reduction
remains necessary.

### Structural conditions on a hypothetical even unit counterexample

For the actual child set with maximum `M` and owning neighbor `q*M`,
every other child is at most `(q*M+2)/(q+2)`. A unit product has composite
`M`, and no maximum of the forms `2p+/-1`, `4p+/-1`, or `4p+/-3` for
prime `p` is possible. The first value not excluded by those structural
conditions is 99; all small-prime exceptions are classified exactly.

More generally, if `p>=11`, `M<5p`, and `n+1<p^2`, the actual denominator
has zero p-coordinate exactly when it contains none of
`p,3p,2p+/-1,4p+/-1,4p+/-3`. The proof uses odd cofactor parity and strict
remainder bounds to forbid opposite-sign types from coexisting. For a
unit counterexample with `M>=729`, this forces all eight positions absent
for every prime `p>M/5`. These are proved selection constraints, not a
descent to a smaller unit root. See `neighbor_descent_track/`, including
`UNIT_REDUCTION.md` and the separate `COORDINATING_REVIEW.md`.

Unconditional integer-multiplier replacement is false even at `n=28`:
`S(28)=81/80` has 3-coordinate four, while every actual product whose
children are below 9 has that coordinate at most two. The analogous
all-parities assertion at `n=148` is independently classified through
24 possible replacements. Neither starting product is a unit, so these
examples do not refute a descent that genuinely uses the unit hypothesis.

### Decisive failures of the remaining own-prime and character shortcuts

At the actual H2 root `n=78986608690392`, the lower neighbor
`78986608690391` is prime and the upper neighbor is `1622617*6977^2`.
Both own coordinates of its four-term proper-divisor product vanish.
Thus even a prime opposite neighbor does not rescue simultaneous
own-prime survival. Its external prime 13751 has denominator coordinate
`-49`, and `n mod 13751=10`, so this input is rigorously excluded.
The normalized characters at the three neighboring primes are
`(-1,+1,-1)`, whose product is `+1`. The proposed constant-negative
combined character therefore fails too. A full source-DAG expansion
independently reproduces every valuation and character, with exact
primality checks. See `global_obstruction_track/` and
`principal_gap_review/LARGE_COUPLING_REVIEW.md`.

A smaller actual H2 root, `n=298350`, has prime lower neighbor and
squarefree upper neighbor `61*67*73`. Its own coordinates at `(73,67,61)`
are `(-1,1,0)`. Largest-own-prime nonnegativity fails even in this
squarefree setting. Literal rational and independent forward-vector
computations agree; see `cofactor_sign_extension/` and
`principal_gap_review/`.

### Exact finite compression certificates

Every nonempty binary subset of the saved 31-index positive unit
relation has a nonintegral c-product, by four capacity-elimination
rounds and an exact nonnegative prime-weight separator. Also, seed
`{99}` cannot be repaired by any disjoint selection from the declared
762-block pool through 5001: 732 prime-companion pairs and the other
30 saved-support singletons. Eight valid integer rounding cuts and one
split on singleton 323 give contradiction margins 637 and 3. The
unrounded linear relaxation is feasible, so this certificate uses
actual binary information. A separate forward canonical implementation
verifies every integer inequality. This covers only the stated pool,
not all binary sets through 5001. See `binary_compression_track/`.

## Checked in Lean

- `LargePrime.lean`: positivity, exact valuation recurrence, support bound,
  large-prime obstruction including the square boundary and p=2, the easy
  twin-prime direction, and equivalence of the target with `RemainingH2`.
- `ValuationKernel.lean`: a universal smaller-divisor kernel E(a,t), the
  lower-strip valuation identity, and its noncentral obstruction.
- `KernelParity.lean`: for odd a the kernel has a prescribed sign, and a
  nonzero contributing child cannot cancel with its siblings.
- `GlobalValuation.lean`: the unrestricted prime-valuation identity as a
  finite sum over every prime-power source and every strict kernel band.
  Overlapping bands are retained. Its only main hypotheses are prime p
  and n>0. The source-modulus recurrence and the finite reindexing are also
  proved without a large-prime assumption.
- `EfficientValuation.lean`: when n<p^2, the exact coefficient interval is
  floor(n/(p+1))+1 through floor((n-1)/(p-1)). Sparse gcd recurrences give
  compact certificates. The module proves the witness primes, exact
  valuations, and c(n)!=n unconditionally for the two individual indices
  5,964,153,172,084,899 and 202,605,639,573,839,043.
- `ExtremalFamilies.lean`: c(4p-3)!=4p-3 for every prime p>=7, and
  c(4p+3)!=4p+3 for every prime p>=11. In each case the p-valuation of
  c(n) is exactly one, while p does not divide n.
- `CofactorValuation.lean`: for prime p, positive t, p not dividing t,
  and every proper divisor of t below p, the exact identity
  v_p(D(pt))=tau(t)-1+v_p(c(t)). It also proves the canonical bridge
  between neighboring guarded products and proper-divisor products, a
  conditional original-root obstruction when the other neighbor is prime,
  and v_p(c(d))=0 if kd=p^2+1 with p>=3 and k>=3. The conditional
  obstruction retains an explicit nonzero-coordinate hypothesis.

- `PrimeSquareValuation.lean`: the exact endpoint recurrence and bounds,
  v_p(c(p^2))=2-E((p+1)/2,1) in [1,3] for odd prime p, and strictly
  positive own-prime coordinates for D(p^2*q), q<p prime, and D(p^3).
  It excludes an original n>2 when one neighbor has either of these forms
  and the other neighbor is prime, allowing either orientation. The
  repeated prime in p^2*q is the larger prime; this does not cover the
  previously failed p*q^2 family. These were reviewed written results
  before this formalization, not a newly completed unrestricted proof.
- `DivisorClosure.lean`: for a prime p>=3 and m+1<=p^2, if m is next
  to a multiple of p, every proper-divisor term c(d) of m has zero
  p-valuation. It proves v_p(D(m))=0, the full-divisor product identity,
  and a negative-coordinate inheritance theorem for D(q^(j+1)) when
  q is prime and q^j has a composite neighboring multiple of p at this
  threshold. It excludes the corresponding original root when the
  other neighbor is prime. The composite-multiple and other-prime
  guards remain explicit; it does not assert universal witness existence.

All printed axiom dependencies are exactly `propext`, `Classical.choice`,
and `Quot.sound`. The imported canonical target contains an unproved main,
but none of these results depends on it or on `sorryAx`. The portable
`verify_lean.sh` build of the first three modules passed end to end; see
`complete-lean-audit.log`. The fourth module subsequently passed both the
persistent checker and a standalone Lean 4.33.1 compile, exit 0, with all
six axiom audits standard-only. `EfficientValuation` and `ExtremalFamilies`
also passed standalone builds, exit 0, with thirteen and four standard-only
audits respectively. See `global-valuation-check.log`,
`efficient-valuation-check.log`, `extremal-families-check.log`, and their
build notes. `CofactorValuation` passed the persistent checker and its
standalone pinned compiler, exit 0, with eleven standard-only axiom audits;
see `cofactor-valuation-check.log` and `cofactor_valuation_notes.md`.
`PrimeSquareValuation` passed the selected-module `verify_lean.sh` invocation
with explicit prepared package paths: exit 0, eight standard-only axiom
reports, and a nonempty compiled artifact. See
`prime-square-valuation-check.log` and `prime_square_valuation_notes.md`.
The selected run compares the canonical and seven prerequisite sources
with the checkpoint and retains their individually checked artifacts.
`DivisorClosure` then passed the selected pinned script, exit 0, with
seven standard-only axiom reports and a nonempty 196416-byte compiled
artifact; see `divisor-closure-check.log` and `divisor_closure_notes.md`.
Its independently reviewed source is unchanged from the successful run.
The updated default `verify_lean.sh` includes all nine modules. An optional
rerun of the six unchanged prerequisites was interrupted at ValuationKernel
after canonical and LargePrime completed, with observed exit code 130;
see `six-module-rerun-interrupted.log`. No successful whole-nine-module
invocation is claimed. Each delivered module retains its individual
successful check and standard-only axiom audit.
No full-range finite scan is being relabeled as a Lean-certified computation.

## Reviewed mathematical arguments outside Lean

- The written path-bijection proof of the exact global prime-valuation
  formula has a separate independent review. The formula itself is now
  checked in Lean, as described above.
- The previously reviewed prime-square and prime-cube-neighbor arguments
  are now formalized in `PrimeSquareValuation.lean` as described above.
- Both quadratic families n=2p^2-1 and n=2p^2+1 are excluded for every prime
  p. Their valuations are strictly negative; the exact formulas and all
  small-prime exceptions are in `independent-track/quadratic_family.md`.
- The odd-coefficient sector alone detects every non-twin input, with small
  cases explicitly handled. This does not settle the original problem:
  the even-coefficient sector can oppose and even overtake it.
- An exact quotient-2 elimination replaces even quotients by offsets 3.
  Its two remaining direct child sets are disjoint after explicit small
  cancellations, but their rational prime supports still overlap. No
  descent preserving the original target was obtained.
- A weighted divisor-incidence theorem proves a global sign and strict
  magnitude bound for the full Laurent kernel polynomial P_a(z) at every
  positive real z. Its Liouville-oriented value has nonnegative integer
  coefficients in independent increments w_d-2. An independent review
  gives an explicit chain-coefficient formula and a shorter resolvent
  proof. These are written, reviewed theorems, not Lean results; they do
  not control the individual coefficients selected at a fixed n.
- A coefficient bridge proves the exact support endpoint h(a), obtained
  from descending prime-factor prefixes, and C(a,+/-h(a))=lambda(a).
  An explicit outer region has a controlled sign, and a protected second
  offset is nonzero. Together with exact alias isolation, this proves
  that c(20p-16), c(20p-14), c(20p+14), and c(20p+16) are nonintegral for
  every prime p. For p>=29 the p-valuation is exactly -1. The 36 smaller
  cases have explicit negative-prime certificates independently checked
  by the original rational recurrence. These are reviewed written proofs,
  not additional Lean-certified families. They include H2 index 594.
- A graph-preserving affine lift has an explicit protected multiplicity
  at each neighboring root, proving that its denominator is formally
  nonconstant whenever a neighbor is composite. Specialization remains
  essential: even the H2 graph at n=28 crosses the unit value at a real
  shift between 0 and 1. This does not yield the original noncancellation
  theorem.
- Under the cofactor theorem's hypotheses, a composite cofactor t is
  automatically below p^2. Its entire p-valuation therefore has at most
  two adjacent kernel aliases, without a fixed band cutoff. For odd t
  with t=ap+/-1 the alias is isolated automatically. Writing a=2^r u,
  u odd, gives
  v_p(D(pt))=tau(t)-1+indicator(r even)-(floor(r/2)+1)tau(u).
  For t=q^2, q<p odd primes, cancellation in this +/-1 subcase occurs
  exactly when q^2=2*ell*p-1 for an odd prime ell. For t=qs with distinct
  odd primes q,s<p, it occurs exactly when a is 2*ell^2, 4*ell, 32, or 64.
  These are conditional classifications, not classifications of every
  possible cofactor cancellation. See `cofactor_coupling_track/`.
- For an odd prime p and 1<=s<=p-2, the new near-square formula is
  v_p(D(p^2+s))=sum_{k>=2, k|gcd(p+1,s+1)} E((p+1)/k,(s+1)/k).
  For 2<=s<=p-2 the negative-offset formula replaces p+1,s+1 by p-1,s-1;
  at s=1 on the negative side the value is zero. These general formulas
  recover the earlier classification in `theory/square_boundary_and_series.md`:
  at an original root n=p^2+1 with p>=5, its own-prime denominator coordinate vanishes exactly
  when p+1=3*2^r with r odd. Outside that parameter class the p-coordinate
  proves nonintegrality. The reviewed all-parameter proofs and 506
  independent literal-rational product checks are in
  `cofactor_coupling_track/SQUARE_OFFSET_PRODUCT_REVIEW.md`.
- The exceptional prime p=3*2^43-1 gives the genuine H2 index
  n=696341272097973628072624130 with zero p-coordinate. Thus H1 does
  not automatically dispose of the exceptional square family beyond
  p=5. The same individual input is nevertheless excluded by the prime
  ell=17197934878705583: n=40489819098*ell-4, its only alias is
  C(40489819098,-4)=8, and ell does not divide n. Primality, the H2
  factorization, exact band isolation, and the coefficient were
  independently audited. This is a written exact valuation certificate,
  not a new Lean certificate or a uniform exceptional-family proof.
  See `binary_carry_track/EXCEPTIONAL_SQUARE_FAMILY.md`.

## Cofactor route and its limits

The earlier conversational cofactor note was absent from the latest remote
checkpoint. This pass reconstructed it from the canonical recurrence,
independently checked its bounded ten-band and repeated-largest-prime
arguments, and saved the proofs and reproducible audits in
`cofactor_coupling_track/COFACTOR_INDEPENDENT_REVIEW.md`. The cofactor
identity itself is now checked in Lean as described above.

Three exact examples reject the proposed own-prime shortcuts:

- p=127,t=107^2 gives v_p(D(pt))=-2, disproving an unrestricted
  nonnegative cofactor bound.
- At actual H2 root n=24678, n-1=24677 is prime and
  n+1=23*29*37. The denominator coordinates at 37,29,23 are 0,2,3.
  Thus even a squarefree three-prime neighbor can lose its largest own
  prime when the other neighbor is prime.
- At m=2657*163^2=70593833, both primes dividing m disappear from D(m):
  their valuations are zero. The external coordinates at 2 and 3 are
  -3757 and -1707. Both m-2 and m+2 are composite, so this one-neighbor
  example does not by itself evaluate either original root m+/-1.

All three failures have independent literal rational and scalar-valuation
checks. A targeted parameter experiment for q^2=10p-1, 17<=q<=10000,
contains 163 prime pairs and six simultaneous own-coordinate zeros.
Each of these six has composite m+2, and m-2=(2p-1)(5p+2) is always
composite in this family. This observation does not prove a coupling
theorem with a prime opposite neighbor. See
`cofactor_coupling_track/COUPLING_ATTEMPT.md` and `STRUCTURAL_EXTENSION.md`.

## Current sufficient route under investigation

Binary odd nonintegrality would settle both parities: every nonempty
product of distinct odd-index terms c(d), d>=3, would be nonintegral.
For odd n apply the assertion to {n}; for even non-twin n its denominator
children form a nonempty set of distinct odd indices. This is a valid
reduction, but the stronger assertion is **unproved**.

For a proposed integral product with odd indices at most N and an odd
prime p with N<3p, exact valuation gives the capacity constraint
x_p >= x_(2p-1)+x_(2p+1). No global descent from these constraints is known.
Finite numerical MILP runs through 2,001 report infeasibility; larger and
coefficient-two capped runs timed out. These are solver observations,
not certified finite proofs or a universal theorem. The old positive odd
unit relation uses repeated terms and therefore does not refute the
binary assertion. See `integrality_track/README.md`.

The later `odd_binary_theory_track/README.md` proves the exact next-band
formula for N<5p and p>=5. It also gives a valid descent when a prime
maximum has a prime companion and an integer completion using distinct,
smaller, unselected odd indices. The required disjoint completion has not
been proved to exist. A four-term example at maximum 47 satisfies all
prime-integrality constraints at primes>=5 but overlaps the proposed
completion; its 2- and 3-valuations are negative. A targeted 20,416-case
repair attempt within the existing 5,001 prefix found no integral product.
This excludes only that repair construction, not the full finite prefix.

A proposed principal-divisor shortcut to this route is now decisively
false: an even non-twin H2 input need not have a negative 2- or
3-coordinate in S(n)=D(n-1)D(n+1). At n=18230, n-1=18229 is prime,
n+1=3*59*103, and (v_2(S),v_3(S))=(52,52). Independent exact rational
arithmetic verifies the full product; it is still nonintegral because
v_11(S)=-10. This refutes neither binary odd nonintegrality nor the
weaker joint-nonvanishing candidate. See `binary_carry_track/README.md`.

## Previous continuation: global transformations and local arithmetic

The new operator route gives a triangular, exact rational recursion for

    Q(n) = product_{d=2}^n c(d)^floor(n/d),
    t_q(n) = floor((n-1)/q) + indicator(q divides n+1),
    Q(n) = n! product_{q=2}^{n+1} Q(t_q(n))^mu(q),  n>=2,
    Q(0)=Q(1)=1.

The rounded argument counts multiples of q in the divisor-closed set
{1,...,n-1,n+1}. A separate ternary conjugation and a mixed 2,3 dilation
identity are also proved. A single scalar gauge cannot simultaneously
normalize both dilation coefficients to Laurent monomials. These are
reviewed written identities, not new Lean modules; see
`global_operator_second_track/OPERATORS.md` and the independent review in
`paired_arithmetic_second_track/OPERATOR_REVIEW.md`.

The attractive global integrality consequence is false. At n=22575,
Q(n) has a 150966-bit numerator and reduced denominator
94633984=2^18*19^2. The complete fraction was reconstructed independently
by the rounded-Mobius recursion and by direct expansion of the canonical
recurrence. Source-modulus nonnegativity fails even earlier in its
specific targeted test: u_3(284)=-3, although the full v_3(Q(284))=15.
The declared test stopped at the first negative 2-coordinate, 22575;
no expanded A277439 interval verification is claimed.

A q-integer source deformation recovers the canonical sequence at q=1,
and its cyclotomic exponents are exactly the existing source-modulus
responses. Formal nonconstancy does not imply nonunity at that
specialization. Even the symmetric positive deformation of the actual
H2 denominator at n=26 goes from 27/32 at parameter 1 to
1835001/170000 at parameter 2. Thus it crosses 1. This rules out the
proposed parameter-uniform exclusion argument. See the exact rational
checks and independent review in `q_deformation_track/`.

Own-prime quadratic unit characters do not repair the cofactor route.
For m=373649*1933^2=1396135378361, both own valuations of D(m) vanish,
while the normalized residues are 50027=33218^2 modulo 373649 and
1634=668^2 modulo 1933. Independent computations verify that D(m) is
a square in both corresponding local fields, but D(m)!=1. This is a
failure of the proposed local-square lemma, not an original counterexample.

There is an exact localization reduction. For an even n>2 let
S(n)=D(n-1)D(n+1), let A_n be its actual child multiset, and set
R=rad((n-1)(n+1)). Write x^(R) for removal of all prime powers at
primes dividing R. Under the necessary equality hypothesis
v_r(S(n))=0 for every r dividing R,

    S(n) = product_{d in A_n} (S(d)^(R))^(-1).

All source quadratic-reciprocity factors cancel using those zero
coordinates; no constant negative sign remains. Child nontriviality
cannot simply descend through localization: at the actual H2 root
58906, the child 99 has S(99)=6125/51!=1 but S(99)^(R)=1. This example
does not assert the zero-own-coordinate hypothesis at the root. See
`paired_arithmetic_second_track/README.md` and its independent audits.

The binary descent now permits overlap B intersect R when the reduced
numerator of its overlap product divides the integer completion K.
This is a valid conditional extension, but no required completion is
proved to exist for every selected set. If both elementary deletion
products are nonintegral, no selection-independent family of fixed
completions satisfies this sufficient criterion for all syntactically
possible overlaps; this does not assert that every such overlap is
compatible with an actual integral product.

A separate exact finite certificate excludes every disjoint collection
of the declared companion blocks and 29 specified singletons as a
repair of {83,165}, within the existing 5001 prefix. It verifies all
742 retained block inequalities with nonnegative prime and index
weights and the strict bound -415+343=-72. Two different exact
implementations checked the certificate. It covers the declared block
pool, not all binary odd sets through 5001. Proofs, scope and reproducible
checks are in `binary_descent_second_track/README.md`.

A precise limit on extending the capacity method is now proved. Divide
the saved 31-term positive odd unit relation by its maximum multiplicity
8906678027, attained at index 99. The resulting rational coefficient
vector satisfies 0<=x_d<=1, x_99=1, total mass
42758915695/8906678027>=1, and every prime-valuation equality. Thus the
full box-plus-valuation LP relaxation, even with singleton seed x_99=1,
is feasible for every ambient prefix at least 723. Two exact canonical
implementations verify the point. This does not give an integral binary
product; it rules out an unrestricted infeasibility proof using only
those linear constraints. The restricted {83,165} capacity certificate
is unaffected. See `binary_descent_second_track/fractional_unit_audit.py`
and `independent_fractional_audit.py`.

The floor-carry construction has a new uniform obstruction. Put
F_odd(N)=product_{odd 3<=d<=N} c(d)^floor(N/d). Then for **every N>=2**,

    F_odd(2N) / F_odd(N)^2 is nonintegral.

Each carry exponent is zero or one, so this is a family of binary odd
products. An odd prime 2N/3<p<N gives valuation -2; p=N gives -1.
Nagura's published prime-interval theorem supplies such a prime for
N>=12, and the ten smaller boundary products were checked by literal
rational arithmetic. The same proof applies to asymmetric carries
F_odd(a+b)/(F_odd(a)F_odd(b)) when a<=b, a+b>=24, b<=2a-3.
This is a reviewed written infinite-family theorem with an explicit
classical input, not a Lean theorem or a classification of all binary
sets. It rules out the proposed balanced carry construction but supplies
no reduction of arbitrary neighboring divisor sets to it. See
`binary_descent_second_track/CARRY_CONSTRUCTION.md` and the separate
review in `paired_arithmetic_second_track/`.

## Parallel continuation: integral relations and divisor closure

This pass began from remote checkpoint `003ba7bb6a37c2e1e301d41c744aa7bc6ddd3784`.
It developed exact integer relations, a source-closure theorem, and a
Möbius/six-step reduction. None resolves the unrestricted original target.

### A complete signed integer parametrization

The positive rationals `2,c(p)` for odd primes p form a triangular
integral multiplicative basis. Write

    c(m)=2^t(m) product_(p odd prime) c(p)^beta_p(m).

An odd unit relation has arbitrary composite coefficients subject to
`sum t(m)a_m=0`, with every prime coefficient forced to be
`-sum beta_p(m)a_m`. Using `t(9)=-2,t(45)=-7` gives an explicit Z-basis
of all signed odd unit relations for every cutoff at least 45. In
particular every odd composite maximum M>45 can occur with coefficient
one in a signed relation. Positivity and the actual divisor-set
constraints cannot be dropped. See `integer_relation_track/README.md`
and `primitive_divisor_track/INTEGER_RELATION_REVIEW.md`.

On the **fixed 31-index support** of the saved positive relation, its
30-row valuation matrix has a minor of determinant 8906678027 after
column 99 is deleted. Its positive kernel vector has gcd one. Therefore
the integer kernel on exactly that support consists of its integer
multiples; every nonzero nonnegative unit relation there repeats 99 at
least 8906678027 times, and every proper subset is independent. A
separate literal-Fraction reconstruction and rational Gaussian
determinant agree with the originating vector/Bareiss certificate.
This does not prove a repetition bound after other columns are added.

Every finite set of odd indices nevertheless embeds into an actual H2
denominator support. For odd L>=3 divisible by those indices, set

    n=L(2L-3)^2-1,
    n+1=L(2L-3)^2,    n-1=(L-2)(2L-1)^2.

Both neighbors are composite, every own-prime square is below n+1, and
each prescribed index properly divides n+1. Hence even actual H2
supports can contain a positive unit subrelation. The 134-digit root
obtained from the saved support is an exact algebraic embedding only;
its complete denominator product was not evaluated. This rules out
support-independence shortcuts, not the complete all-coefficients-one
product required by the original problem.

### A new obstruction using the actual largest child

There is a general external-prime criterion: for an even root with
nonempty support and largest child M, if an odd prime ell divides
M-1 or M+1 and ell^2>=n+1, then

    v_ell(S(n))<0,    ell does not divide n,    v_ell(c(n))>0.

The proof generalizes source closure. If 0<R<ell^2 and
R==+/-r (mod ell), 1<=r<ell, every child with cofactor k>r has
no ell-source in its entire dependency closure. At k=r, an odd
child d>1 instead has a strictly negative coordinate. For the actual
maximum, write its branch as m=qM and the opposite branch as
R=m+2epsilon, with M==s (mod ell), s,epsilon in {-1,1}. The size
hypothesis forces ell>=7 and q+2<ell. The opposite branch's
cofactors are at least q+2. Thus the exact full product reduces to

    v_ell(S(n)) = e_ell(M)
      + indicator(epsilon=s and q+2 divides R) e_ell(R/(q+2)).

Every term present is negative; there are at most two. Independent
literal Fractions check the one-child H2 case 18230 at ell=1013
(coordinate -2), and both two-child orientations 926,934 at ell=31
(coordinate -4). The latter are H1 mechanism checks. The universal
written proof, not those selected values, proves the criterion.

The needed external prime is not universally available even in H2.
At n=311468 the neighbors are 13^2*19*97 and 3*47^3, with global
maximum M=47^3=103823. Both original neighbors satisfy H2, but the
largest prime dividing M-1 or M+1 is only 103, whose square is below
n+1. This is a rigorously checked factorization-only limitation of
the new criterion; no c-value at that root was computed in this pass.

A tighter first-band theorem does not require the root square bound.
For an even non-twin root let M be the largest child in its full
neighboring-divisor support. If M=2ell+/-1 for an odd prime ell and
the cofactor q of the branch containing M satisfies q+2<ell, then

    v_ell(S(n))=-1,    v_ell(n)=0,    v_ell(c(n))=1.

The entire upper-band coordinate is
`a_ell-a_(2ell-1)-a_(2ell+1)`. The actual branch residues modulo ell
exclude the required prime child, and residues modulo the other
companion exclude a second negative term. Thus exactly the maximal
companion contributes. If M is composite and ell>=7, q is the least
prime divisor of its branch and q^2<=M<(ell-2)^2, making the cofactor
condition automatic. This does not require the other neighbor to be
prime.

In particular, for every prime ell>=7, all four original families

    n=6ell-4, 6ell-2, 6ell+2, 6ell+4

have ell-valuation one and cannot be fixed points. The selected branch
is 3(2ell+/-1); its opposite branch is odd and not divisible by three,
so all its proper children are smaller. This supplies the required
global maximum. At ell=5 the roots 26 and 34 have zero five-coordinate,
so the endpoint restriction is necessary for the uniform assertions.
See `integer_relation_track/ACTUAL_SUPPORT_DESCENT.md` and the separate
`primitive_divisor_track/MAXIMUM_COMPANION_REVIEW.md`. Literal rational
audits check only fifteen declared inputs and seven independent review
inputs, not an expanded scan. These are reviewed written all-parameter
proofs, not an additional Lean module or a descent for every maximum.
The general extension and its independent review are in the same notes;
its additional targeted audits are `audit_root_square_criterion.py` and
`primitive_divisor_track/review_square_maximum.py`.

### A prime-basis sign rule fails inside H2

Let T be the integer homomorphism with T(2)=1 and T(c(p))=0 for odd
primes. The proposed inequalities `T(D(m))<=0` for odd m, strict when
Omega(m)>=3, fail at m=711 (value 5) and m=1455 (value 0). More
decisively, exact actual H2 products give T(S(26))=-2 and
T(S(18230))=8. At 18230 the other neighbor 18229 is prime and
18231=3*59*103. These opposite signs were independently reconstructed
with literal rational arithmetic and all 169 required prime-basis
constraints. Also T(S(10))=0 although S(10)=3/2. See
`prime_basis_divisor_track/README.md` and
`six_step_track/PRIME_BASIS_REVIEW.md`. The computation used one
declared prefix through 2001 plus six previously saved H2 roots; it
did not expand the original-conjecture scan.

### A general closure theorem and a guarded inheritance result

For prime ell and positive M with `M == +/-1 (mod ell)` and
`M<ell^2`, no multiple of ell occurs in the canonical dependency
closure of any proper divisor of M. Hence every such c(d) has zero
ell-valuation, and `v_ell(D(M))=0`. The proof writes a path as
`d=Qt+B`, `|B|<=Q-1`, and M=kd. A multiple-ell endpoint would force
`kQ<=ell` and `|kB|<=ell-2`; its congruence would require kB=+/-1,
contradicting k>=2.

Consequently, for odd primes q,ell and j>=1,

    ell divides q^j-1 or q^j+1,    q^j+1<=ell^2
      implies v_ell(D(q^(j+1)))<0.

The top negative large-prime coordinate survives because
`D(q^(j+1))=c(q^j)D(q^j)`. No condition ell>q^(j-1) is needed.
When the other original neighbor is prime, this excludes the
corresponding original root. The selected neighbor of q^j must be a
composite multiple of ell; the odd-prime formulation ensures it, while
the arbitrary-M version retains it explicitly. The written proof and
independent review are in `primitive_divisor_track/README.md` and
`six_step_track/PRIMITIVE_REVIEW.md`.

Primitive multiplicative order alone does not give this protection.
Although ord_7(17)=6, the 7-coordinates of c(17),c(17^2),c(17^3)
are all zero; the last term's two divisor products have coordinates
7 and -7. Also 11 first divides 3^i+/-1 at i=5, but already
v_11(c(81))=-1. Independent literal fractions check both failures.
The new size criterion is not universal either: all prime factors
of both 47^3-1=2*23*37*61 and 47^3+1=2^4*3^2*7*103 have square
below 47^3+1. No original c-value at that parameter is claimed.

### Exact source reduction and the limits of fixed invariants

Set `R(m)=c(m)D(m)/m`, let ell(m) be p at prime powers p^a and 1
otherwise, and put rho(m)=m/ell(m). Möbius inversion gives the exact
triangular recursion

    D(m)=rho(m) product_(1<d<m, d|m) R(d)^(-mu(m/d)).

It yields an exact actual-root correction to
`G(n)=rho(n-1)rho(n+1)`, a charge polynomial divisible by Phi_6, and
the forced six-step transfer

    D(n+6)/D(n)=R(n+1)R(n+2)/(R(n+4)R(n+5)).

The full forcing remains. The actual even-root corrections
`C(n)=S(n)/G(n)` generate all positive rationals as a multiplicative
group: odd X(m)=D(m)/rho(m) are generated recursively by those C,
and X(6p-3) has p-coordinate -1 and no prime above p. Thus no
nontrivial fixed homomorphism can annihilate all actual even-root
corrections. This is not an all-H2 generation theorem; five exact
H2 corrections only show that subgroup contains 2,3,5,7,13.

The natural norm shortcut fails in H2. S(74)=5625/851968 is an
explicit norm from Q(sqrt(-3)); more sharply G(606)=605 is not a
norm, while S(606)=76704199/10915931848637310566400 is an explicit
norm. The actual correction has 5-valuation -3, erasing the source
norm class. Independent canonical Fractions verify both examples
and their rational norm witnesses. See `six_step_track/README.md`
and `primitive_divisor_track/SIX_STEP_REVIEW.md`.

## Exact computational evidence

- Consecutive verification through 100,000,000 using valuations at 2 and 3.
- A deterministic squareclass homomorphism excludes squares for every
  non-twin denominator product through 10,000,000.
- All 97 selected large smooth/Pell inputs are excluded. The largest is
  202,605,639,573,839,043; this is not an interval verification to that bound.
- All 160 processed prime-power-neighbor cases are excluded; 46 generated
  cases remain unprocessed. Multiple original or large-prime coordinates
  can cancel before a later prime supplies a witness.
- A focused sector test through 100,000,000 found 11 antiparallel odd/even
  sector pairs, all in H1. Thus the proposed H2-only separation survived
  this finite falsification attempt; it remains unproved.
- The stronger fixed determinant-sign route fails in every residue class
  modulo 6, including H2 index 59,562 in the balanced class. Its exact
  rational recurrence was checked independently. This is a counterexample
  to that proposed lemma, not to the original conjecture.
- A capped triple-Hilbert falsification test through 1,000,000 left 120
  local-filter candidates; full squareclass checks rejected all of them.
  An independent audit checked all saved survivors and the local formulas
  without extending the bound. This does not prove the proposed arithmetic
  obstruction.

These computations are independently cross-checked as described in their
notes. They are not Lean certificates for the full finite ranges and do
not establish the unrestricted conjecture.

## Precise remaining gap

If a non-twin equality existed, every prime factor of each composite
neighbor would have square less than n+1. The checked kernel and global
formula reduce the question to nonvanishing of at least one prime
coordinate of the full noncentral coefficient sum. They do not prove that
such a coordinate always exists.

Useful invariants must use the special pair of neighboring divisor sets.
Generic multiplicative independence is false, even for some divisor-closed
sets. Fixed positivity functionals, largest reachable-prime rules, and
unrestricted sign or dominance rules are false on saved exact examples.
Separate 2- and 3-coordinate cancellations occur, and their odd/even sector
vectors can be antiparallel with ratios on both sides of -1. Unrestricted
joint 2/3 nonvanishing is now refuted at n=323755688688; only its H2
restriction remains a candidate. Treat that restriction, nonsquareness
of the full product, and nontriviality of every composite D(m) as
unproved stronger claims.

Further work should seek an actual global obstruction, a descent preserving
the neighboring-divisor structure, or a verified counterexample. Repeating
finite scans or promoting a convenient stronger conjecture to a lemma does
not close the gap.

The latest failed-route analyses are in
`odd_sector_track/h2_separation_attempt.md`,
`independent-track/balanced_h2_falsification.md`,
`independent-track/dyadic_elimination.md`, and `fresh_arithmetic_attempt.md`.
The arithmetic note shows explicitly that cofactor-source norm obstructions
can disappear after descendant corrections. No transfer identity from
child obstructions to root obstructions has been established in the
unrestricted setting. The new divisor-closure and maximum-child results
give guarded transfers but do not cover every H2 root. A primary-source
follow-up in `independent-track/literature_followup.md` found no applicable
published theorem or complete upstream proof among the sources checked.

The later reviewed developments are documented in
`kernel_polynomial_track/WEIGHTED_KERNEL.md`, its `INDEPENDENT_REVIEW.md`,
`coefficient_bridge.md`, `FAMILY20_INDEPENDENT_REVIEW.md`, and
`affine_descent_track/README.md`. Their independent finite checks support
the written deductions but do not replace the general proofs.

The new endpoint theorem still allows cancellation across different
coefficients: at n=14,p=3 the two extremal terms C(5,-1)=-1 and C(6,-4)=1
cancel. Positivity of whole polynomials, outer coefficients, or parity
sums must not be substituted for the missing joint noncancellation proof.

The cofactor and near-square reductions likewise leave an explicit
cancellation problem. The special paired divisor structure still must
control a coordinate outside the primes of one neighbor when all of
that neighbor's own coordinates vanish. A sign requirement on the 2-
and 3-coordinates cannot supply that control, even in H2.

The new maximum-child theorem adds a necessary restriction on a
hypothetical **even** non-twin fixed point: no odd prime dividing
either M-1 or M+1, for its largest actual child M, can have square
at least n+1. It does not show that this restriction is impossible;
the H2 factorization at 311468 explicitly satisfies it. A useful next
step would control the remaining small-cofactor contributions when
the residue/cofactor support lemma no longer kills them, or combine
the complete integer-relation conditions with the actual divisor pair.
Neither arbitrary support independence nor a fixed scalar residual
sign can supply that step, as the new exact failures show.

The next priority is an unrestricted obstruction or a descent preserving
the actual neighboring-divisor structure. The two large formal
certificates validate the method; further sample certification should
not displace work on that universal gap. All nine delivered proof modules
are checked. New or unfinished files in a later workspace are not checked
merely because they import them.
The historical prime-square draft remains unchanged as unverified text in
`unverified_prime_square_draft/`. This continuation repaired its actual
elaboration errors and separately delivered the checked eighth module,
`PrimeSquareValuation.lean`. The old draft itself is not retroactively
certified. Intermediate failed checks, an empty serialized artifact during
a resolved disk-full event, and interrupted prerequisite rebuild attempts
are distinguished from the final successful script run in the build notes.
