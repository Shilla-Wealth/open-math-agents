# Independent audit of the binary descent and finite capacity certificate

Date: 1 December 2026. **Accepted within the stated conditional and finite
scope; neither the original conjecture nor binary odd nonintegrality is
proved.** This review concerns ../binary_descent_second_track/README.md
and its frozen capacity_certificate.json.

## 1. Overlap criterion

The identity for the union is correct. If R is the remaining selected
set, B is the proposed completion and Q=product(c(b), b in B intersect R),
then the shared factors are counted twice in the product for R and B.
Consequently

    product(c(d), d in R union B) = K(Z/M)/Q.

Writing Q=a/b in lowest positive terms, a divides K if and only if
K/Q=Kb/a is a positive integer. Since Z/M is a positive integer, this
gives the claimed smaller integral binary product. If the union were
empty, R=B=empty and Q=1; the equality would force 1=K(Z/M)>=2.
Thus the nonemptiness argument is valid.

Allowing B to contain p is essential in the strategy limitation. The
largest admissible overlap is B minus p, because R excludes p. The
remaining factor is 2D(m) if p is absent from B and S(M)=2D(m)c(p) if
p is present. Hence both baseline products must be considered. Taking
R to contain every lower odd index except p simultaneously realizes
that maximal allowed overlap for every B. The note correctly limits
the conclusion to this sufficient deduplication criterion: such a
maximal R need not satisfy the integral-counterexample hypotheses, and
the additional factor Z/M could help in the full criterion.

The M=47 example is consistent: the overlap numerators 13,175,25 do not
divide K=9216. No unproved avoidance assumption has been inserted.

## 2. Exact finite inequality

The forced-zero rule is valid because the seed has zero valuation at
each pruning witness prime, every remaining block is nonpositive there,
and each removed block is strictly negative. Any nonnegative combination
giving an integral product must give those blocks coefficient zero.
The argument remains valid in subsequent rounds.

After the two pruning rounds, the 742 block inequalities have the form

    lambda dot v(B) <= sum_{n in B} mu_n,

with nonnegative integer lambda and mu. Distinctness bounds the total
capacity used by any admitted disjoint block collection by sum(mu)=343.
The fixed seed has weighted valuation -415. Thus every allowed repaired
product has weighted valuation at most -72. Integrality would make
each prime coordinate nonnegative, contradicting nonnegative lambda.
The same calculation excludes the continuous relaxation with index
usage at most one. It does not exclude arbitrary odd-index selections
outside the declared block universe.

## 3. Independent arithmetic check

I inspected and ran the supplied standard-library verifier; it passed.
I then wrote review_binary_capacity.py independently. It imports no
originating code and uses a smallest-prime-factor sieve plus forward
propagation to proper multiples, instead of memoized trial-divisor
recursion. This reconstructs the canonical valuation vectors by a
different computation.

The independent check confirms:

- 758 original blocks, exactly the stated companion pairs and29 singles;
- forced-zero pruning of15 then1 blocks;
- all742 remaining integer inequalities;
- 65 nonnegative prime weights and30 nonnegative index capacities;
- the complete seed vector, weighted value -415, capacity343 and margin72.

The result is saved in binary_capacity_independent_review.json. No search
solver was used in this audit, and the original-conjecture search range
was not extended.

Reproduce from the repository root:

    python research/oeis-2026-12-01/a277439/global_operator_second_track/review_binary_capacity.py
