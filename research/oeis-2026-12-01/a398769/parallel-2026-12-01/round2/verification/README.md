# Round-two verification and sparse effective bounds

## Results and proof status

1. **Sparse two-5 words:** no odd-length word with exactly two 5s and
   all other digits 7 is divisible by its digit product if the nonfinal 5
   has position j<=10,000 or gap L-j<=10,000. This applies to arbitrary
   total length. The proof uses Chim's published two-logarithm theorem
   and exact modular certificates; it is not Lean-formalized.
2. **Independent checks of the other agents' results:** the complete
   central-9 and central-5 certificates and all 2,002 fixed-edge-9 roots
   pass a separately written checker. The parameter substitutions in the
   cited analytic theorems were also reviewed. See `human_review.md`.
3. **Lean bounded certificates:** `EdgeNineCertificates.lean`
   proves the exact order of 10 modulo 3^36, the two endpoint roots, and
   nonexistence of either endpoint congruence for exponents below 10^15.
   `CentralCertificates.lean` also proves the two central modular interval
   exclusions, including their exact required prime powers and small cases:
   1<=j<10^14 for a central 9 and 1<=j<10^16 for a central nonfinal 5.
   All twelve audited declarations use only Lean's standard axioms. No
   analytic bound, conjectural statement, or unproved reduction is imported.

The complete A398769 target is not proved, and no counterexample has been
found. In particular, the infinite cutoffs in items 1–2 use established
external theorems which have not been formalized here. The Lean certificate
in item 3 certifies its bounded statement only.

## Sparse proof and reproducible certificates

`sparse_effective_edges.md` contains the full human proof and the precise
source theorem. The key necessary bounds for a sparse solution are

    L < 10^14*(j+1)^2,    L < 10^14*(L-j+1)^2.

They give an effective length bound for each fixed edge position but do
not bound total length when both distances grow. For the chosen cap 10,000,
6,667 allowed fixed-position families are checked with modulus 7^27. Only
1,033 modular roots fall in the remaining parameter domain; each fails a
required higher precision, with observed valuation at most 31. The other
families are excluded by exact root/domain bounds or modulo 49. The
65 tiny pairs not covered by the common modulus are checked directly.

```sh
python sparse_edge_certificates.py --max-offset 10000 --output sparse-edge-certificates.json
python verify_sparse_edges.py sparse-edge-certificates.json --output sparse-edge-independent-audit.json
python audit_other_certificates.py --output other-certificates-audit.json
```

The checker does not import the generator or trust its discrete-logarithm
search. It independently checks order, all roots, coverage, every interval
comparison, and each final obstruction using square-and-multiply arithmetic.
The audit files pin source, proof, and certificate hashes where applicable.

## Lean check

Use the same pinned Lean 4.33.1 / mathlib project as the first-round audit:

```sh
python check_round2_formal.py --project /path/to/prepared/project --lean /path/to/lean
```

The script compiles fresh source copies, checks the pinned mathlib revision,
asserts the original canonical statement's SHA-256 is unchanged, and audits
all twelve dependency reports. It writes `round2-formal-audit.json`,
`round2-formal-check.log`, and the individual module logs. There is no `sorry`, `native_decide`, added
mathematical axiom, or dependency on the canonical statement's placeholder
in these auxiliary proofs.

## Scope correction retained for future work

The previous restrictions L=7 (mod 18), j=39 (mod 42) require the extra
hypothesis that the digit sum is divisible by 9. This hypothesis is valid
for a previously investigated stronger quotient claim, but has not been
established for every original sparse counterexample. All sparse results
here use the broader original necessary domain: L odd and j=3 (mod 6).
