# A277439: second arithmetic and reciprocity attempt

Date: 2026-12-01. **The original conjecture remains unsolved.**

This pass develops exact local-field coordinates and a cofactor-pairing
identity, then identifies the obstruction to turning either into a descent.
It obtains no all-index nonvanishing theorem and no counterexample to
A277439. The bounded falsification attempt described below stops at one
million, as agreed with the coordinating agent.

## 1. Exact finite-local squareclass recurrence

For an odd prime ell, write x=ell^alpha u with u an ell-adic unit and put

    L_ell(x) = (alpha mod 2, chi_ell(u)) in F_2^2,

where (-1)^chi_ell(u) is the Legendre symbol. At 2, write x=2^alpha u
with u odd and put

    L_2(x) = (alpha mod 2, epsilon(u), omega(u)) in F_2^3,
    epsilon(u) = (u-1)/2 mod 2,
    omega(u)   = (u^2-1)/8 mod 2.

Every L_ell is a multiplicative-to-additive homomorphism. Negative
exponents cause no problem, since inverse and direct classes agree in
these F_2-vector spaces. Therefore the canonical recurrence gives exactly

    L_ell(c(n)) = L_ell(n)
                 + sum_{d | n-1, 1<d<n-1} L_ell(c(d))
                 + sum_{d | n+1, 1<d<n+1} L_ell(c(d)).

Both branches retain multiplicity. The same sums, without L_ell(n), give
L_ell(S(n)), where S(n)=D(n-1)D(n+1).

The Hilbert symbol is then a fixed bilinear expression in these coordinates.
Writing h_ell(x,y)=0 for a split symbol and 1 for a nonsplit symbol, at an
odd ell it is

    h_ell(x,y) = alpha beta (ell-1)/2
                + beta chi_ell(u) + alpha chi_ell(v) mod 2.

At 2 it is

    h_2(x,y) = epsilon(u) epsilon(v)
               + alpha omega(v) + beta omega(u) mod 2.

These standard formulas, their bilinearity, the norm interpretation, and
Hilbert reciprocity are given in Andrew V. Sutherland's MIT 18.782 Lecture
10, Theorems 10.7, 10.9, 10.11 and Lemma 10.2:

- https://math.mit.edu/classes/18.782/2023sp/LectureNotes10.pdf
- The IAS exercise sheet independently states the same formulas and the
  tame-symbol refinement: https://www.ias.edu/sites/default/files/Exercises7_0.pdf

The recurrence is an exact computational reduction. It is not a positivity
or nonvanishing statement: nonzero local classes and their symbols can
cancel under the displayed additions.

## 2. What pairing complementary proper divisors proves

Define the ordinary integer source product

    P(m) = product_{d | m, 1<d<m} d,
    A(n) = P(n-1) P(n+1).

Substituting c(d)=d/S(d) into the definition of S(n) gives the exact identity

    S(n) = A(n) / product_{d in A_n} S(d),

where A_n is the multiset of proper divisors from both neighboring branches.
Thus, for any fixed nonzero rational b and any place ell,

    h_ell(S(n),b) = h_ell(A(n),b)
                   + sum_{d in A_n} h_ell(S(d),b).

Pairing d with m/d evaluates P(m): if m is not a square,

    P(m) = m^(tau(m)/2-1),

and if m is a square,

    P(m) = m^((tau(m)-3)/2) sqrt(m).

In particular, its rational squareclass is [m] or 0 according to the
parity of tau(m)/2-1 in the nonsquare case, and [sqrt(m)] in the square
case. For a prime m this correctly gives P(m)=1.

This does exploit the full proper-divisor sets, but it does **not** remove
the correction product of S(d)'s. The following exact examples show both
directions in which a source-level norm argument fails.

### A source obstruction can cancel: n=10

Here A(10)=3 and the only denominator child is d=3. Since S(3)=2,

    S(10) = 3/2.

The quaternion (3,10) is nonsplit exactly at 2 and 5. However (3/2,10)
splits everywhere; an explicit global norm certificate is

    3/2 = Norm_{Q(sqrt(10))/Q}(2 + sqrt(10)/2).

Thus the correction S(3) cancels the entire central-argument Hilbert
obstruction. This example is in the remaining H2 regime: the composite
neighbor is 9 and 3^2 < 11. The other argument 11 still detects S(10),
with nonsplit places 3 and 11. There is no counterexample to A277439.

### The source can be a square while descendants supply the obstruction: n=17

The source product is

    A(17) = P(16) P(18) = 64 * 324 = 144^2,

so every Hilbert symbol with A(17) as first argument is split. But

    S(17) = 2592/5,

has squareclass 10, and (S(17),17) is nonsplit at 5 and 17. Thus a proof
cannot infer the relevant symbols from the source product alone.

The missing step is now precise: the identity fixes its second argument
b at the original root, whereas an inductive nonvanishing statement for
a child d concerns d-1,d,d+1. Cofactor pairing does not supply an identity
transferring those child arguments to the three root arguments without
additional, potentially cancelling terms. No valid transfer or descent
was obtained.

## 3. A genuine prime witness need not itself yield a triple-Hilbert witness

The earlier generic example with a=73 and n=3 is not needed for the following
stronger illustration. Take n=293 and a=73. Then

    n-1 = 4*73,     n = 293 prime,     n+1 = 2*3*7^2.

All three symbols (73,292), (73,293), and (73,294) split at every place:

- (73,292) has the same class as (73,73)=(73,-1), which is split everywhere.
- Quadratic reciprocity gives (73/293)=(293/73)=(1/73)=1.
- The factors 2 and 3 are both local norms for the field Q(sqrt(73)); the
  7^2 factor has trivial squareclass. In the explicit symbol formulas,
  73 is 1 modulo 8, 73 is 1 modulo 3, and both 2 and 3 are quadratic
  residues modulo 73.

Yet 73 is an actual valuation witness for this root: the isolated kernel
formula gives v_73(S(293))=-C(4,1)=1. Hence even a prime already known to
have nonzero valuation in the real denominator product need not produce
a Hilbert obstruction when used alone as first argument. The remaining
prime factors of S(293) matter.

This example does not say the actual S(293) has all three symbols split;
it does not. Nor does it refute a possible theorem for the actual full
S(n). It refutes the inference from a single valuation witness to this
particular three-symbol obstruction.

## 4. Passing to tame symbols does not provide a generic rigidity theorem

For odd ell the Hilbert symbol is obtained by applying the quadratic
character to the tame symbol

    T_ell(a,b) = (-1)^(v_ell(a)v_ell(b))
                b^v_ell(a) / a^v_ell(b) mod ell.

It is tempting to retain the full residue instead of only its quadratic
character. Even that upgrade does not imply generic unit rigidity, including
when the exponent vector of a is primitive.

For an explicit certificate take

    n=3,    a=23^11 * 47^23.

This is not 1, is not a square, and its nonzero prime exponents have gcd 1.
Nevertheless T_ell(a,b)=1 for every finite prime ell and each b in {2,3,4}:

- Modulo 23, each of 2,3,4 raised to the 11th power equals 1.
- Modulo 47, each raised to the 23rd power equals 1.
- At ell=3, a is 1 modulo 3 because both bases are -1 and 11+23 is even.
- At ell=2 the residue group has only one nonzero element.
- At every other prime both valuations in the formula are zero.

This is a counterexample only to a generic tame-symbol-plus-primitivity
claim. It is not an A277439 denominator and does not satisfy that root's
dependency support restriction. A proof using tame symbols would still
need a new constraint specific to the actual recurrence.

## 5. A proposed n-dependent size obstruction is false

One possible integrality strategy was to discard every prime dividing n
and prove that the remaining part of S(n) exceeds 1. This would be a
root-dependent assertion, so the previous fixed-functional counterexamples
would not by themselves refute it. It already fails at n=56:

    S(56) = D(55) D(57) = 209/51840
          = 11*19 / (2^7 * 3^4 * 5).

After deleting primes dividing 56, the result is 209/405 < 1. Thus that
particular size argument cannot establish the desired integrality
obstruction. The weaker claim that some positive S-valuation lies at a
prime not dividing n was not proved or used.

## 6. Bounded falsification attempt for the actual triple-Hilbert candidate

The candidate tested was:

> For every non-twin n>2, at least one of (S(n),n-1), (S(n),n), (S(n),n+1)
> is nonsplit at some finite place.

The script `fresh_arithmetic_probe.py` first computes the exact local
squareclass recurrence simultaneously at

    2,3,5,7,11,13,17,19,23,29,31.

These coordinates are only a filter. Every survivor is then recomputed
by memoized proper-divisor recursion using its **entire exact rational
squareclass**, independently of the sieve. All potentially nonsplit
places are tested: 2 and every prime in the squareclasses of S(n) or the
second argument. Other odd places have two units and therefore split.
Both arguments are positive, so the real place also splits. Every full
check additionally verifies the even parity of the nonsplit-place count
required by Hilbert reciprocity, and reconstructs the local sieve mask
from the independently computed full squareclass.

At limit 1,000,000 there are 120 local-filter survivors. None has all
three quaternion algebras split at every place. The complete exact
survivor data are in `fresh_arithmetic_probe_1000000.json`.

Reproduce from the repository root:

    python research/oeis-2026-12-01/a277439/fresh_arithmetic_probe.py \
      --limit 1000000 \
      --output research/oeis-2026-12-01/a277439/fresh_arithmetic_probe_1000000.json

This result does **not** prove the candidate. A growing squareclass support
provides many potential nonsplit places, so continued finite absence is
weak guidance toward a global proof. No larger bound was attempted.

## Conclusion

The exact local recurrence and cofactor-source identity are valid. The
worked examples show that source norm obstructions can disappear, can be
created by descendants, and need not be present in an individual prime
valuation witness. Neither generic Hilbert splitting nor its tame-symbol
upgrade yields unit rigidity. The actual triple-Hilbert candidate survived
the capped falsification attempt, but the required root-to-child identity
or descent remains missing. No completion of A277439 is claimed.
