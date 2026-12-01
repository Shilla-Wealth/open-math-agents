# Independent review of the local Hilbert recurrence and bounded probe

Date: 2026-12-01. **No mathematical or implementation defect was found.**
This review validates the stated finite scope; it supplies no all-index
nonvanishing theorem and makes no Lean-verification claim.

Reviewed sources: `fresh_arithmetic_attempt.md`, `fresh_arithmetic_probe.py`,
and the saved `fresh_arithmetic_probe_1000000.json`. Hashes of the audited
probe and data are recorded in `fresh_arithmetic_review_checks.json`.

## Mathematical and implementation checks

At 2, the three stored bits correctly encode valuation parity and the two
unit characters epsilon(u) and omega(u). At each odd filter prime, the two
bits encode valuation parity and the unit Legendre character. Inverses have
the same classes in these F₂ spaces, so the XOR implementation of division
is correct. The 11 places require 23 bits, safely within the 64-bit storage.

The two symbol formulas agree with Sutherland's primary lecture notes:
Theorems 10.7 and 10.9 give the odd-prime and dyadic formulas; Corollary 10.10
gives bilinearity; Theorem 10.11 gives reciprocity. Lemma 10.2 supplies the
norm interpretation. The stated tame-symbol convention also matches the
IAS exercise sheet.

- https://math.mit.edu/classes/18.782/2023sp/LectureNotes10.pdf
- https://www.ias.edu/sites/default/files/Exercises7_0.pdf

The proper-multiple sieve implements the canonical recurrence correctly.
At index n, all proper-divisor contributions needed for n+1 are already
available, since their indices are at most (n+1)/2<n. Both neighboring
branches keep multiplicity, and the omitted c(1)=1 contributes the zero
squareclass. The twin-prime filter applies to the intended range n>2.

For a full survivor, it is sufficient to check 2 and the primes occurring
in either rational squareclass: every other odd place has two units and
splits. Both arguments are positive, so the real place splits. The even
number of nonsplit places is a valid reciprocity consistency check, though
that assertion alone would not independently validate the evaluator.

The cofactor-source identity S(n)=A(n)/product S(d), both formulas for
P(m), and the worked norm/tame examples are correct. The note accurately
identifies the obstacle to descent: the second Hilbert argument remains
fixed at the root, rather than changing to a child's three neighboring
arguments.

## Independent executable checks

`fresh_arithmetic_review.py` does not run or extend the one-million-index
filter. It extracts the actual mask functions from the audited source and
compares them with independent implementations. All checks passed:

| Check | Exact scope |
|---|---:|
| Rational local-source encoding comparisons | 3,600 numerator/denominator pairs, both from 1 through 60 |
| Dyadic symbol checks by primitive conics modulo 8 | All 64 pairs of the 8 local squareclasses |
| Odd-place symbol checks by quadratic-residue cases | All 16 class pairs at each of the 10 odd filter primes |
| Literal canonical `Fraction` recurrence against signed exponent recursion | 1,999 indices, 2 through 2000 |
| Saved survivor squareclasses independently reconstructed | All 120 |
| Full survivor Hilbert pairs independently recomputed | All 360 |
| Worked rational S certificates | n=10,17,56,293 |
| Worked Hilbert certificates | 7 pairs |
| Worked tame-symbol certificates | 12 relevant prime/argument pairs |

The survivor reconstruction uses trial division and signed prime-exponent
dictionaries, rather than the original SPF-based F₂ recursion. Its Hilbert
checker uses the binary Jacobi algorithm at odd primes and primitive conics
modulo 8 at 2. The latter reduces the both-even case to one odd coefficient
using (a,b)=(a,-ab), then applies the criterion in Sutherland's Lemma 10.8.
Thus the dyadic tests do not merely repeat the original bit formula.

Only 8,999 memoized recurrence indices were needed. The complete checker
took approximately 0.53 seconds in this environment. The separate review
by `oeis_targets` also confirmed the worked certificates, including
v₇₃(S(293))=1 and the three split symbols with first argument 73.

## Scope and reproduction

The original output records exactly 120 local-filter survivors among
non-twin indices 2<n≤1,000,000. Every survivor has at least one nonsplit
full symbol. The local sieve's rejection logic and the full survivor checks
therefore support the claimed **finite verification** of the candidate.
The review did not independently repeat every iteration of the original
one-million-index forward sieve. It audited that logic, checked its local
formulas, and independently recomputed every saved survivor.

Nothing here proves the candidate beyond the bound, proves the original
conjecture, or turns a generic norm/tame-symbol condition into unit rigidity.
The original note states those limitations correctly.

From the repository root:

```sh
python research/oeis-2026-12-01/a277439/fresh_arithmetic_review.py
```

The review produces `fresh_arithmetic_review_checks.json`; the preserved
successful console output is `fresh_arithmetic_review_check.log`.
