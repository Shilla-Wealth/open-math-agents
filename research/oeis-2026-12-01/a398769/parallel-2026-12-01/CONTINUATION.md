# Continued A398769 research

**The original conjecture remains unresolved. No counterexample has been
found.** The canonical statement is unchanged; no proof of it is asserted.

The initial parallel checkpoint is commit
`faeb0ea670175e192a55bb6b32edc99412d5203d`. Subsequent work is separated into
new round directories on `research/a398769-parallel-2026-12-01`.

## Research map

- [Round two](round2/README.md): effective arbitrary-length exclusions for
  specified single-nine and two-five families, bounded-run finiteness,
  twelve kernel-checked modular ingredients, and valuation-inequality
  discovery. The analytic results are human proofs using published theorems;
  the external theorems are not added as Lean axioms.
- [Round three](round3/README.md): unrestricted sparse congruences and a
  degree-dependent analytic bound, coprime high-valuation constructions,
  exact attacks on the weighted `{3,9}` inequality through cost 81, and
  independently certified fixed-profile lattice exclusions.
- [Round four](round4/README.md): the fully formalized unrestricted
  five-adic obstruction and canonical-candidate budget
  `count_5+v_5(S)<=8`, a theorem excluding the proposed fixed-window
  monotone-potential proof method, and exact multiplication carry
  certificates.
- [Round five](round5/README.md): actual terminal quotients with arbitrary
  finite digit patterns and endpoints, lifted concatenations with
  unbounded valuation gain, and an exact 21-digit counterexample to a
  proposed combined 3/7 valuation inequality. That auxiliary counterexample
  fails the original divisibility condition; the canonical target is open.

The full-alphabet exhaustive bound remains 24 digits. Restricted-family
results and searches at larger lengths are not described as a universal
length bound. Each directory distinguishes proved lemmas, finite evidence,
unproved claims, failed approaches, and formalization boundaries.

## Reproduce the saved certificates

First run this command from this directory:

```sh
python restore_large_artifacts.py
```

It restores the largest JSON certificates from lossless parts and checks
their original byte counts and SHA-256 hashes. Then follow each round's
README. Proof source, standalone auditors, raw results, compiler output,
dependency reports, and primary-source references are retained.

The portable Lean checkers require Lean 4.33.1 and mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. They verify the canonical source
hash and reject unexpected theorem dependencies. The original upstream
placeholder is never used to prove a new lemma.

No external solution submission or pull request has been made.
