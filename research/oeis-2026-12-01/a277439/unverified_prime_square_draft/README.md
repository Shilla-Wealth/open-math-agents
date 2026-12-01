# Unverified prime-square formalization draft

This directory preserves an unfinished formalization attempt from 1 December
2026. **This historical text is not a checked Lean module.** Its
`.lean.txt` extension is intentional. A later pass repaired its actual
elaboration errors in the separate `../PrimeSquareValuation.lean`, now
the eighth checked module. This archived draft is unchanged and remains
excluded from `verify_lean.sh`; see `../prime_square_valuation_notes.md`.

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
The subsequent formalization pass ran this draft and found real elaboration
errors before repairing them in the separately delivered source. This
archived text is not retroactively certified. The final repaired source
passed the selected-module script with eight standard-only axiom reports;
its independent review and actual successful log are linked from the
formalization notes. The earlier cofactor result remains checked separately.
