# What remains after the cofactor cancellation classification

Date: 1 December 2026. **A277439 remains unsolved.** This note records a
targeted attempt to turn the exact cofactor reduction into a joint
own-prime obstruction. The proposed unrestricted obstruction is false.

## 1. Why the mixed square family was selected

The reviewed classification in `PM_ONE_CLASSIFICATION_REVIEW.md` proves
that, within the subcase of distinct odd primes q<p with q²=ap±1,

    v_p(D(pq²))=0
    iff q²=ap−1 and a=2ℓ for an odd prime ℓ.

This is an exact conditional theorem, not a classification of every
possible cancellation. The first fixed coefficient is a=10, or
q²=10p−1. It is the exceptional family isolated by the reconstructed
ten-band argument. Its four proper divisors greater than one are
q, p, q², and pq. Their p-valuations are exactly

    0, 1, −2, 1,

so the p-coordinate cancels. A natural next question was whether the
other own prime q must then supply a nonzero coordinate.

The new support lemma at divisors of q²+1 gives e_q(p)=0, since
10p=q²+1. The already reviewed prime-square formula gives
e_q(q²)=2+J(q+1). Consequently the other own coordinate is exactly

    v_q(D(pq²)) = 3 + J(q+1) + e_q(pq).

The final term has no established sign. In particular, adding the
positive source contributions is not a noncancellation proof.

## 2. Two failed stronger claims

At (p,q)=(1613,127), the own coordinates are (0,−1). Thus the second
coordinate need not be positive.

At (p,q)=(2657,163), both own coordinates vanish. Here

    m=pq²=70,593,833,
    v_p(D(m))=v_q(D(m))=0,
    v_2(D(m))=−3757,   v_3(D(m))=−1707.

Both vanishing own coordinates and the nonzero external coordinates have
been independently computed from literal rational arithmetic and a
separate scalar recurrence. The exact reduced fraction is saved in
`coupled_failures_independent_audit.json`; its numerator and denominator
have 2542 and 8554 bits. Thus D(m) is not one. This decisively refutes
the proposed one-neighbor claim that one of the primes dividing pq²
must always survive.

These are not original-conjecture counterexamples. At this m, both
m−2 and m+2 are composite. An original root m±1 also includes the
other neighboring divisor product. Its coordinates cannot be omitted.

## 3. Scope of the targeted parameter check

`exceptional_coupling_probe.py` checks only prime pairs satisfying
q²=10p−1 and q<p, with 17≤q≤10,000. It uses exact integer kernel
coefficients, the unrestricted global alias formula, and trial-division
primality tests. The default experiment contains 163 eligible pairs.
It is not a consecutive scan of the original conjecture.

There are six simultaneous own-coordinate zeros in this fixed dataset:

| p | q | m=pq² | A factor of m+2 |
| ---: | ---: | ---: | ---: |
| 2657 | 163 | 70593833 | 5 |
| 34457 | 587 | 11872814033 | 5 |
| 341141 | 1847 | 1163771477669 | 11 |
| 373649 | 1933 | 1396135378361 | 11 |
| 3847721 | 6203 | 148049565090689 | 11 |
| 8691833 | 9323 | 755479600307057 | 1489 |

The opposite lower neighbor is always composite in this algebraic family:

    m−2 = p(10p−1)−2 = (2p−1)(5p+2).

For the six saved zeros, m+2 is composite as well, as the displayed
nontrivial factors certify. This finite observation does **not** prove
that a prime opposite neighbor would prevent cancellation. No universal
coupling statement follows from it.

The independent literal-rational audits cover the two specified critical
examples, not every record of the 163-pair experiment. Full exact alias
records are in `exceptional_coupling_probe_results.json`.

Reproduce from the repository root:

```sh
python research/oeis-2026-12-01/a277439/cofactor_coupling_track/exceptional_coupling_probe.py
python research/oeis-2026-12-01/a277439/cofactor_coupling_track/audit_coupled_failures.py
```

## 4. Consequence for the research route

The cofactor identity is useful because it reduces one neighbor's own
coordinate to at most two kernel aliases when the cofactor is composite.
The explicit ±1 classification then describes this parameter subcase
without a size bound. It does not supply a surviving coordinate when those
aliases cancel the divisor count. Even all primes dividing that neighbor
can disappear together. A proof of the original statement still needs
control of an external prime or a joint argument using both neighboring
divisor sets.
