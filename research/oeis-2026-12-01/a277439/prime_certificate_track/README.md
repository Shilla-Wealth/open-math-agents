# Compact primality certificates for the saved large witnesses

These exact integer certificates prepare three previously found prime
valuation witnesses for possible formal verification. They do not change
the search bound or solve the original conjecture. The generated JSON and
its Python verification are not Lean proofs.

The three roots are 40,572,470,558,401; 277,491,455,519; and
1,816,716,189,251. Each certificate node gives a complete factorization of
n-1 into previously certified smaller primes and a Lucas base a. The
verifier checks the factorization product exactly, a^(n-1)=1 modulo n,
and gcd(a^((n-1)/q)-1,n)=1 for every distinct prime factor q of n-1.
The latter checks are stronger than the non-equality checks needed by the
full Lucas primality criterion. The sole base case is the prime 2.

To see why a non-base node is prime, the first congruence makes a a unit
modulo n. Its multiplicative order divides n-1. The checks at every prime
factor q prevent the order from dividing (n-1)/q, so the order equals n-1.
It follows that the group of units modulo n has at least n-1 elements.
For n>1 it has at most n-1 elements, with equality only when n is prime.
Induction over the node list therefore certifies all three roots.

`verify_pratt.py` verifies the supplied certificate using only Python's
standard library. No primality oracle is called in verification. Its
optional `--generate` mode uses SymPy to discover factors and then passes
the resulting data to exactly the same verifier. That distinction keeps
the discovery package outside the mathematical certificate assumptions.

The pinned Mathlib source already contains the corresponding theorem
`lucas_primality` in `Mathlib/NumberTheory/LucasPrimality.lean`, together
with efficient modular exponentiation proof support in
`Mathlib/Tactic/NormNum/PowMod.lean`. The separate
`EfficientValuation.lean` development now proves the first and third roots
inside Lean, with standard-only axiom dependencies and a successful
standalone compile. The middle root, 277,491,455,519, has the exact Python
certificate recorded here; this checkpoint does not claim a Lean proof
of that middle root. The integer verifier itself remains independent of
the Lean certificate implementation.

Run from this directory:

```bash
python verify_pratt.py
```

The script records the exact root residues in `pratt_checks.json`.
