# Unverified prime-square formalization draft

This directory preserves an unfinished formalization attempt from 1 December
2026. **It is not a checked Lean module and is not included in the seven
verified modules or in `verify_lean.sh`.** The `.lean.txt` extension is
intentional.

The draft aims to formalize the previously reviewed prime-square valuation
formula and bounds, then the repeated-largest-prime and prime-cube neighbor
obstructions when the opposite original neighbor is prime. Those intended
statements do not become Lean-verified merely because the draft imports
checked modules.

A persistent Lean 4.33.1 checker was started in the pinned isolated project.
No completed-check report or axiom audit was obtained before the optional
attempt was stopped after roughly ten minutes. The interrupted exec session
returned exit code 1. No standalone success was obtained. No theorem in this
draft is counted as a formal result in this checkpoint.

The text contains attempted proofs without `sorry`, `admit`, or new axioms.
Its elaboration and proof validity remain unchecked; the next formalization
pass must run the full source and inspect actual errors and axiom reports.
The independently verified result of this run is the separate
`../CofactorValuation.lean`, with standalone exit code 0.
