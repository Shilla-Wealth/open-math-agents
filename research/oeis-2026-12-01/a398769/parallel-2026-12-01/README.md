# A398769: unrestricted auxiliary proofs and exact attacks

**The original conjecture is not solved.** This continuation proves one
complete upstream structural step in Lean, proves a stronger primitivity
lemma, and records exact counterexample attacks and limitations of the
remaining approaches. It contains no purported solution or disproof of
the original canonical target.

Starting checkpoint: `719f9a70e6ba05052cbc10172b2cb89826ad1b32`.
Branch: `research/a398769-parallel-2026-12-01`.
All new work is confined to this directory; the canonical statement and
the separate A277439 work are unchanged.

## Results, with their exact status

| Result | Status | Where to inspect |
| --- | --- | --- |
| Every hypothetical counterexample is a primitive word; in fact no proper odd repetition over `{3,5,7,9}` is divisible even by its digit product | **Lean kernel-checked, arbitrary length** | [Repetition.lean](verification/Repetition.lean), [human proof](theory/primitive_words.md) |
| At most two rotations of an allowed odd-length word are divisible by `9P`; at most one if `L^2*10^L <= P^2`; any hit implies rotational primitivity | **Lean kernel-checked, arbitrary length; exactly the upstream necklace H1 proposition** | [RotationBounds.lean](verification/RotationBounds.lean), [human proof](theory/rotation_spacing.md) |
| The two-5/all-other-7 branch cannot have `37` dividing its digit sum | **Lean kernel-checked modular filter** | [SparseFilters.lean](theory/SparseFilters.lean) |
| Only finitely many pairs satisfy `7^(L-2) | 7*10^L-18*10^j-25`, `0<j<L` | **Human proof using the classical p-adic Subspace Theorem; ineffective, not Lean-formalized** | [proof and source](theory/sparse_branch_finiteness.md) |
| For every fixed pair of 3/7-adic precisions, primitive allowed words pass those simultaneous tests and the sum-9 condition | **Explicit unrestricted construction, human proof, independently checked exact examples** | [construction and carry analysis](fixed_precision_and_carries.md), [code](fixed_precision.py), [independent review](computation/review.md) |
| No counterexample in two structured multiplicative families, including selected integers up to 1333 digits | **Finite exact computation only; not an exhaustive search to those digit lengths** | [computational methods and audit](computation/README.md) |

The checked main lemmas depend only on Lean's standard `propext`,
`Classical.choice`, and `Quot.sound` axioms (some need fewer). They do not
use `sorry`, `native_decide`, any new axiom, or the unproved canonical
`main` theorem. See the compiler/dependency logs and reproduction
instructions in [verification](verification/).

A second fresh build independently compiled all eight modules and audited
21 theorem dependency reports. Its evidence is saved in
[independent-formal-audit.json](verification/independent-formal-audit.json)
and [independent-formal-check.log](verification/independent-formal-check.log).
Both runs verify the pinned canonical-statement and checkpoint-reduction
hashes before compiling.

## What the new rotation proof establishes

Write `L` for the odd digit length and `P` for the digit product. Set

    Q = 9P / gcd(9P, 10^L-1).

The only common prime factor can be 3, and
`v_3(10^L-1)=2+v_3(L)`. Therefore `Q >= P/L >= 3^L/L`.
If two rotations pass the `9P` filter, their intervening block of j digits
is a positive multiple of Q, forcing `Q < 10^j`.

Three good offsets would have three cyclic gaps summing to L, so
`Q^3 < 10^L`. But `27^L >= L^3*10^L` for all `L>=5`; the small odd
lengths fail directly. This rules out three offsets. The stronger
product-size condition rules out two by the same argument with squares.

A nonidentity period at odd length would turn one good offset into three
distinct good offsets, proving primitivity. The separate repetition proof
is stronger: it requires only `P|N`, with no factor 9.

These conclusions discharge the whole structural proposition
`OMA.R_oeis_a398769_R1_H2_R1.H1` from the retrieved upstream reduction.
They permit one primitive good word, so they do not prove the original
conjecture.

## What remains

There are two unresolved arithmetic cases:

1. **Two 5s and all remaining digits 7.** The necessary high-power
   congruence has now been shown to have only finitely many possibilities,
   but the proof gives no effective cutoff. The prior exact search through
   ten million digits therefore remains insufficient to certify emptiness.
2. **A primitive word containing 3 or 9.** Its digit sum S is divisible by
   9, so `P*S|N` implies `9P|N`. Our proof leaves at most two rotations to
   test, but does not show that neither can satisfy the full condition.
   The corresponding upstream H2 remains unproved.

The no-7 subcase reduces further to digits `{3,9}`, but no unrestricted
exclusion of that alphabet has been established here.
Equivalently, for an odd m-digit word A over `{1,3}` with d threes, it
remains to exclude `3^(m+d)*(m+2d) | A`. The final focused attempt and an
explicit primitive family illustrating the failure of fixed precision are
recorded in [the no-7 branch analysis](theory/no_seven_branch.md).

## Computation and rejected approaches

The computation track checked two explicit families:

- `h*3^a*5^b*7^c`, with `a,c<=300`, `b<=8`, and `h=1` or a prime from
  11 through 997: 134,542,485 integers.
- `15709*3^a*5^b*7^c`, with `a,c<=1000`, `b<=8`: 9,018,009 integers.

The latter specifically challenges multiplicative continuations of the
known 15-digit near miss. Every retained suffix candidate was independently
reconstructed with Python integers. Neither family contains a counterexample.
The scripts also cross-check the enumeration and sieve implementations.

**The canonical exhaustive bound remains the previous 24 digits.**
The attempted 25- and 27-digit MITM runs were interrupted without a
completed result. The new high-digit searches cover only the stated
multiplicative families.

Exact witnesses `33777` and `97335` show that exclusions based on one
prime at a time fail. The explicit fixed-precision construction goes
further: simultaneous fixed 3/7-adic tests cannot suffice, even after
imposing primitivity and the established elementary restrictions.
Its constructed words all fail the full condition, as proved uniformly
by `v_3(N)=v_3(S)` with at least one digit 3.

The moment-carry recurrence is exact, but no invariant controlling its
unbounded states has been found. These failed approaches are saved to
prevent finite evidence or modular patterns from being mistaken for a
complete proof.

## Sources and reproduction

- [Problem status, source review, and upstream hashes](status_and_literature.md).
- [Original finite-search checkpoint](../README.md).
- [Computational commands, audit counts, and exact result files](computation/README.md).
- [Independent review of the human mathematical arguments](computation/review.md).
- [Lean sources, dependency logs, and build instructions](verification/).

No external solution submission was made, and no claim of priority or
novelty relative to all prior work is made.
