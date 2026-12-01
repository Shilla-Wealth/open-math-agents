# A277439: products of distinct odd terms

Date: 2026-12-01. **No proof or counterexample to the original conjecture
was obtained in this track.** The sufficient statement below is explicitly
unproved. Numerical mixed-integer solver infeasibility is not being
presented as a universal theorem or as an independently certified exact
finite proof.

## 1. A sufficient reduction covering the entire conjecture

Consider the following stronger assertion:

> **Binary odd nonintegrality.** For every nonempty finite set A of distinct
> odd integers at least 3, the positive rational product
>
>     product_{d in A} c(d)
>
> is not an integer.

If this assertion were proved, it would settle the full original target,
not just the even-index case.

**Odd n>2.** Apply it to the singleton A={n}. Then c(n) is nonintegral and
therefore cannot equal the integer n. Such n cannot have two prime
neighbors anyway.

**Even non-twin n>2.** Each direct denominator child is odd and at least 3.
The two neighbors are odd and coprime:

    gcd(n-1,n+1) = gcd(n-1,2) = 1.

Consequently no proper divisor greater than 1 occurs in both branches.
Each branch itself lists each proper divisor once. Their union is thus a
finite set A of distinct odd indices. It is nonempty because at least
one neighbor is composite. The stronger assertion would make

    S(n) = D(n-1)D(n+1) = product_{d in A} c(d)

nonintegral, in particular different from 1. Hence c(n) != n. The
already-established twin-prime direction completes the equivalence.

This is a valid sufficient reduction. It is **not** a proof of binary odd
nonintegrality. Replacing the stated assertion by mere non-unity of every
distinct odd product would directly settle only the even case; the
singleton argument for odd n needs nonintegrality.

## 2. Restrictions that cannot simply be removed

The saved `independent-track/odd_unit_relation.json` is an exact positive
unit relation using only odd-index c-values, with repeated terms and large
integer multiplicities. Thus the coefficient-one restriction is essential
to this proposed sufficient theorem; arbitrary positive odd products can
equal 1.

The previously known divisor-closed distinct unit product contains even
indices. It does not by itself refute an assertion restricted to odd sets.
Conversely, the known positive odd unit relation is not divisor-closed.
These observations leave both the binary odd and the divisor-closed odd
questions open; they establish neither one.

The actual even-index divisor set has extra structure beyond the proposed
binary statement: it is the union of two coprime principal proper-divisor
sets and is closed under taking divisors greater than 1. None of that
extra structure is used in the sufficient reduction above. A counterexample
to binary odd nonintegrality would close this stronger route without
necessarily refuting A277439.

## 3. An exact Boolean capacity constraint in the upper prime band

Here is a reusable restriction on any proposed integral binary product.
Let A be a finite set of odd indices in [3,N]. For every integer k define
x_k=1 if k is in A, and x_k=0 otherwise. In particular, x_k=0 outside
[3,N]. Let p be an odd prime with N<3p. Then

    v_p(product_{k in A} c(k))
      = x_p - x_{2p-1} - x_{2p+1}.

Therefore integrality forces

    x_p >= x_{2p-1} + x_{2p+1}.

For a unit product equality must hold. Since all x_k are binary, an
integral product cannot select both 2p-1 and 2p+1; selecting either forces
the selection of p.

### Proof of the coefficient formula

For any odd k<=N<3p, every denominator child d satisfies

    d <= (k+1)/2 <= 3p/2 < 2p-1.

For any index d<2p-1, the only possible nonzero p-valuation is at d=p,
where it is 1. This follows either from the already proved support theorem
or directly by induction: all proper denominator children of such d are
smaller than p, so have zero p-valuation; and the only positive multiple
of p below 2p-1 is p.

It follows that the denominator of c(k) can contribute at p only through
the child p. At an odd k<3p this happens exactly for k=2p-1 or k=2p+1.
The source v_p(k) is 1 exactly at k=p, since the next odd multiple 3p is
outside the range. This proves the formula, including all endpoint
conventions.

This is a genuine binary restriction, stronger than mere nonnegative
real-coefficient feasibility. It does not yield a global descent by
itself. A maximal selected index can be a smooth composite with no such
large-prime pattern, and lower prime bands have additional positive and
negative contributions. No argument was obtained forcing the upper-band
constraints eventually to contradict every nonempty selection.

## 4. Exact-vector MILP formulation

The code `odd_unit_milp.py` computes every needed c-value as an integer
prime-exponent vector from the defining recurrence. For odd indices k
through the chosen prefix, it forms the integer matrix

    M[p,k] = v_p(c(k)).

The binary integer-product candidate is

    M x >= 0,    x_k in {0,1},    sum x_k >= 1.

For a unit-product candidate, M x=0 replaces the inequalities. The program
also supports optional divisor-closure constraints and a bounded-integer
coefficient experiment. Every candidate returned by the numerical solver
is rounded to integers and then checked by exact integer prime-exponent
summation, coefficient bounds, and any requested divisor-closure
conditions. No candidate was found in the runs below.

An exact preliminary pruning is used for equality instances: if a prime
row has only strictly positive or only strictly negative nonzero entries
among active columns, every such column must have coefficient zero in a
nonnegative unit relation. This rule is iterated. For integrality only the
all-negative case permits that pruning.

### Capped solver outcomes

| Prefix bound | Candidate | Coefficient bound | Outcome |
|---:|---|---:|---|
| 2,001 | Nonempty integral product | 1 | HiGHS reports infeasible |
| 2,001 | Unit product | 1 | HiGHS reports infeasible |
| 5,001 | Unit product, sparse objective | 1 | 45-second limit; no incumbent |
| 5,001 | Unit product, dense objective | 1 | 45-second limit; no incumbent |
| 5,001 | Nonempty integral product, feasibility objective | 1 | 45-second limit; no incumbent |
| 2,001 | Unit product, feasibility objective | 2 | 45-second limit; no incumbent |

The time-limited runs are unresolved finite instances, **not** infeasibility
results. The coefficient-two experiment did not produce a certificate.
No subsequent range extension was made.

Results are saved as `odd_binary_2001.json`, `odd_integral_2001.json`,
`odd_binary_5001.json`, `odd_binary_5001_dense.json`,
`odd_integral_5001.json`, and `odd_bounded2_2001.json`.

## 5. What the finite presolve core does and does not reveal

For the integer-product instance through 2,001, the original model has
1,000 odd-index binary variables and 303 prime rows. HiGHS presolve keeps
**all 1,000 variables** and reduces the rows to 168 prime inequalities
plus the nonempty-set row, with 14,250 nonzeros.

The cutoff is structurally expected. A prime p>(N+1)/2 cannot occur
negatively in c(k) for k<=N: no denominator child reaches p. Its source
contribution, if present, is nonnegative. Such an integrality row is
therefore redundant. The strict cutoff matters: when N=2p-1 the term
c(N) can have a negative p-valuation. For N=2,001 the retained prime rows
are precisely the 168 primes at most 997, since 1001 is composite.

The reported infeasibility was **not** an immediate small presolve
contradiction. The saved diagnostic run used 27 branch-and-bound nodes,
933 generated cuts, and 33,128 LP iterations. No single uniform parity or
rounding identity was extracted from these numerical cuts. The log is
`odd_integral_2001_solver.log`.

Thus this finite experiment exposes a meaningful bounded-coefficient
problem but does not yet suggest a verified universal proof mechanism.

## 6. Relation to localization outside the primes dividing n

For the original stronger nonintegrality target, a useful sufficient
condition is the existence of a prime p not dividing n with

    v_p(c(n)) < 0.

All direct denominator indices d are coprime to n. Their ordinary source
product A(n) is therefore also coprime to n. Nevertheless descendant
factors can cancel those sources and introduce new primes, so source
coprimality is not an integrality proof.

The previous arithmetic pass already gives a concrete warning against
using a root-dependent total size in place of individual coordinates:
at n=56, the part of S(56) supported outside the primes dividing 56 is
209/405<1. A coordinatewise survival theorem is needed. None was obtained
here, and the observed external-denominator property was not assumed.

## Current endpoint

Binary odd nonintegrality is a genuinely different sufficient route to
the whole original conjecture. The coefficient-one restriction produces
the exact upper-band capacity rule, and finite solver outcomes do not
currently falsify it. But neither a proof of the stronger binary theorem
nor an exact integral-product witness was found. The original theorem
remains open.
