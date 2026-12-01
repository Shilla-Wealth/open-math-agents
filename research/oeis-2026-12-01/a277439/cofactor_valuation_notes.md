# Canonical cofactor valuation: formalization notes

Date: 1 December 2026. **A277439 remains unsolved.** This module formalizes
an exact reduction, together with a conditional obstruction and a support
vanishing theorem. It does not assert the missing nonzero coordinate.

## Statements and canonical definition

`CofactorValuation.lean` imports `LargePrime.lean`, and every occurrence of
`c` is the canonical `OMA.S_oeis_a277439.c` from
`statements/oeis-a277439.lean`. It never uses the unproved canonical `main`.

The new product is

    properDivisorProduct m = product_{d in m.properDivisors} c(d).

Lean's `properDivisors` includes 1 for m>1. This agrees with the research
notation D(m), since the canonical recurrence has c(1)=1. No zero factor
is introduced: every member of `m.properDivisors` is positive, and the
previously checked theorem `c_pos` ensures its rational value is nonzero.

For prime p and positive t, assuming p does not divide t and every proper
divisor of t is less than p, the module proves

    v_p(D(pt)) = card(t.properDivisors) + v_p(c(t))
               = card(t.divisors) - 1 + v_p(c(t)).

The public theorem names are `valuation_cofactor_product` and
`valuation_cofactor_product_divisor_count`. There is no restriction on the
root pt relative to p². The hypothesis on the proper divisors is essential.

This formalizes the cofactor identity of the earlier written note. The
small-multiple input was already checked as `valuation_at_prime_multiple`
in `LargePrime.lean` for p>=3; `valuation_at_prime_multiple_all` merely adds
the p=2 endpoint, which forces the multiplier to be 1.

## Why the cofactor reduction is exact

For p not dividing t, the full divisor set of pt is the disjoint union of
all divisors of t and all p times divisors of t. Summing any integer-valued
function over this union is proved independently of the recurrence.
Removing the full product pt on both sides gives the identity

    v_p(D(pt)) = sum_{d|t} v_p(c(d))
                + sum_{h|t, h<t} v_p(c(ph)).

Every proper divisor d<t is below p, so its valuation vanishes by the
checked support bound. Every h in the second sum satisfies 0<h<p, so its
valuation is exactly 1. This leaves the displayed formula.

The formal development also proves the canonical bridge
`factor_sum_eq_properDivisor_sum`. It reindexes the actual guarded products
in the canonical definition by their proper-divisor children. The
nonzero-term bijection explicitly handles the omitted index 1 in the
upper neighboring branch. This establishes
`valuation_recurrence_properDivisorProducts` directly from the original
recurrence, with both neighboring branches retained separately.

As a consequence, `cofactor_prime_neighbor_obstruction` proves c(n)!=n
when one neighbor is pt as above, the other is prime, and the displayed
cofactor coordinate is nonzero. Its nonzero hypothesis is explicit; it
is not an unconditional solution of the remaining H2 problem.

## Vanishing at divisors of p²+1

The additional theorem `valuation_divisor_prime_square_add_one_zero` states
that if p>=3 is prime, k>=3, and kd=p²+1, then

    v_p(c(d)) = 0.

For a nonzero valuation, the existing support theorem would give
`a(p-1)<d<a(p+1)` for some positive a. Multiplying by k and writing A=ka
forces A=p or A=p+1. In the first case k divides both p and p²+1, so k
would divide 1. In the second case k divides both p+1 and p²+1, so k
would divide 2. Both contradict k>=3.

The cofactor-two case is deliberately excluded. This argument controls
one family of descendant coordinates; it supplies no sign for arbitrary
other descendants such as c(pq).

## Verification

The complete source was accepted by a persistent Lean 4.33.1 checker.
All eleven printed axiom dependencies were exactly
`propext`, `Classical.choice`, and `Quot.sound`.

The standalone compiler also completed successfully (exit code 0;
927.781 seconds). The complete transcript is saved as
`cofactor-valuation-check.log`; its eleven axiom reports contain only the
three standard axioms above. The verified source SHA256 is
`7413942fde98f343c9058dd612a11143aa1c7c4a8953a5f5862f6a21492fd19d`.

The optional end-to-end rerun of the six unchanged prerequisite modules
was stopped while compiling `ValuationKernel`, after the canonical source
and `LargePrime` completed. The observed exit code was 130, recorded
explicitly in `six-module-rerun-interrupted.log`. This is not a successful
whole-script rebuild. The inherited modules retain their previously
recorded individual verification status. The updated `verify_lean.sh`
also includes `CofactorValuation`; no completed seven-module invocation
is claimed.

The pinned environment is Lean 4.33.1 release commit
`819816b2e0a3bf405af45ae5c7af2491d8f5bee6`, with Mathlib
`0df444a360eaa60ab8c11dca51a86af692955474` and the previously prepared
Formal Conjectures commit
`9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The run uses an isolated
project overlay;
all six inherited proof-module sources were checked byte for byte against
the latest remote checkpoint before their prerequisite rebuild.

After preparing the pinned project and compiling `LargePrime`, stage the
new module and run

```sh
lake env lean -j1 \
  -o .lake/build/lib/lean/OMAResearch/A277439/CofactorValuation.olean \
  OMAResearch/A277439/CofactorValuation.lean
```

This proves the stated partial theorems only. No `sorry`, invented axiom,
or assumption of the canonical conjecture is added by the new module.
