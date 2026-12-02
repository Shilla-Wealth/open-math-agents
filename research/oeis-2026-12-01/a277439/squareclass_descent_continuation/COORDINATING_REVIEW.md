# Independent coordinating review

2 December 2026. This review accepts the written source compression,
commutator obstruction, and exact rational lift in `README.md`, subject
to their stated scope. It does not certify a proof of A277439 or a
unit-dependent descent. The reviewer is a separate coordinating agent;
no external peer review or new Lean check is claimed.

## Source compression

The exponent of p in the product of all divisors of n is
`e_p*(e_p+1)/2 * product_(q!=p)(e_q+1)`. Reducing modulo two gives all
three stated cases: a square contributes its square-root class; exactly
one odd exponent contributes its prime precisely when that exponent is
1 modulo 4; two or more odd exponents kill every coordinate. In
particular, the extra restriction on a prime-times-square source is
necessary and is retained.

Left multiplication by `I+P` must keep operator order. Expanding
`(I+P)(I+LP)` gives `I+P+LP+PLP`, exactly as written. Each summand of
`Q=P+LP+PLP` strictly lowers the input index; its repeated substitution
is locally finite. This argument does not commute P past L.

## The prime-square commutator theorem

At `n=p^2+1`, the sole proper child p of the lower neighbor gives
one in the p-coordinate of LP applied to the ordinary source. The
upper neighbor is prime to p. For the PL contribution, all proper
divisors d satisfy `2<=d< p^2-1`, and p is odd, so the valuation of
`d^2-1` at p is at most one. Pairing d with `n/d` preserves whether
that valuation is zero or one. The involution has no fixed point,
since p^2+1 is nonsquare. Thus PL has even total p-valuation.

Every root source has zero p-coordinate, including `[p^2]`. The
commutator is therefore separated from their full span. Both p=3
and p=5 satisfy the asserted H2 boundary examples. This proves the
failure of the proposed quotient-commutation premise, while leaving
the actual denominator squareclass assertion undecided.

## Explicit correction and loss of actual support

The proper-divisor Frobenius identity gives
`P^2 a(m)=(tau(r(m))-1)[m]`, because each surviving source m/q^2
has the same squareclass as m. Combining this with the ordinary
product-of-divisors formula yields the displayed formulas for Ph,
including the square case where `[m]=0` and `[sqrt(m)]` survives.
The nonsquare-neighbor quotient claim follows without discarding an
uncontrolled source term.

The obstruction at n=28 is sufficient to disprove an unconditional
actual-support descent. Its transformed set contains an even index,
so cannot belong to an even root. For an odd root t>=5, the largest
surviving child is `(t+1)/2`; it cannot occur in both branches. A
maximum of 5 forces t=9, whose parity support is `{4,5}`. The t=3
boundary is also excluded. Thus `{3,4,5}` is not the actual parity
support of any root. The n=26 example independently shows that an
actual smaller support can lose H2 and retain a nontrivial correction.
Neither example is a unit, and neither is being used to rule out a
different descent that depends on a unit hypothesis.

## Exact rational lift

Multiply the canonical equality for k and for every proper divisor
of k. The factors on the left are c(k), the proper divisor factors
P, the children of k (LP), and the children of each proper divisor
(PLP). The right side is the product of all divisors of k. Thus
the rational lift keeps nonnegative integer multiplicities with
the claimed identity `S(n)*K_n=J_n`.

Summing the exponent formula for a divisor product over all divisors
of a branch, then subtracting the full branch, gives precisely the
binomial-coefficient formula for J_n. Excluding the divisor 1 changes
nothing. No prime outside the original neighbors enters J_n.

The general maximum index in K_n is at most `floor((n+3)/4)`, since
both levels of canonical children lower their input to at most half
plus one half. This reduction is useful, but the resulting weights
are not an original pair of divisor lists. The note correctly leaves
`K_n=J_n` as an explicit necessary unit equality, not a completed
descent or a contradiction.

The coordinating rerun of `verify_compression.py` passed all declared
checks. The general results above rest on the written arguments;
the 28 reused hard roots and fixed small examples are audits only.
