# Overlap in the binary descent and an exact finite capacity obstruction

Date: 1 December 2026. **A277439 and binary odd nonintegrality remain
unproved.** This pass strengthens the conditional descent's overlap
criterion, proves a limitation on selection-independent completions, and
gives an exact certificate rejecting one bounded repair construction.
It does not extend an original-conjecture interval scan.

## 1. A valid descent with some overlap

Use the notation of `../odd_binary_theory_track/README.md`. Suppose a
nonempty finite binary set A of odd indices gives an integer

    Z = product_{a in A} c(a),

and has the smallest possible maximum M among such sets. Suppose M is
prime and M=2p±1 for an odd prime p. The already proved upper-band rule
forces p into A. Put R=A\{p,M}, and let m be the even neighbor of M
other than 2p. Thus m=2p+2 when M=2p+1, and m=2p−2 when M=2p−1.

The exact companion identity gives

    Z/M = (product_{r in R} c(r)) / (2D(m)).

Moreover Z/M is a positive integer: the M-valuation of Z is exactly one,
because every other selected index and every denominator child is below
the prime M.

Let B be any finite set of distinct odd indices in [3,M), not necessarily
disjoint from R. Assume

    K = 2D(m) product_{b in B} c(b)

is an integer at least two. Write the overlap product in lowest terms as

    Q = product_{b in B intersect R} c(b) = a/b,   gcd(a,b)=1.

**Overlap criterion.** If the positive integer a divides K, then a smaller
nonempty integral binary product exists. Consequently such a completion
contradicts the assumed minimality of A.

Indeed, a|K is equivalent to K/Q being a positive integer, and

    product_{d in R union B} c(d) = (K/Q)(Z/M).

All indices are odd and below M, and a union contains no repetitions.
The union cannot be empty: if it were, then R=B=empty and Q=1, forcing
1=K(Z/M)>=2. This proves the criterion. Disjointness is its special case
Q=1. It is also valid under a weaker separate nonemptiness hypothesis
when K=1, but that variation is not needed here.

The criterion remains conditional. It does not show that an appropriate
B exists for the actual selected R.

## 2. Why a fixed completion cannot automatically remove every overlap

Suppose one chooses B without using R and tries to guarantee the sufficient
condition K/Q is integral for **every** possible R contained in the lower
odd indices other than p. The excluded p matters: p was removed from A,
so R can never contain it, whereas B is allowed to contain p.

Take R to contain B\{p}. For this allowable overlap,

    K/Q = 2D(m)                    if p is not in B,
    K/Q = 2D(m)c(p) = S(M)        if p is in B,

where S(M)=D(M−1)D(M+1).

Therefore a universally overlap-safe fixed completion must already satisfy
one of the integrality conditions behind the elementary deletions of
{p,M} or {M}. In particular, if both 2D(m) and S(M) are nonintegral,
**no fixed B can make this sufficient deduplication criterion work for all
possible R**. Nor can a family of fixed completions cover all R by this
criterion: take R to contain every lower odd index other than p, which
realizes the maximal allowable overlap for every B at once.

This is a limitation on a proposed proof strategy, not an actual integral
counterexample. That maximal R need not satisfy the original integrality
hypothesis. A successful descent may use the prime-coordinate information
of the actual R, or the additional factors in Z/M. The full necessary and
sufficient condition is integrality of K(Z/M)/Q; replacing it by K/Q is
only a convenient sufficient condition.

At the previously reviewed example M=47,p=23,m=48, the completion
B={13,25} has K=9216. Every nonempty possible overlap with this B has
reduced numerator 13, 175, or 25, for overlaps {13}, {25}, or {13,25},
respectively. None divides K. The new criterion therefore does not silently
solve that known obstruction. The individual values are c(13)=13/42 and
c(25)=175/19968; their product is25/9216.

## 3. A specific repair construction now excluded exactly

The companion block

    A0={83,165},
    c(83)c(165)=2*3^12*5^2*7/(13*41^2)

has positive 2- and 3-valuations but deficiencies at 13 and 41. Earlier
work tested single repair blocks. This pass considers **arbitrary
collections** from a precisely declared pool, retaining distinctness.

The allowed added blocks are:

- Every pair {p,2p−1} or {p,2p+1}, with p an odd prime and both indices
  at most 5001, excluding pairs that meet A0.
- Singleton blocks for the 29 indices other than 83 and 165 in the saved
  31-term positive odd unit relation. Their exact list is in
  `capacity_certificate.json`.

Added blocks must be pairwise disjoint and avoid A0. They may be selected
in any number. The pool contains 758 blocks. This is a restriction on
possible repairs; it is **not** the set of all odd indices through 5001.
The bound stays within the already unresolved 5001 prefix.

**Exact finite theorem.** No such collection repairs A0 to an integral
product.

### Certificate proof

Write v(B) for the complete prime-valuation vector of a block B. First,
an all-negative prime row with zero contribution from A0 forces all its
incident blocks to be absent in an integral product. Exact iteration
eliminates 15 blocks in the first round and one in the second. Every
prime witness and coefficient is saved by the verifier. There are 742
blocks left.

The certificate gives nonnegative integer weights lambda_p at 65 primes
and nonnegative integer index capacities mu_n at 30 odd indices. For
every remaining allowed block B, exact integer arithmetic verifies

    sum_p lambda_p v_p(product_{b in B} c(b)) <= sum_{n in B} mu_n.

The weighted value of the fixed seed is exactly −415. Only its six prime
coordinates matter here:

    12*1 + 8*12 + 8*2 + 5*1 − 66*1 − 239*2 = −415.

The total index capacity is exactly 343. If J is any pairwise disjoint
collection of allowed blocks, then each index uses its capacity at most
once, so

    sum_p lambda_p v_p(product_{a in A0 union union(J)} c(a))
       <= −415 + sum_n mu_n = −72 < 0.

Since every lambda_p is nonnegative, an integral positive rational could
not have this weighted valuation. This proves the finite theorem. In
fact it also rules out the corresponding continuous relaxation with
nonnegative block weights and index usage at most one.

The numerical optimizer was used only to discover weights. The proof is
the displayed strict integer inequality and its independently recomputed
block inequalities, not a numerical infeasibility status.

## 4. Verification and reproduction

From the repository root:

```sh
python research/oeis-2026-12-01/a277439/binary_descent_second_track/verify_capacity_certificate.py
```

This verifier uses the Python standard library only. It imports no search
sieve or previous valuation implementation. It constructs every required
canonical valuation by memoized trial-divisor recursion, verifies the
seed separately using literal `Fraction`, reconstructs the complete block
pool, checks the forced-zero rounds, and checks all 742 integer bounds.
The exact output is `capacity_certificate_check.json`.

Optional regeneration of proposed weights uses SciPy:

```sh
python research/oeis-2026-12-01/a277439/binary_descent_second_track/discover_capacity_certificate.py
```

It solves one fixed dual LP, rounds the weights to integers, repairs any
rounding violations by increasing capacities, and invokes the exact
verifier. It writes `capacity_candidate.json`, leaving the frozen reviewed
certificate unchanged. Different numerical versions may find different
valid weights; validity still requires the exact check.

The same fixed-seed problem with all other odd indices through 5001
allowed individually was also given one 45-second numerical MILP run.
It reached the time limit with no incumbent. That unrestricted finite
instance remains unresolved; no infeasibility theorem follows from this
solver observation. A capacity-two variation of the restricted block
model returned numerical infeasibility, but no separate exact certificate
for that variation is claimed.

Both numerical observations are recorded in `solver_observations.json`.
Their declared models can be rerun with `repair_attempts.py --mode raw
--bound 1 --seconds 45` and `repair_attempts.py --mode restricted --bound 2
--seconds 45`. Runtime-dependent solver behavior may differ. These optional
commands are not needed to verify the exact certificate.

## 5. What does not extend automatically

There is an exact obstruction to extending this approach to the full
unseeded linear relaxation. The saved positive odd unit relation in
`../independent-track/odd_unit_relation.json` has 31 positive integer
coefficients a_d at odd indices through 723, with
sum_d a_d v_p(c(d))=0 for every prime p. Put M=max_d a_d and set
x_d=a_d/M on its support and zero elsewhere. Then

    0 <= x_d <= 1,   sum_d x_d >= 1,
    sum_d x_d v_p(c(d)) = 0 for every prime p.

Thus the **full box-plus-valuation LP relaxation is already feasible
through 723**, even with the usual nonemptiness constraint. It remains
feasible in every larger ambient prefix by zero extension. Here
M=8906678027, attained uniquely at d=99, so x_99=1: the single-seed
relaxation with that index forced in is also feasible. Consequently no
linear infeasibility certificate using only these box, nonemptiness and
prime-valuation constraints can exclude every nonempty binary odd set.
A successful unrestricted argument needs further information that
actually uses the integer coefficients, or another constraint. This
does not rule out certificates for selected seeds or restricted block
families, including the exact certificate above.

`fractional_unit_audit.py` recomputes all 31 canonical valuation columns
using the existing trial-divisor checker, verifies the integer unit
relation, and checks the scaled rational point exactly. Its output is
`fractional_unit_audit.json`; it performs no search or numerical solve.
The fractional point is not binary and supplies no counterexample to
the binary assertion or to A277439.

The prime and capacity weights are tied to the declared finite block
universe. A new block may violate one of their inequalities, and adding
new indices also adds available capacity. The certificate is therefore
not a uniform obstruction for all companion blocks or all binary odd
sets. Inspection of its nonzero weights did not yield a valid symbolic
extension; no such extension is assumed.

The symbolic overlap result requires selection-dependent information
when both elementary baseline products are nonintegral. The exact
capacity obstruction rules out a substantial bounded repair mechanism,
but it does not supply that information at arbitrary maxima. The original
global cancellation gap remains open.

The coordinating reviewer independently checked the scaling argument and
recomputed the same 31 columns using SPF source factorization and forward
canonical divisor propagation, rather than the trial-divisor recursion.
All 30 prime sums vanish and the exact fractional point agrees; see
`independent_fractional_audit.py` and `independent_fractional_audit.json`.

## 6. Subsequent floor-carry construction: a uniform obstruction

[CARRY_CONSTRUCTION.md](CARRY_CONSTRUCTION.md) considers
F_odd(N)=product_(odd d>=3) c(d)^floor(N/d). The ratio
F_odd(2N)/F_odd(N)^2 is automatically binary, but is proved nonintegral
for **every N>=2**. A prime 2N/3<p<=N has coordinate -2 when p<N and
-1 when p=N. Nagura's published prime-interval theorem guarantees such
a prime for N>=12; the remaining cases are checked exactly. This is a
uniform rejection of the proposed symmetric construction, not a proof of
the unrestricted binary theorem. The note also gives a sufficient
asymmetric parameter range and verifies the two predeclared inputs
N=284,22575 using exact scalar recurrence arithmetic.
