# Round-five independent verification

**Status: the original A398769 conjecture is unresolved.** This directory
contains an exact refutation of a proposed auxiliary inequality, independent
reviews of three arbitrary-length constructions, and reproducible audits.

## Results

- `CombinedBudgetCounterexample.lean`: eight kernel-checked declarations for
  the 21-digit auxiliary witness `933993337373333333397`. They certify actual
  digits, counts, sum/product, exact valuations, all proposed primary
  hypotheses, failure of the proposed inequality, and failure of the original
  divisibility. This is **not** a counterexample to A398769.
- `independent_review.md`: mathematical review of the terminal-quotient
  language theorem, its exact compression obstruction, and both Hensel-lifted
  two-run families. These unrestricted human arguments are not Lean proofs.
- `audit_round5.py` and `round5-independent-audit.json`: an implementation
  independent of the generators. The audit checks the finite certificates,
  source hashes, and canonical statement hash. It also preserves clearly
  labeled conditional bookkeeping from the now-refuted approach.
- `valuation_challenges.py` and `valuation-challenges.json`: the earlier exact
  diagnostic through odd length 11. The surviving candidate in that finite
  diagnostic was subsequently refuted by the 21-digit witness above. These
  files do not establish a new search bound for the original conjecture.
- `check_round5_formal.py`, `round5-formal-audit.json`, and
  `combined-budget-compile.log`: portable fresh-build verification of all eight
  Lean declarations, including their dependencies. Files prefixed
  `independent-` record the root agent's separate successful build.

## Reproduce

From this directory, using only Python's standard library for the exact audit:

```sh
python audit_round5.py
```

The Lean proof uses version 4.33.1 and mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. With a prepared project for that
revision:

```sh
python check_round5_formal.py --project /path/to/formal-conjectures --lean /path/to/lean
```

The checker builds in a fresh temporary directory and does not modify the
prepared project. It verifies the original statement's pinned SHA256 before
reporting it unchanged. No original placeholder theorem, additional axiom,
unproved declaration, or native evaluation shortcut is used. The dependency
reports contain only `propext`, `Classical.choice`, and `Quot.sound`.

`manifest.json` records the final bytes in this directory, excluding the
manifest itself. The root agent owns GitHub publication on the requested
separate branch.
