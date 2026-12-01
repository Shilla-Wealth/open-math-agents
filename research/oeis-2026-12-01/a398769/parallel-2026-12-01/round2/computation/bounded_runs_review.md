# Independent review of the bounded-run argument

Reviewer: computation agent. Scope: `../bounded_runs.md`,
`../check_run_expansion.py`, and `../run-expansion-results.json` at the
SHA-256 versions recorded in `bounded-runs-reviewed-hashes.json`.

## Finding

The proof establishes the following human mathematical result, subject to
the stated classical p-adic Subspace Theorem and the already established
at-most-eight-fives suffix lemma:

> For each fixed run bound R, there are only finitely many decimal words
> over {3,5,7,9} with at most R constant-digit runs whose digit product
> divides their value.

I found no gap in the signed sparse expansion, clustering, simultaneous
3/7-adic estimate, or final limiting contradiction. The proof is
ineffective. It does not show that the finite exceptional set is empty,
give its maximum length, or bound the number of runs of an arbitrary
hypothetical A398769 counterexample. It is not formalized in Lean.

## Checks of the mathematical steps

1. In the expansion of `9N=10N-N`, the internal coefficient at exponent i
   is `d_(i-1)-d_i`. Hence only run boundaries contribute, and the number
   of nonzero terms is exactly one more than the number of runs. The two
   endpoint coefficients are nonzero.

2. A nonempty subsum cannot cancel: its largest exponent E contributes
   absolute value at least `10^E`, while all possible smaller terms have
   absolute total at most `9*(1+10+...+10^(E-1))=10^E-1`. This also proves
   that every cluster coefficient is nonzero after fixed gaps are absorbed.
   Signed internal coefficients therefore cause no hidden cancellation.

3. The constant `5^8` correctly removes the possible 5-part of the digit
   product. If `P divides N`, then its 3/7-part divides N and is at least
   `3^L/5^8`. Multiplication of N by 9 only improves the needed bound.
   The odd-length and digit-sum restrictions are not used here.

4. With a bounded number of terms, successive subsequences can make each
   exponent gap constant or divergent. Absorbing constant gaps fixes the
   cluster coefficients. The first cluster starts at exponent 0, and the
   last starts at `L-C` for a fixed C. There must be at least two clusters
   when L tends to infinity.

5. The integer vector `(1,10^n2,...,10^nh)` is primitive. At the real place
   and primes 2 and 5, coordinate-form contributions cancel. At primes 3
   and 7, every coordinate is a unit; replacing the last coordinate form
   by the sparse linear form gives exactly `1/[9N]_{3,7}`. Independence
   of each form system follows from the nonzero last cluster coefficient.
   The exponential upper bound is sufficient for a fixed positive
   Subspace-Theorem exponent; no effective constants are inferred.

6. Infinitely many vectors in finitely many proper rational subspaces
   yield one fixed nonzero rational relation on an infinite subsequence.
   Its largest surviving exponent dominates all preceding ones because
   the cluster gaps tend to infinity. Dividing by that largest power of
   10 produces a limit equal to its nonzero coefficient, a contradiction.

## Source and implementation review

The source used is Yann Bugeaud, *On the digital representation of integers
with bounded prime factors*, Osaka Journal of Mathematics 55 (2018),
315–324, [author manuscript](https://irma.math.unistra.fr/~bugeaud/travaux/StroblRev1.pdf),
Theorem 2.1. Its rational p-adic Subspace Theorem has the form required by
the argument. The proof of its Theorem 1.1 also illustrates the separated
exponent argument. The current proof supplies its own justification for
signed coefficients, rather than applying a positive-digit theorem to
them without checking hypotheses.

The implementation checks the expansion, number of terms, endpoint
exponents, coefficient bounds, and strict largest-term dominance for all
words through seven digits and several longer examples. These finite
checks agree with the symbolic derivation. They are implementation
evidence, not a substitute for the unrestricted theorem application.

No certificate or computation reviewed here proves the canonical A398769
statement or its negation.
