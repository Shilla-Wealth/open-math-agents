# A398769: a formal five-adic bound and a carry-potential obstruction

**The original conjecture remains unresolved.** This round proves an
unrestricted necessary condition in Lean, establishes a precise limitation
of a proposed proof method, and supplies exact certificates against a
constructive multiplication strategy. No original-target proof or
counterexample is claimed.

## 1. A stronger necessary condition, fully formalized

Every positive number over decimal digits `{3,5,7,9}` satisfies

```text
5^9 does not divide N; therefore v_5(N)<=8.
```

The complete bridge from the canonical hypotheses is proved: if `N` is
odd, `P*S` divides `N`, and its digits omit `1`, then

```text
count_of_fives + v_5(S) <= 8.
```

The proof forces the low digits successively to make `93359375`; a ninth
digit would have to be `1` modulo five, which is absent from the allowed
alphabet. Every possible earlier termination is separately excluded, so
there is no hidden length assumption or padding with allowed zeroes.

See [the complete proof and seven theorem statements](verification/README.md)
and [FiveAdicBudget.lean](verification/FiveAdicBudget.lean).
The agent's temporary build and a fresh root build both passed, with only
standard Lean dependencies. The latter is recorded in
`verification/independent-round4-formal-audit.json`. The canonical hash is
checked; no original placeholder theorem is imported.

## 2. Increasing the local window cannot prove the desired inequality

The normalized pure `{3,9}` route seeks

```text
2*v_3(A) <= s_10(A)-1,    digits(A) in {1,3}.
```

One proposed induction was a potential that grows by at least two on every
multiplication by three, while staying below the digit sum on the target
words. The new [fixed-window obstruction](theory/fixed_window_obstruction.md)
proves that this cannot work for any sum of weights on fixed-width decimal
windows, even with an arbitrary uniformly bounded nonlocal correction.

Precisely, if such a potential has universal gain `delta` on
`D={n>0:n mod 20 in {11,13,17,19}}` and is bounded above by digit sum on
the target words, then

```text
delta <= log_10(3) < 1.
```

The argument uses carry-cycle pumping, stationary flow, and padded
repunit quotients. It is an unrestricted elementary human theorem,
independently reviewed in [fixed_window_review.md](verification/fixed_window_review.md).
It does not rule out every finite-state argument, nonlocal descent, or a
method restricted to a different quotient domain. It does not settle the
weighted inequality or A398769.

Four discovery LPs have independently checked exact rational primal and
dual certificates: adjacent-pair optima `2/5` and overlapping-triple optima
`8/17`, on both investigated domains. Numerical optimizer tolerances are
not used as proof.

## 3. Multiplication and rational carry cycles

For each fixed `t` from 2 through 512, an exact closed-carry certificate
proves that there is no positive `A` of any length such that both `A` and
`3^t*A` have digits only in `{1,3}`. The certificate is an inductive
closed set with no accepting terminal carry. Its scope is all input
lengths for these 511 multipliers, not every exponent `t`.

An algebraic synthesis of short rational carry cycles found 37 more
listed multipliers with reachable cycles but no allowed termination.
Their separate closed-set certificates also hold at every input length.
Ordinary repetition, complementary concatenation, and multiplication of
two multidigit target blocks have additional elementary obstructions.

The [computational README](computation/README.md) explains the exact models,
positive controls, certificates, and limitations. The root reran the
standalone verifier and confirmed all 511 plus 37 exclusions. An explicit
family proves that raw carry graph sizes cannot be uniformly bounded
over all powers of three, preventing extrapolation from the small graphs.

## Reproduction

Run the parent's `restore_large_artifacts.py` first if any large JSON
certificates are packaged. The subdirectory READMEs give the exact
verification commands. All formal proofs use the pinned Lean and mathlib
versions. Human proofs and exact computational certificates are labeled
separately from kernel-checked statements.

The unrestricted problem still requires a way to control the growing
three- and seven-adic exponents, including positional information that the
failed composition methods discard. No new full-alphabet length bound is
asserted.
