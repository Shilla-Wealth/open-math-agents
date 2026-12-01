# Checked divisor closure and prime-power inheritance

1 December 2026. **Seven partial canonical theorems are checked in Lean;
the unrestricted A277439 theorem remains unproved.**

## Statements and scope

`DivisorClosure.lean` imports `PrimeSquareValuation`. Every c-value is
the original `OMA.S_oeis_a277439.c` from
`statements/oeis-a277439.lean`. The proper-divisor product includes the
harmless factor c(1)=1 and therefore agrees with the research notation
D(m). No alternative sequence definition is introduced.

The first theorem states, for a prime p>=3,

    m+1=p*h or m=p*h+1,    m+1<=p^2,    k>=2,    k*d=m
      implies v_p(c(d))=0.

It covers the inclusive square boundary. The module then proves
v_p(D(m))=0 and, for m>0, that the valuation of the full divisor
product equals v_p(c(m)). If h>=2, the selected neighboring multiple
is composite, and the full divisor product has strictly negative
p-valuation by the already checked large-prime theorem.

For any prime base q the exact successor identity is

    v_p(D(q^(j+1))) = v_p(c(q^j)) + v_p(D(q^j)).

It is valid even for j=0 because c(1)=1. Consequently

    p>=3 prime, q prime, h>=2,
    q^j+1=p*h or q^j=p*h+1,    q^j+1<=p^2
      implies v_p(D(q^(j+1)))<0.

The base q may be two; the composite-multiple condition h>=2 remains
explicit. It excludes the irrelevant j=0 case automatically. For odd
prime q and j>=1, a neighboring multiple of the odd prime p is even,
so the written divisibility formulation supplies h>=2 automatically.
There is no requirement p>q^(j-1), no primitive-order assumption, and
no claim that every prime power admits such a p.

The final theorem uses the canonical quotient bridge. If n>2 has one
neighbor equal to q^(j+1) under these hypotheses and its other neighbor
is prime, then c(n)!=n. Both orientations are included. The prime
other-neighbor hypothesis must not be dropped: it ensures its D-product
is exactly one and cannot cancel the exhibited coordinate.

## Proof dependencies and independent review

The first proof uses `not_support_child_of_multiple` from the checked
large-prime module in the strict case p*h+1<=p^2. The remaining endpoint
p*h=p^2 forces m=p^2-1 and uses
`valuation_divisor_prime_square_sub_one_zero` from the checked
prime-square module. It therefore neither assumes a fixed sign of a
general kernel nor discards a possible boundary alias.

Finite-product valuation identities then give the D and full-divisor
claims. The prime-power successor formula uses the exact natural-number
proper-divisor finset for a prime power. Strict negativity comes from
`large_prime_negative_of_three_le`, and the final original-root result
uses `prime_neighbor_product_obstruction`.

The all-prime written source-path proof, including p=2, is in
`primitive_divisor_track/README.md`; the formal module retains p>=3.
Its independent mathematical review is
`six_step_track/PRIMITIVE_REVIEW.md`. The separate source-level review
of all seven Lean theorem scopes is
`six_step_track/DIVISOR_CLOSURE_REVIEW.md`. None of the formal results
uses the unproved canonical `main`, an invented axiom, or `sorry`.

## Pinned verification

The environment is Lean 4.33.1, Mathlib
`0df444a360eaa60ab8c11dca51a86af692955474`, and Formal Conjectures
`9097e2f90e66d2f6244209cb1c07f7120d17ec53`, as in the main research
README. The checked source SHA256 is

    f6b66a5a6ee78bd762698911ed719c71d684d4bea7c377f65589f6555a252192

With the identical eight checked prerequisite modules staged, run

```sh
bash research/oeis-2026-12-01/a277439/verify_lean.sh PREPARED_PROJECT DivisorClosure --direct
```

The selected mode compares the canonical statement and all eight earlier
module sources with this checkpoint, requires their existing artifacts
to be nonempty, and compiles the new module using the pinned kernel.
The default script now includes all nine modules. No successful complete
whole-nine-module invocation is claimed; each prerequisite retains its
previous individual successful check.

The final selected invocation completed with **exit code 0**, elapsed
293.809 seconds, and a nonempty 196416-byte compiled artifact. All seven
printed axiom dependency sets are exactly `propext`, `Classical.choice`,
and `Quot.sound`. The complete transcript is
`divisor-closure-check.log`. A separate post-build check compared the
staged and repository sources, verified the source digest and artifact
size, parsed all seven dependency sets, and rejected any error or
`sorryAx` in that successful transcript.

The first attempt returned exit code 1 because Lean did not infer the
intended implicit multiplier h in the support lemma application. It
printed propagated `sorryAx` dependencies from that elaboration failure;
those reports are **not successful checks**. Specifying h,d,q explicitly
fixed that inference. The failed transcript is preserved separately in
`divisor-closure-first-attempt.log`, and the source digest in each log
distinguishes the two attempts. No explicit `sorry` occurred in either
source version, and the failed run produced no valid compiled artifact.
