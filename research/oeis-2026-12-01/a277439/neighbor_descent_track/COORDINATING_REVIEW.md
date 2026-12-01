# Coordinating review of the actual-neighbor deductions

Reviewed 1 December 2026. **The unrestricted conjecture remains unsolved.**
This review distinguishes unrestricted written deductions from finite
arithmetic checks. None of the new statements is a Lean theorem.

## Maximum gap and quarter-band exclusions

I checked the maximum-gap proof against both neighboring ideals. The
owning cofactor must be prime, and every other cofactor is at least
`q+2`; this includes a composite cofactor on the opposite branch. The
coprimality of the odd neighbors makes the maximum unique. Thus the
bound `(qM+2)/(q+2)` and its use in the half- and quarter-band arguments
are valid.

For negative quarter offsets, `p` is absent from both ideals because
`p>q+2`, and divisor closure also removes `3p`. The gap removes every
possible positive quarter term. For positive quarter offsets, the odd
integer `r-2q` cannot vanish. The bound `2p-1>5q+2` therefore excludes
the lower negative terms. Its uniform verification for `p>=29` is
correct: the relevant squared difference is
`2(p-29)^2+60(p-29)+25`.

I independently reconstructed all exceptional maximum-49 and maximum-55
products using the literal `Fraction` recurrence in the separate
`../cofactor_sign_extension/verify_squarefree_failure.py` implementation.
The complete admissible root lists and coordinates agree:

| Maximum | Root and witness coordinate |
| ---: | --- |
| 49 | `(146,13,1)`, `(148,13,1)`, `(246,13,2)`, `(342,13,1)` |
| 55 | `(164,13,1)`, `(166,13,1)`, `(276,11,2)` |

Each tuple is `(root, prime, valuation of S(root))`. The small composite
lists establishing the first structurally admissible maximum 99 are
complete. This is a necessary condition on a hypothetical counterexample;
it adds no numerical verification range.

## Unit-conditioned band noncancellation

The argument in `UNIT_REDUCTION.md` was checked independently, including
the strict endpoint inequalities.

In the upper band the bound on an owning cofactor is indeed `r<p-2`.
Consequently neither its own neighbor nor the opposite neighbor can
contain a source factor `p`. This proves the stated equivalence, rather
than merely a sign assertion.

In the five-band theorem, `n+1<p^2` bounds every owning neighbor. A source
and an even-coefficient position on the same branch would force a
multiple of `p*d>p^2`; on opposite branches the remainder has nonzero
absolute value below `p`. The two displayed inequalities reduce to
`p^2-5p+2>0` and `p^2-11p+6>0`, both valid at and beyond `p=11`.

For coefficient-2 versus coefficient-4 positions, the cofactor difference
`r-2s` is odd and nonzero. The necessary remainder cannot reach `2p-1`.
For two distinct coefficient-4 positions, equal cofactors would require
a nonzero multiple of at least six to equal 0 or 2 in absolute value;
unequal odd cofactors differ by at least two. The claimed strict bounds
hold in both cases. Multiple source positions have the same sign, as do
multiple coefficient-2 positions, so the remaining possibilities cannot
cancel.

The consequence for every prime `p>M/5` when `M>=729` follows from
`n+1<=M*sqrt(M)+2<M^2/25`. No equality case is silently included.

Both author verifiers were replayed successfully. The band checker
reproduced 18,963 upper-band and 37,914 five-band prime/root pairs in the
already used prefix through 2,000. These computations check implementation
and boundary handling; the general conclusions rest on the proofs above.

## Replacement failures and the unresolved implication

The independent review in `../principal_gap_review/` separately confirms
the stronger all-parities replacement failures at roots 28 and 148.
Those starting products are nonintegral. They reject unconditional
integer-multiplier replacements; they do not reject a replacement whose
hypotheses include an actual unit equality.

The new unit-conditioned results force certain indices to be absent.
They do not remove an arbitrary remaining composite maximum while
preserving the unit equality. No missing induction step is supplied by
the finite audits, and unrestricted survival of a negative coordinate
of the maximum remains unproved.
