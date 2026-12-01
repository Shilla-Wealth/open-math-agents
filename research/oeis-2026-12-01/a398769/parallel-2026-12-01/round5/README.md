# A398769: actual quotients, concatenation, and a refuted valuation budget

**The exact canonical conjecture remains unresolved. No counterexample to
it was found.** This round attacks proposed arbitrary-length arguments and
records what their hypotheses fail to control.

## A concrete combined-budget counterexample

One proposed bridge was

```text
6*v_3(N)+9*count_7 <= digit_sum(N)+6*count_5+3,
```

under odd length, digits `{3,5,7,9}`, digit sum divisible by nine, and the
complete five- and seven-primary divisibility requirements of `P*S`.
This bridge is **false**. An exact multiset-permutation attack found

```text
N = 933993337373333333397
(count_3,count_5,count_7,count_9) = (14,0,3,4)
S = 99
P = 10763703445887 = 3^22 * 7^3
v_3(N)=13, v_5(N)=0, v_7(N)=3.
```

The five- and seven-primary hypotheses hold, but the claimed inequality
reads `105<=102`. The root and verification agent independently checked
the complete integer, counts, sum, products, valuations and remainders.
In particular,

```text
N mod P = 9279544976541 != 0.
```

Therefore this is a rigorous refutation of an auxiliary lemma, **not** a
refutation of A398769. Any finite length bound conditional on that lemma
is discarded. Two less restrictive budget variants also have exact
counterexamples, recorded in the verification notes.

The complete finite refutation is now kernel-checked in
[CombinedBudgetCounterexample.lean](verification/CombinedBudgetCounterexample.lean):
eight declarations prove the actual digit statistics, exact valuations,
all listed hypotheses, the failed inequality, the negation of its
universal formulation, and failure of both original divisibility tests.
A fresh independent root build passed, with standard axioms only and
the unchanged canonical hash; its report is
`verification/independent-round5-formal-audit.json`.

The carry-model pilot's numerical failures were inconclusive. The final
attack enumerates the distinct words in selected small count profiles
with exact integer arithmetic; it does not extend the full-alphabet
exhaustive length bound. Its positive result is independently checkable
without trusting an infeasibility verdict or reproducing the search.

## Actual terminal quotients allow every local digit pattern

Let `Q*` consist of `A/3^v_3(A)` for odd-length words `A` over `{1,3}`.
The [quotient-language argument](theory/quotient_language.md) proves:

- Every suffix compatible with the necessary residues `{11,13,17,19}`
  modulo twenty occurs in a member of `Q*`.
- Every finite decimal block occurs inside an explicitly constructed
  member of `Q*`, including blocks with zero or even digits.
- Every prescribed leading block can coexist with any admissible suffix.

These are elementary unrestricted existence theorems. They do not assert
that every integer with the indicated residue belongs to `Q*`. They show
why passing to actual quotients does not by itself provide a restricted
digit alphabet or forbidden finite pattern suitable for a descent.

The missing correlation can be stated precisely. If `A` has length `m`,
has `d` digits equal to three and digit sum `W=m+2d`, then

```text
P(3A)*S(3A) | 3A   iff   3^(m+d)*W | A.
```

The necessary valuation condition is `v_3(A)-v_3(W)>=m+d`. The quotient
constructions do not establish or preserve this inequality: their source
digit cost can be exponentially larger than the removed valuation.

## Concatenation can conceal unbounded valuation gain

The [lifted two-run family](computation/concatenation_lifts.md) constructs,
for every `r>=4`, a multiple `n` of seventy such that

```text
N = 333 followed by n nines = 334*10^n-1,
v_3(N)=r+1, v_3(S(N))=4, n>=2*3^r.
```

Both constituent blocks have valuation two. The full five- and
seven-primary requirements of `P*S` hold, but their concatenation has
arbitrarily high valuation. Hence neither the two input valuations nor a
fixed run count can bound the concatenation gain or `v_3(N)-v_3(S(N))`.

These words are proved to fail even `P|N`, since `v_3(P)=2n+3>r+1`.
The family exposes an invalid auxiliary inference; it is not a family of
original counterexamples.

A [complementary lifted family](computation/dual_concatenation_lifts.md)
uses normalized words `333` followed by `n` ones. For every `r>=6`, it
has `v_3(A)=r` and `v_3(s(A))=5`, while the number of threes stays fixed
at three. Its original words are `999` followed by `n` threes. The same
full five/seven conditions hold and `P|N` again provably fails. Together
the two families rule out a bound on `v_3(A)-v_3(s(A))` depending only on
either digit count separately, on the smaller count, or on the run count.

## Status, verification and reproduction

The subdirectory READMEs distinguish human proofs, exact finite witnesses,
kernel-checked declarations and unresolved claims. The source recheck is
in [status_sources.md](status_sources.md). The canonical statement and the
earlier research are unchanged. The full-alphabet exhaustive bound remains
24 digits, and the unrestricted weighted `{1,3}` inequality remains open.

Before running verifiers from a fresh checkout, run the parent's
`restore_large_artifacts.py` if a required JSON certificate is packaged.
The original bytes and hashes are verified during restoration.
