# Independent review of the squareclass operator and source observations

1 December 2026. Reviewed sections 1, 3, and 4 of
`../squareclass_global_track/README.md`. These deductions are accepted.
The actual H2 three-source-span assertion remains unproved and is not
accepted as a theorem by this review.

## Frobenius identity

On squareclass-valued sequences with f(1)=0, the divisor operator is
P=sum_(q>=2)T_q, where T_q f(m)=f(m/q) if q|m. The unwanted terminal
index1 is harmless precisely because its value is zero. The operators
commute and T_a T_b=T_(ab). All sums involved in any fixed coefficient
are finite, so characteristic-two squaring gives

    P^(2^r)f(m)=sum_(q>=2, q^(2^r)|m)f(m/q^(2^r)).

Each T_q preserves the f(1)=0 subspace, so iteration introduces no
boundary term. The reviewer requested an explicit zero extension at
index0 when the neighbor operator L is used at index1; the author has
added that guard.

The noncommutation witness is correct: for f supported at3,
(PLf)(6)=1 while (LPf)(6)=0. Thus the Frobenius identity cannot be
substituted for an iterate of PL in the canonical recurrence.

## Divisor closure does not force nonsquareness

The set {3,5,7,15} contains every proper divisor greater than one of
each of its members. Independent literal canonical fractions give

    c(3)c(5)c(7)c(15)=225/1024=(15/32)^2.

This refutes nonsquareness for arbitrary odd divisor-closed sets.
The product is not a unit. The set is also not a full actual support:
an even root with maximum child15 would have owning neighbor45 and
would necessarily include its child9. An odd root cannot have this
entirely odd nonempty support. The author's scope qualification is sound.

## Top source squares in the twin-square family

For twin primes L-2,L with L>=5, the identities

    n+1=L(2L-3)^2,       n-1=(L-2)(2L-1)^2

give the already established even H2 construction. For m=r*a^2 with
r prime and gcd(r,a)=1, m is nonsquare and tau(m)=2*tau(a^2). Since
tau(a^2) is odd, the ordinary proper-divisor product
m^(tau(m)/2-1) is a square. The upper branch is coprime as required
because L>3 and gcd(L,2L-3)=gcd(L,3). On the lower branch the only
exception is L=5, where m=3^5 and its proper-divisor product is3^10,
again a square. The displayed all-parameter source-square assertion
is therefore valid.

This addresses only the top ordinary source products. It does not
eliminate the descendant contribution to [S(n)]. In the saved L=5
case, the two ordinary source products are59049 and60025, while the
full [S(244)] has prime support {2,3,11,13,17,41}. The three root source
classes are {3},{61},{5}. Those fixed values were independently
reproduced; no claim for all parameters follows from this example.

## Reproduction

Run `review_squareclass_identities.py` in this directory. It imports
none of the originating squareclass checker and uses this track's
separate literal rational recurrence and full valuation vectors. Its
saved output is `squareclass_identities_review_checks.json`. It checks
only the already stated set, noncommutation witness, and L=5 example.
No parameter range or conjecture scan is expanded.
