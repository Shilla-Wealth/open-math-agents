# A398769 continuation: effective exclusions at arbitrary length

**The original conjecture remains unresolved. No counterexample was found.**
This round proves several proper subcases at arbitrary length by combining
explicit published p-adic logarithm bounds with exact modular certificates.
It also adds kernel-checked bounded ingredients, a stronger structural
finiteness result, and new computation designed to challenge possible
unrestricted inequalities.

Starting research commit: `faeb0ea670175e192a55bb6b32edc99412d5203d`.
Branch: `research/a398769-parallel-2026-12-01`.
All work in this round is confined to this new directory. The canonical
statement, previous checkpoint files, and A277439 work are unchanged.

## Results and exact status

| Family or claim | Result | Verification status |
| --- | --- | --- |
| Exactly one 9, all other digits 3; at least two digits; the 9 is within 1000 positions of either end | Digit product does not divide the number, at **any total length** | Human proof using Yu's explicit theorem as stated by Bugeaud; 2002 root certificates and 1652 small words independently checked |
| A single central 9 with equally many 3s on each side | Digit product does not divide the number, at **any total length** greater than one | Human proof using Chim's theorem; entire bounded modular portion and small cases also checked in Lean |
| Two 5s, all other digits 7, odd length L; the nonfinal 5 has units-based position j with j<=10000 or L-j<=10000 | Digit product does not divide the number, at **any total length** | Human proof using Chim's theorem; 6667 infinite families eliminated with independently checked exact certificates |
| Two 5s, one final and the other central, all remaining digits 7 | Digit product does not divide the number, at **any total length** | Human proof using Chim's theorem; entire bounded modular portion and small cases also checked in Lean |
| At most R constant-digit runs over {3,5,7,9}, for any fixed R | Only finitely many numbers can be digit-product divisible | Human proof using the p-adic Subspace Theorem; **ineffective**, not Lean-formalized |
| Minimum digit product or digit sum subject to a fixed modulus | Exact residue-automaton minima and certificates for the completed cases | Finite-state computations cover all word lengths for each fixed modulus; no uniform theorem over all moduli |
| Proposed bound 2*v_3(N)<=#3+3*#9+1 for words over {3,9} | No violation in the completed tests; a universal proof is missing | **Unproved claim**, kept separate from all the preceding results |

The effective subcases prove stronger product-only exclusions, so they
also exclude the original product-times-sum condition within their scopes.
The first result does not require odd length. The two central families
let both edge distances grow without bound; they are not contained in any
fixed edge band.

## Why the new exclusions cover arbitrary length

For a fixed edge position, or for a central position, the required valuation
grows linearly with the length. An explicit logarithm theorem bounds that
valuation by a constant times a logarithm of the length. This supplies a
**proved finite cutoff**, with all constants and hypotheses recorded.

Exact modular lifting then finds the possible exponent residues below that
cutoff. The modulus is chosen so its period exceeds the entire interval,
so at most one exponent per family remains. Each remaining exponent is
outside the interval or fails a required higher precision. Small lengths
that do not require the common modulus are checked separately.

For example, the central-9 proof reduces to

    v_3(10^(2j+1)+18*10^j-1) >= 2j+3.

Chim's theorem forces j<10^14. Modulo 3^36, the only exponent residue is
4563644819482524 modulo 3^34, beyond that cutoff. Sixteen small cases
complete the argument. The corresponding central-5 argument uses 7^23
after deriving j<10^16.

This differs from treating an arbitrary search range as sufficient: the
infinite tails are excluded by the proved analytic inequalities.

## Formal verification boundary

The new analytic applications are established human mathematics; the
external Yu, Chim, and Subspace theorems have not been formalized here.
They are **not** introduced as Lean axioms. Accordingly none of the
unrestricted analytic subcases is advertised as a complete Lean theorem.

The two new Lean modules prove the bounded modular ingredients:

- Two one-9 endpoint power congruences have no exponent below 10^15.
- The central-9 required congruence fails for every 1<=j<10^14.
- The central-5 required congruence fails for every 1<=j<10^16.
- The exact orders, root identities, and small cases needed for these
  interval exclusions are proved by the kernel.

Two fresh builds independently compiled both modules and audited all
**12 theorem dependency reports**. Dependencies are limited to the
standard `propext`, `Classical.choice`, and `Quot.sound`; no new proof
depends on `sorryAx`, `native_decide`, or the canonical placeholder.
The canonical statement's pinned SHA-256 is explicitly checked by the
portable build script.

See [verification instructions and evidence](verification/README.md),
[the independent formal audit](verification/independent-round2-formal-audit.json),
and [the independent human review](verification/human_review.md).

## Precise remaining gaps

The sparse two-5 branch still permits j>10000 and L-j>10000, with the
nonfinal 5 away from the center. The general effective bounds

    L<10^14*(j+1)^2 and L<10^14*(L-j+1)^2

depend on the positions and do not supply a uniform length bound.

For exactly one 9 and all other digits 3, the unexcluded placements are
deep in the interior and off center. General words with several nines,
or a mixture including 7, remain unexcluded. A bound on the number of
runs is not known, and the bounded-run finiteness theorem does not compute
its exceptional lengths.

The proposed weighted valuation inequality would settle the pure {3,9}
product-only branch if proved. The completed searches and the repetition
argument do not prove it for primitive words at arbitrary length.

**The exhaustive bound for the original conjecture remains 24 digits.**
No result here is an exhaustive search over all larger decimal lengths.
The stronger new bounds are restricted-family exclusions.

## Navigation and reproduction

Before checking the large JSON certificates from a fresh checkout, run
`python ../restore_large_artifacts.py` from this directory. The parent
archive stores their exact original bytes in lossless XZ parts and verifies
every original SHA-256 when restoring them. The certificate generators and
all existing audit hashes are unchanged.

- [Single-9 edge proof](theory/fixed_edge_single_nine.md) and
  [theory notes](theory/README.md).
- [Central-9 proof](central_nine.md), [generator](central_nine.py), and
  [certificate](central-nine-certificate.json).
- [Sparse edge proof and commands](verification/sparse_effective_edges.md).
- [Central-5 proof](central_five.md), [generator](central_five.py), and
  [certificate](central-five-certificate.json).
- [Bounded-run finiteness proof](bounded_runs.md) and
  [signed-expansion implementation checks](run-expansion-results.json).
- [Computational attacks, domains, incomplete cases, and reproduction](computation/README.md).
- [Lean sources, primary sources, independent checks, and hashes](verification/README.md).

The certificate generators, standalone verifiers, compiler logs, and
SHA-256 manifests are retained. No external solution submission was made.
